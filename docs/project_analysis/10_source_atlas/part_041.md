# Source atlas · Part 41

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_040.md) · [Next part](part_042.md)

<a id="f-562652c5c75717"></a>

#### 10.338 Booster_T2/dashboard/backend/app/robots/unitree_r1/simulation.py

- Package and format — · python · simulation. 143 lines.
- Role Unitree R1 command simulation (Stage 19): the REAL command chain, a simulated RPC..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8).
- Referenced by [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](part_040.md#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/tests/unitree_sim_driver.py](part_049.md#f-a59a030a5af76c).
- Definitions RpcScenario L44, UnitreeSimulationConfig L52, SimulatedR1Rpc L64, load_unitree_module L87, build_simulated_manager L93, CommandOutcome L118, command_outcome L124, from_env L58, __init__ L67, _rpc L71, SetFsmId L77, SetTaskId L80, SetVelocity L83.

**Original source with line numbers**

```python
    1  """Unitree R1 command simulation (Stage 19): the REAL command chain, a simulated RPC.
    2  
    3      R1CommandManager.execute(name, **kwargs)      real (unitree_r1/command_manager.py)
    4        -> R1LocoClient.<command>()                 real: execution gate, posture policy,
    5                                                    task / FSM catalogs, RPC-code checks
    6           -> client.SetFsmId / SetTaskId / ...     SIMULATED (SimulatedR1Rpc): the only
    7                                                    replaced part, where the SDK LocoClient
    8                                                    would send the RPC to the robot
    9  
   10  The manager and client are built from the Unitree workspace on first use
   11  (``R1LocoClient(..., initialize_dds=False)``: no DDS participant, no SDK
   12  LocoClient, no audit file). Importing this module imports nothing from the
   13  Unitree project or its SDK.
   14  
   15  Session: the simulated session starts as configured (never as a real robot's
   16  state): ``disabled`` (enable_commands False, as the dashboard's real policy),
   17  ``enabled``, ``initialized`` or ``armed``. ``initialized`` emulates
   18  ``R1LocoClient.initialize()`` without the SDK (the simulated RPC object is
   19  installed); ``armed`` then calls the real ``arm()``. The accepted posture
   20  starts as configured (default UNKNOWN, as the real client).
   21  """
   22  
   23  from __future__ import annotations
   24  
   25  import os
   26  import re
   27  import sys
   28  from dataclasses import dataclass
   29  from enum import Enum
   30  from importlib import import_module
   31  from typing import Any, Optional
   32  
   33  from app.models.motions import MotionState
   34  
   35  SESSION_ENV = "DASHBOARD_UNITREE_R1_SIM_SESSION"
   36  POSTURE_ENV = "DASHBOARD_UNITREE_R1_SIM_POSTURE"
   37  SESSIONS = ("disabled", "enabled", "initialized", "armed")
   38  
   39  # Unitree SDK RPC codes (unitree_sdk2py/rpc/internal.py).
   40  RPC_TIMEOUT = 3104
   41  RPC_BAD_PARAMETER = 3204
   42  
   43  
   44  class RpcScenario(str, Enum):
   45      SUCCESS = "success"          # every RPC returns 0
   46      RPC_ERROR = "rpc_error"      # the robot answers with an error code (3204)
   47      TIMEOUT = "timeout"          # no answer in time (3104): outcome unknown
   48      EXCEPTION = "exception"      # the transport raises
   49  
   50  
   51  @dataclass(frozen=True)
   52  class UnitreeSimulationConfig:
   53      session: str = "disabled"
   54      posture: str = "UNKNOWN"
   55      scenario: RpcScenario = RpcScenario.SUCCESS
   56  
   57      @classmethod
   58      def from_env(cls) -> "UnitreeSimulationConfig":
   59          session = os.environ.get(SESSION_ENV, "disabled").strip().lower()
   60          posture = os.environ.get(POSTURE_ENV, "UNKNOWN").strip().upper() or "UNKNOWN"
   61          return cls(session=session if session in SESSIONS else "disabled", posture=posture)
   62  
   63  
   64  class SimulatedR1Rpc:
   65      """Stands in for the SDK ``LocoClient`` (the RPC to the robot), nothing more."""
   66  
   67      def __init__(self, scenario: RpcScenario = RpcScenario.SUCCESS) -> None:
   68          self.scenario = RpcScenario(scenario)
   69          self.calls: list[tuple[str, tuple[Any, ...]]] = []
   70  
   71      def _rpc(self, name: str, *args: Any) -> int:
   72          self.calls.append((name, args))
   73          if self.scenario == RpcScenario.EXCEPTION:
   74              raise OSError("simulated transport failure")
   75          return {RpcScenario.SUCCESS: 0, RpcScenario.RPC_ERROR: RPC_BAD_PARAMETER, RpcScenario.TIMEOUT: RPC_TIMEOUT}[self.scenario]
   76  
   77      def SetFsmId(self, fsm_id: int) -> int:  # noqa: N802 - SDK method name
   78          return self._rpc("SetFsmId", fsm_id)
   79  
   80      def SetTaskId(self, task_id: int) -> int:  # noqa: N802
   81          return self._rpc("SetTaskId", task_id)
   82  
   83      def SetVelocity(self, vx: float, vy: float, omega: float, duration: float = 1.0) -> int:  # noqa: N802
   84          return self._rpc("SetVelocity", vx, vy, omega, duration)
   85  
   86  
   87  def load_unitree_module(source_dir: str, name: str) -> Any:
   88      if source_dir not in sys.path:
   89          sys.path.insert(0, source_dir)
   90      return import_module(name)
   91  
   92  
   93  def build_simulated_manager(source_dir: str, config: UnitreeSimulationConfig, rpc: SimulatedR1Rpc) -> Any:
   94      """The real R1CommandManager over a real R1LocoClient with a simulated RPC."""
   95      loco = load_unitree_module(source_dir, "unitree_r1.loco_client")
   96      manager_module = load_unitree_module(source_dir, "unitree_r1.command_manager")
   97      posture_policy = load_unitree_module(source_dir, "unitree_r1.posture_policy")
   98      client = loco.R1LocoClient(
   99          network_interface="simulation",
  100          enable_commands=config.session != "disabled",
  101          initialize_dds=False,
  102      )
  103      if config.session in ("initialized", "armed"):
  104          # R1LocoClient.initialize() without the SDK LocoClient: install the simulated RPC.
  105          client.client = rpc
  106          client.initialized = True
  107      if config.session == "armed":
  108          client.arm()
  109      if config.posture != "UNKNOWN":
  110          client.posture_state = posture_policy.normalize_state(config.posture)
  111      return manager_module.R1CommandManager(command_client=client)
  112  
  113  
  114  _RPC_CODE = re.compile(r"Unitree RPC code (-?\d+)")
  115  
  116  
  117  @dataclass(frozen=True)
  118  class CommandOutcome:
  119      state: MotionState
  120      reason: str
  121      code: Optional[int] = None
  122  
  123  
  124  def command_outcome(label: str, result: Any = None, error: Optional[BaseException] = None) -> CommandOutcome:
  125      """What one R1CommandManager.execute call reports, as a lifecycle state.
  126  
  127      The R1 controller acknowledges a request; it reports no completion.
  128      """
  129      if error is None:
  130          return CommandOutcome(MotionState.ACKNOWLEDGED, f"{label} accepted by the R1 controller (completion is not reported)", 0)
  131      message = str(error)
  132      if isinstance(error, RuntimeError):
  133          if message.startswith("Robot command blocked"):
  134              return CommandOutcome(MotionState.REJECTED, message)
  135          match = _RPC_CODE.search(message)
  136          if match:
  137              code = int(match.group(1))
  138              if code == RPC_TIMEOUT:
  139                  return CommandOutcome(MotionState.UNCONFIRMED, f"{label}: RPC timeout ({code}), outcome unknown", code)
  140              return CommandOutcome(MotionState.FAILED, f"{label} failed: Unitree RPC code {code}", code)
  141      if isinstance(error, ValueError):
  142          return CommandOutcome(MotionState.REJECTED, f"{label} refused by the R1 policy: {message}")
  143      return CommandOutcome(MotionState.UNCONFIRMED, f"{label}: {type(error).__name__} during the request, outcome unknown")
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Unitree R1 command simulation (Stage 19): the REAL command chain, a simulated RPC. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | R1CommandManager.execute(name, **kwargs)      real (unitree_r1/command_manager.py) | Statement / continuation | Contributes R1CommandManager.execute(name, **kwargs) real (unitree_r1/command_manager.py) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | -&gt; R1LocoClient.&lt;command&gt;()                 real: execution gate, posture policy, | Statement / continuation | Contributes -&gt; R1LocoClient.&lt;command&gt;() real: execution gate, posture policy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | task / FSM catalogs, RPC-code checks | Statement / continuation | Contributes task / FSM catalogs, RPC-code checks to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | -&gt; client.SetFsmId / SetTaskId / ...     SIMULATED (SimulatedR1Rpc): the only | Statement / continuation | Contributes -&gt; client.SetFsmId / SetTaskId / ... SIMULATED (SimulatedR1Rpc): the only to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | replaced part, where the SDK LocoClient | Statement / continuation | Contributes replaced part, where the SDK LocoClient to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | would send the RPC to the robot | Statement / continuation | Contributes would send the RPC to the robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | The manager and client are built from the Unitree workspace on first use | Statement / continuation | Contributes The manager and client are built from the Unitree workspace on first use to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | (``R1LocoClient(..., initialize_dds=False)``: no DDS participant, no SDK | Statement / continuation | Contributes (``R1LocoClient(..., initialize_dds=False)``: no DDS participant, no SDK to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | LocoClient, no audit file). Importing this module imports nothing from the | Statement / continuation | Contributes LocoClient, no audit file). Importing this module imports nothing from the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | Unitree project or its SDK. | Statement / continuation | Contributes Unitree project or its SDK. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | Session: the simulated session starts as configured (never as a real robot's | Statement / continuation | Contributes Session: the simulated session starts as configured (never as a real robot's to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | state): ``disabled`` (enable_commands False, as the dashboard's real policy), | Statement / continuation | Contributes state): ``disabled`` (enable_commands False, as the dashboard's real policy), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | ``enabled``, ``initialized`` or ``armed``. ``initialized`` emulates | Statement / continuation | Contributes ``enabled``, ``initialized`` or ``armed``. ``initialized`` emulates to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | ``R1LocoClient.initialize()`` without the SDK (the simulated RPC object is | Statement / continuation | Contributes ``R1LocoClient.initialize()`` without the SDK (the simulated RPC object is to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | installed); ``armed`` then calls the real ``arm()``. The accepted posture | Statement / continuation | Contributes installed); ``armed`` then calls the real ``arm()``. The accepted posture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | starts as configured (default UNKNOWN, as the real client). | Statement / continuation | Contributes starts as configured (default UNKNOWN, as the real client). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | import re | Python import | import re | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from dataclasses import dataclass | Python import | from dataclasses import dataclass | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from enum import Enum | Python import | from enum import Enum | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from importlib import import_module | Python import | from importlib import import_module | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | from app.models.motions import MotionState | Python import | from app.models.motions import MotionState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | SESSION_ENV = "DASHBOARD_UNITREE_R1_SIM_SESSION" | Assignment / annotation | Updates SESSION_ENV from 'DASHBOARD_UNITREE_R1_SIM_SESSION'. | Evaluated in module / file scope; state changes may affect later calls. | SESSION_ENV |
| 36 | POSTURE_ENV = "DASHBOARD_UNITREE_R1_SIM_POSTURE" | Assignment / annotation | Updates POSTURE_ENV from 'DASHBOARD_UNITREE_R1_SIM_POSTURE'. | Evaluated in module / file scope; state changes may affect later calls. | POSTURE_ENV |
| 37 | SESSIONS = ("disabled", "enabled", "initialized", "armed") | Assignment / annotation | Updates SESSIONS from ('disabled', 'enabled', 'initialized', 'armed'). | Evaluated in module / file scope; state changes may affect later calls. | SESSIONS |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | # Unitree SDK RPC codes (unitree_sdk2py/rpc/internal.py). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | RPC_TIMEOUT = 3104 | Assignment / annotation | Updates RPC_TIMEOUT from 3104. | Evaluated in module / file scope; state changes may affect later calls. | RPC_TIMEOUT |
| 41 | RPC_BAD_PARAMETER = 3204 | Assignment / annotation | Updates RPC_BAD_PARAMETER from 3204. | Evaluated in module / file scope; state changes may affect later calls. | RPC_BAD_PARAMETER |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | class RpcScenario(str, Enum): | Class definition | Binds RpcScenario with bases str, Enum. | Class body is evaluated when the definition is reached. | RpcScenario |
| 45 | SUCCESS = "success"          # every RPC returns 0 | Assignment / annotation | Updates SUCCESS from 'success'. | Evaluated in RpcScenario; state changes may affect later calls. | SUCCESS |
| 46 | RPC_ERROR = "rpc_error"      # the robot answers with an error code (3204) | Assignment / annotation | Updates RPC_ERROR from 'rpc_error'. | Evaluated in RpcScenario; state changes may affect later calls. | RPC_ERROR |
| 47 | TIMEOUT = "timeout"          # no answer in time (3104): outcome unknown | Assignment / annotation | Updates TIMEOUT from 'timeout'. | Evaluated in RpcScenario; state changes may affect later calls. | TIMEOUT |
| 48 | EXCEPTION = "exception"      # the transport raises | Assignment / annotation | Updates EXCEPTION from 'exception'. | Evaluated in RpcScenario; state changes may affect later calls. | EXCEPTION |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 52 | class UnitreeSimulationConfig: | Class definition | Binds UnitreeSimulationConfig with bases object. | Class body is evaluated when the definition is reached. | UnitreeSimulationConfig |
| 53 | session: str = "disabled" | Assignment / annotation | Updates session from 'disabled'. | Evaluated in UnitreeSimulationConfig; state changes may affect later calls. | session |
| 54 | posture: str = "UNKNOWN" | Assignment / annotation | Updates posture from 'UNKNOWN'. | Evaluated in UnitreeSimulationConfig; state changes may affect later calls. | posture |
| 55 | scenario: RpcScenario = RpcScenario.SUCCESS | Assignment / annotation | Updates scenario from RpcScenario.SUCCESS. | Evaluated in UnitreeSimulationConfig; state changes may affect later calls. | scenario |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | @classmethod | Statement / continuation | Contributes @classmethod to the surrounding expression, declaration or configuration. | Interpreted in UnitreeSimulationConfig; effects depend on adjacent lines. | Enclosing construct |
| 58 | def from_env(cls) -&gt; "UnitreeSimulationConfig": | Function definition | Binds from_env with arguments cls . | Defines the callable during module or class initialization; body runs on invocation. | from_env |
| 59 | session = os.environ.get(SESSION_ENV, "disabled").strip().lower() | Assignment / annotation | Updates session from os.environ.get(SESSION_ENV, 'disabled').strip().lower(). | Evaluated in UnitreeSimulationConfig.from_env; state changes may affect later calls. | session |
| 60 | posture = os.environ.get(POSTURE_ENV, "UNKNOWN").strip().upper() or "UNKNOWN" | Assignment / annotation | Updates posture from os.environ.get(POSTURE_ENV, 'UNKNOWN').strip().upper() or 'UNKNOWN'. | Evaluated in UnitreeSimulationConfig.from_env; state changes may affect later calls. | posture |
| 61 | return cls(session=session if session in SESSIONS else "disabled", posture=posture) | Return | Exits with cls(session=session if session in SESSIONS else 'disabled', posture=posture). | Control and any result return to the caller. | Caller |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | class SimulatedR1Rpc: | Class definition | Binds SimulatedR1Rpc with bases object. | Class body is evaluated when the definition is reached. | SimulatedR1Rpc |
| 65 | """Stands in for the SDK ``LocoClient`` (the RPC to the robot), nothing more.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | def __init__(self, scenario: RpcScenario = RpcScenario.SUCCESS) -&gt; None: | Function definition | Binds __init__ with arguments self, scenario: RpcScenario=RpcScenario.SUCCESS . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 68 | self.scenario = RpcScenario(scenario) | Assignment / annotation | Updates self.scenario from RpcScenario(scenario). | Evaluated in SimulatedR1Rpc.__init__; state changes may affect later calls. | self.scenario |
| 69 | self.calls: list[tuple[str, tuple[Any, ...]]] = [] | Assignment / annotation | Updates self.calls from []. | Evaluated in SimulatedR1Rpc.__init__; state changes may affect later calls. | self.calls |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | def _rpc(self, name: str, *args: Any) -&gt; int: | Function definition | Binds _rpc with arguments self, name: str, *args: Any . | Defines the callable during module or class initialization; body runs on invocation. | _rpc |
| 72 | self.calls.append((name, args)) | Function or method call | Applies self.calls.append to (name, args). | Runs when SimulatedR1Rpc._rpc reaches the expression. | self.calls.append |
| 73 | if self.scenario == RpcScenario.EXCEPTION: | Conditional | Checks self.scenario == RpcScenario.EXCEPTION. | Only the matching branch executes in SimulatedR1Rpc._rpc. | Branch body |
| 74 | raise OSError("simulated transport failure") | Exception | Raises OSError('simulated transport failure'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 75 | return {RpcScenario.SUCCESS: 0, RpcScenario.RPC_ERROR: RPC_BAD_PARAMETER, RpcScenario.TIMEOUT: RPC_TIMEOUT}[self.scenario] | Return | Exits with {RpcScenario.SUCCESS: 0, RpcScenario.RPC_ERROR: RPC_BAD_PARAMETER, RpcScenario.TIMEOUT: RPC_TIMEOUT}[self.scenario]. | Control and any result return to the caller. | Caller |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | def SetFsmId(self, fsm_id: int) -&gt; int:  # noqa: N802 - SDK method name | Function definition | Binds SetFsmId with arguments self, fsm_id: int . | Defines the callable during module or class initialization; body runs on invocation. | SetFsmId |
| 78 | return self._rpc("SetFsmId", fsm_id) | Return | Exits with self._rpc('SetFsmId', fsm_id). | Control and any result return to the caller. | Caller |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | def SetTaskId(self, task_id: int) -&gt; int:  # noqa: N802 | Function definition | Binds SetTaskId with arguments self, task_id: int . | Defines the callable during module or class initialization; body runs on invocation. | SetTaskId |
| 81 | return self._rpc("SetTaskId", task_id) | Return | Exits with self._rpc('SetTaskId', task_id). | Control and any result return to the caller. | Caller |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | def SetVelocity(self, vx: float, vy: float, omega: float, duration: float = 1.0) -&gt; int:  # noqa: N802 | Function definition | Binds SetVelocity with arguments self, vx: float, vy: float, omega: float, duration: float=1.0 . | Defines the callable during module or class initialization; body runs on invocation. | SetVelocity |
| 84 | return self._rpc("SetVelocity", vx, vy, omega, duration) | Return | Exits with self._rpc('SetVelocity', vx, vy, omega, duration). | Control and any result return to the caller. | Caller |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | def load_unitree_module(source_dir: str, name: str) -&gt; Any: | Function definition | Binds load_unitree_module with arguments source_dir: str, name: str . | Defines the callable during module or class initialization; body runs on invocation. | load_unitree_module |
| 88 | if source_dir not in sys.path: | Conditional | Checks source_dir not in sys.path. | Only the matching branch executes in load_unitree_module. | Branch body |
| 89 | sys.path.insert(0, source_dir) | Function or method call | Applies sys.path.insert to 0, source_dir. | Runs when load_unitree_module reaches the expression. | sys.path.insert |
| 90 | return import_module(name) | Return | Exits with import_module(name). | Control and any result return to the caller. | Caller |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | def build_simulated_manager(source_dir: str, config: UnitreeSimulationConfig, rpc: SimulatedR1Rpc) -&gt; Any: | Function definition | Binds build_simulated_manager with arguments source_dir: str, config: UnitreeSimulationConfig, rpc: SimulatedR1Rpc . | Defines the callable during module or class initialization; body runs on invocation. | build_simulated_manager |
| 94 | """The real R1CommandManager over a real R1LocoClient with a simulated RPC.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 95 | loco = load_unitree_module(source_dir, "unitree_r1.loco_client") | Assignment / annotation | Updates loco from load_unitree_module(source_dir, 'unitree_r1.loco_client'). | Evaluated in build_simulated_manager; state changes may affect later calls. | loco |
| 96 | manager_module = load_unitree_module(source_dir, "unitree_r1.command_manager") | Assignment / annotation | Updates manager_module from load_unitree_module(source_dir, 'unitree_r1.command_manager'). | Evaluated in build_simulated_manager; state changes may affect later calls. | manager_module |
| 97 | posture_policy = load_unitree_module(source_dir, "unitree_r1.posture_policy") | Assignment / annotation | Updates posture_policy from load_unitree_module(source_dir, 'unitree_r1.posture_policy'). | Evaluated in build_simulated_manager; state changes may affect later calls. | posture_policy |
| 98 | client = loco.R1LocoClient( | Assignment / annotation | Updates client from loco.R1LocoClient(network_interface='simulation', enable_commands=config.session != 'disabled', initialize_dds=False). | Evaluated in build_simulated_manager; state changes may affect later calls. | client |
| 99 | network_interface="simulation", | Statement / continuation | Contributes network_interface="simulation", to the surrounding expression, declaration or configuration. | Interpreted in build_simulated_manager; effects depend on adjacent lines. | Enclosing construct |
| 100 | enable_commands=config.session != "disabled", | Statement / continuation | Contributes enable_commands=config.session != "disabled", to the surrounding expression, declaration or configuration. | Interpreted in build_simulated_manager; effects depend on adjacent lines. | Enclosing construct |
| 101 | initialize_dds=False, | Statement / continuation | Contributes initialize_dds=False, to the surrounding expression, declaration or configuration. | Interpreted in build_simulated_manager; effects depend on adjacent lines. | Enclosing construct |
| 102 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 | if config.session in ("initialized", "armed"): | Conditional | Checks config.session in ('initialized', 'armed'). | Only the matching branch executes in build_simulated_manager. | Branch body |
| 104 | # R1LocoClient.initialize() without the SDK LocoClient: install the simulated RPC. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 105 | client.client = rpc | Assignment / annotation | Updates client.client from rpc. | Evaluated in build_simulated_manager; state changes may affect later calls. | client.client |
| 106 | client.initialized = True | Assignment / annotation | Updates client.initialized from True. | Evaluated in build_simulated_manager; state changes may affect later calls. | client.initialized |
| 107 | if config.session == "armed": | Conditional | Checks config.session == 'armed'. | Only the matching branch executes in build_simulated_manager. | Branch body |
| 108 | client.arm() | Function or method call | Applies client.arm to the configured arguments. | Runs when build_simulated_manager reaches the expression. | client.arm |
| 109 | if config.posture != "UNKNOWN": | Conditional | Checks config.posture != 'UNKNOWN'. | Only the matching branch executes in build_simulated_manager. | Branch body |
| 110 | client.posture_state = posture_policy.normalize_state(config.posture) | Assignment / annotation | Updates client.posture_state from posture_policy.normalize_state(config.posture). | Evaluated in build_simulated_manager; state changes may affect later calls. | client.posture_state |
| 111 | return manager_module.R1CommandManager(command_client=client) | Return | Exits with manager_module.R1CommandManager(command_client=client). | Control and any result return to the caller. | Caller |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | _RPC_CODE = re.compile(r"Unitree RPC code (-?\\d+)") | Assignment / annotation | Updates _RPC_CODE from re.compile('Unitree RPC code (-?\\\\d+)'). | Evaluated in module / file scope; state changes may affect later calls. | _RPC_CODE |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 118 | class CommandOutcome: | Class definition | Binds CommandOutcome with bases object. | Class body is evaluated when the definition is reached. | CommandOutcome |
| 119 | state: MotionState | Assignment / annotation | Updates state from (annotation only). | Evaluated in CommandOutcome; state changes may affect later calls. | state |
| 120 | reason: str | Assignment / annotation | Updates reason from (annotation only). | Evaluated in CommandOutcome; state changes may affect later calls. | reason |
| 121 | code: Optional[int] = None | Assignment / annotation | Updates code from None. | Evaluated in CommandOutcome; state changes may affect later calls. | code |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | def command_outcome(label: str, result: Any = None, error: Optional[BaseException] = None) -&gt; CommandOutcome: | Function definition | Binds command_outcome with arguments label: str, result: Any=None, error: Optional[BaseException]=None . | Defines the callable during module or class initialization; body runs on invocation. | command_outcome |
| 125 | """What one R1CommandManager.execute call reports, as a lifecycle state. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | The R1 controller acknowledges a request; it reports no completion. | Statement / continuation | Contributes The R1 controller acknowledges a request; it reports no completion. to the surrounding expression, declaration or configuration. | Interpreted in command_outcome; effects depend on adjacent lines. | Enclosing construct |
| 128 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in command_outcome; effects depend on adjacent lines. | Enclosing construct |
| 129 | if error is None: | Conditional | Checks error is None. | Only the matching branch executes in command_outcome. | Branch body |
| 130 | return CommandOutcome(MotionState.ACKNOWLEDGED, f"{label} accepted by the R1 controller (completion is not reported)", 0) | Return | Exits with CommandOutcome(MotionState.ACKNOWLEDGED, f'{label} accepted by the R1 controller (completion is not reported)', 0). | Control and any result return to the caller. | Caller |
| 131 | message = str(error) | Assignment / annotation | Updates message from str(error). | Evaluated in command_outcome; state changes may affect later calls. | message |
| 132 | if isinstance(error, RuntimeError): | Conditional | Checks isinstance(error, RuntimeError). | Only the matching branch executes in command_outcome. | Branch body |
| 133 | if message.startswith("Robot command blocked"): | Conditional | Checks message.startswith('Robot command blocked'). | Only the matching branch executes in command_outcome. | Branch body |
| 134 | return CommandOutcome(MotionState.REJECTED, message) | Return | Exits with CommandOutcome(MotionState.REJECTED, message). | Control and any result return to the caller. | Caller |
| 135 | match = _RPC_CODE.search(message) | Assignment / annotation | Updates match from _RPC_CODE.search(message). | Evaluated in command_outcome; state changes may affect later calls. | match |
| 136 | if match: | Conditional | Checks match. | Only the matching branch executes in command_outcome. | Branch body |
| 137 | code = int(match.group(1)) | Assignment / annotation | Updates code from int(match.group(1)). | Evaluated in command_outcome; state changes may affect later calls. | code |
| 138 | if code == RPC_TIMEOUT: | Conditional | Checks code == RPC_TIMEOUT. | Only the matching branch executes in command_outcome. | Branch body |
| 139 | return CommandOutcome(MotionState.UNCONFIRMED, f"{label}: RPC timeout ({code}), outcome unknown", code) | Return | Exits with CommandOutcome(MotionState.UNCONFIRMED, f'{label}: RPC timeout ({code}), outcome unknown', code). | Control and any result return to the caller. | Caller |
| 140 | return CommandOutcome(MotionState.FAILED, f"{label} failed: Unitree RPC code {code}", code) | Return | Exits with CommandOutcome(MotionState.FAILED, f'{label} failed: Unitree RPC code {code}', code). | Control and any result return to the caller. | Caller |
| 141 | if isinstance(error, ValueError): | Conditional | Checks isinstance(error, ValueError). | Only the matching branch executes in command_outcome. | Branch body |
| 142 | return CommandOutcome(MotionState.REJECTED, f"{label} refused by the R1 policy: {message}") | Return | Exits with CommandOutcome(MotionState.REJECTED, f'{label} refused by the R1 policy: {message}'). | Control and any result return to the caller. | Caller |
| 143 | return CommandOutcome(MotionState.UNCONFIRMED, f"{label}: {type(error).__name__} during the request, outcome unknown") | Return | Exits with CommandOutcome(MotionState.UNCONFIRMED, f'{label}: {type(error).__name__} during the request, outcome unknown'). | Control and any result return to the caller. | Caller |

<a id="f-1ab11d6612d495"></a>

#### 10.339 Booster_T2/dashboard/backend/app/services/__init__.py

- Package and format — · python · dashboard Python service. 1 lines.
- Role init — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```python
    1  
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 |  | Blank line | Separates sections for readability. | No runtime effect. | — |

<a id="f-f1a18a96cb4c41"></a>

#### 10.340 Booster_T2/dashboard/backend/app/services/ai_planner.py

- Package and format — · python · dashboard Python service. 89 lines.
- Role Task planners for the AI layer (Stage 28): provider-independent, no robot authority..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/ai_tasks.py](part_036.md#f-16e891cef7e7ab).
- Referenced by [Booster_T2/dashboard/backend/app/services/container.py](#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/app/services/task_service.py](part_043.md#f-2e6445915adb0f).
- Definitions TaskPlanner L22, _find L31, _numbers L36, MockPlanner L40, propose L26, propose L51, command L55.

**Original source with line numbers**

```python
    1  """Task planners for the AI layer (Stage 28): provider-independent, no robot authority.
    2  
    3  A planner turns an operator intent and a robot's common ``AiContext`` into a
    4  raw plan proposal (plain JSON, as a language model would return it). It never
    5  sees vendor objects and never dispatches anything: the ``TaskService``
    6  validates every proposal against the strict ``PlanProposal`` model and the
    7  robot's own catalogs and policies before anything can run.
    8  
    9  ``MockPlanner`` is the only planner in this project: deterministic keyword
   10  rules over the context's catalogs (no LLM / VLM is integrated and no model
   11  provider is called). Another planner plugs in through the same protocol.
   12  """
   13  
   14  from __future__ import annotations
   15  
   16  import re
   17  from typing import Any, Optional, Protocol
   18  
   19  from app.models.ai_tasks import AiContext, ContextAction
   20  
   21  
   22  class TaskPlanner(Protocol):
   23      name: str
   24      detail: str
   25  
   26      def propose(self, intent: str, context: AiContext) -> Any:
   27          """A raw proposal ({"summary": ..., "steps": [...]}); validated by the caller, never trusted."""
   28          ...
   29  
   30  
   31  def _find(context: AiContext, domain: str, *words: str) -> Optional[ContextAction]:
   32      """The first action of ``domain`` whose id contains every word (catalog order)."""
   33      return next((a for a in context.actions if a.domain == domain and all(w in a.action_id for w in words)), None)
   34  
   35  
   36  def _numbers(text: str) -> list[float]:
   37      return [float(n) for n in re.findall(r"-?\d+(?:\.\d+)?", text)]
   38  
   39  
   40  class MockPlanner:
   41      """Deterministic rule-based planner: keywords → steps naming the robot's own catalog actions.
   42  
   43      Phrases: "status" / "check" (inspect), "wave", "open hand" / "close hand" / "grasp",
   44      "go to X Y" (navigation), "wait", "damp" / "zero torque" / "lie down" (protected actions:
   45      proposed as asked, refused by the orchestrator). Anything else: no steps.
   46      """
   47  
   48      name = "mock"
   49      detail = "Deterministic rule-based mock planner over the robot's own catalogs; no LLM / VLM or model provider is integrated"
   50  
   51      def propose(self, intent: str, context: AiContext) -> Any:
   52          text = intent.lower()
   53          steps: list[dict[str, Any]] = []
   54  
   55          def command(domain: str, *words: str, **extra: Any) -> None:
   56              action = _find(context, domain, *words)
   57              kind = "motion" if domain == "motion" else "manipulation"
   58              if action is not None:
   59                  steps.append({"kind": kind, "action_id": action.action_id, "description": action.label, **extra})
   60              else:  # what the operator asked for does not exist on this robot: say so, never substitute
   61                  steps.append({"kind": "report", "description": f"No {' '.join(words)} action in this robot's {domain} catalog"})
   62  
   63          if any(w in text for w in ("status", "check", "inspect")):
   64              steps += [{"kind": "inspect_state", "target": "health", "description": "Read robot health"},
   65                        {"kind": "inspect_state", "target": "sensors", "description": "Read sensor state"}]
   66          if "wave" in text:
   67              steps.append({"kind": "inspect_state", "target": "health", "description": "Read robot health"})
   68              command("motion", "wave")
   69          if "open" in text and "hand" in text:
   70              command("manipulation", "hand_open")
   71          if "close" in text and "hand" in text:
   72              command("manipulation", "hand_close")
   73          if "grasp" in text:
   74              closure = next((n for n in _numbers(text) if 0 <= n <= 1), 0.5)
   75              command("manipulation", "grasp", closure=closure)
   76          if "go to" in text or "navigate" in text:
   77              xy = _numbers(text) + [0.0, 0.0]
   78              steps.append({"kind": "navigate", "pose": {"frame": "map", "x": xy[0], "y": xy[1]}, "description": "Navigation goal"})
   79          if "wait" in text:
   80              steps.append({"kind": "wait", "condition": "no_active_motion", "description": "Wait until no motion is active"})
   81          # Hazardous requests are proposed as asked; the orchestrator refuses protected actions.
   82          for phrase, ids in (("damp", ("damp", "mode_damping")), ("zero torque", ("zero_torque",)), ("lie down", ("stand_to_lie", "lie_down"))):
   83              if phrase in text:
   84                  action = next((a for a in context.actions if a.domain == "motion" and a.action_id in ids), None)
   85                  if action is not None:
   86                      steps.append({"kind": "motion", "action_id": action.action_id, "description": action.label})
   87          if steps:
   88              steps.append({"kind": "report", "description": "Report the result"})
   89          return {"summary": f"{len(steps)} step(s) for: {intent[:120]}", "steps": steps}
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Task planners for the AI layer (Stage 28): provider-independent, no robot authority. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | A planner turns an operator intent and a robot's common ``AiContext`` into a | Statement / continuation | Contributes A planner turns an operator intent and a robot's common ``AiContext`` into a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | raw plan proposal (plain JSON, as a language model would return it). It never | Statement / continuation | Contributes raw plan proposal (plain JSON, as a language model would return it). It never to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | sees vendor objects and never dispatches anything: the ``TaskService`` | Statement / continuation | Contributes sees vendor objects and never dispatches anything: the ``TaskService`` to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | validates every proposal against the strict ``PlanProposal`` model and the | Statement / continuation | Contributes validates every proposal against the strict ``PlanProposal`` model and the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | robot's own catalogs and policies before anything can run. | Statement / continuation | Contributes robot's own catalogs and policies before anything can run. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | ``MockPlanner`` is the only planner in this project: deterministic keyword | Statement / continuation | Contributes ``MockPlanner`` is the only planner in this project: deterministic keyword to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | rules over the context's catalogs (no LLM / VLM is integrated and no model | Statement / continuation | Contributes rules over the context's catalogs (no LLM / VLM is integrated and no model to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | provider is called). Another planner plugs in through the same protocol. | Statement / continuation | Contributes provider is called). Another planner plugs in through the same protocol. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | import re | Python import | import re | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from typing import Any, Optional, Protocol | Python import | from typing import Any, Optional, Protocol | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | from app.models.ai_tasks import AiContext, ContextAction | Python import | from app.models.ai_tasks import AiContext, ContextAction | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | class TaskPlanner(Protocol): | Class definition | Binds TaskPlanner with bases Protocol. | Class body is evaluated when the definition is reached. | TaskPlanner |
| 23 | name: str | Assignment / annotation | Updates name from (annotation only). | Evaluated in TaskPlanner; state changes may affect later calls. | name |
| 24 | detail: str | Assignment / annotation | Updates detail from (annotation only). | Evaluated in TaskPlanner; state changes may affect later calls. | detail |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | def propose(self, intent: str, context: AiContext) -&gt; Any: | Function definition | Binds propose with arguments self, intent: str, context: AiContext . | Defines the callable during module or class initialization; body runs on invocation. | propose |
| 27 | """A raw proposal ({"summary": ..., "steps": [...]}); validated by the caller, never trusted.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 28 | ... | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | def _find(context: AiContext, domain: str, *words: str) -&gt; Optional[ContextAction]: | Function definition | Binds _find with arguments context: AiContext, domain: str, *words: str . | Defines the callable during module or class initialization; body runs on invocation. | _find |
| 32 | """The first action of ``domain`` whose id contains every word (catalog order).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 33 | return next((a for a in context.actions if a.domain == domain and all(w in a.action_id for w in words)), None) | Return | Exits with next((a for a in context.actions if a.domain == domain and all((w in a.action_id for w in words))), None). | Control and any result return to the caller. | Caller |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | def _numbers(text: str) -&gt; list[float]: | Function definition | Binds _numbers with arguments text: str . | Defines the callable during module or class initialization; body runs on invocation. | _numbers |
| 37 | return [float(n) for n in re.findall(r"-?\\d+(?:\\.\\d+)?", text)] | Return | Exits with [float(n) for n in re.findall('-?\\\\d+(?:\\\\.\\\\d+)?', text)]. | Control and any result return to the caller. | Caller |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | class MockPlanner: | Class definition | Binds MockPlanner with bases object. | Class body is evaluated when the definition is reached. | MockPlanner |
| 41 | """Deterministic rule-based planner: keywords → steps naming the robot's own catalog actions. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | Phrases: "status" / "check" (inspect), "wave", "open hand" / "close hand" / "grasp", | Statement / continuation | Contributes Phrases: "status" / "check" (inspect), "wave", "open hand" / "close hand" / "grasp", to the surrounding expression, declaration or configuration. | Interpreted in MockPlanner; effects depend on adjacent lines. | Enclosing construct |
| 44 | "go to X Y" (navigation), "wait", "damp" / "zero torque" / "lie down" (protected actions: | Statement / continuation | Contributes "go to X Y" (navigation), "wait", "damp" / "zero torque" / "lie down" (protected actions: to the surrounding expression, declaration or configuration. | Interpreted in MockPlanner; effects depend on adjacent lines. | Enclosing construct |
| 45 | proposed as asked, refused by the orchestrator). Anything else: no steps. | Statement / continuation | Contributes proposed as asked, refused by the orchestrator). Anything else: no steps. to the surrounding expression, declaration or configuration. | Interpreted in MockPlanner; effects depend on adjacent lines. | Enclosing construct |
| 46 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in MockPlanner; effects depend on adjacent lines. | Enclosing construct |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | name = "mock" | Assignment / annotation | Updates name from 'mock'. | Evaluated in MockPlanner; state changes may affect later calls. | name |
| 49 | detail = "Deterministic rule-based mock planner over the robot's own catalogs; no LLM / VLM or model provider is integrated" | Assignment / annotation | Updates detail from "Deterministic rule-based mock planner over the robot's own catalogs; no LLM / VLM or model provider is integrated". | Evaluated in MockPlanner; state changes may affect later calls. | detail |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | def propose(self, intent: str, context: AiContext) -&gt; Any: | Function definition | Binds propose with arguments self, intent: str, context: AiContext . | Defines the callable during module or class initialization; body runs on invocation. | propose |
| 52 | text = intent.lower() | Assignment / annotation | Updates text from intent.lower(). | Evaluated in MockPlanner.propose; state changes may affect later calls. | text |
| 53 | steps: list[dict[str, Any]] = [] | Assignment / annotation | Updates steps from []. | Evaluated in MockPlanner.propose; state changes may affect later calls. | steps |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | def command(domain: str, *words: str, **extra: Any) -&gt; None: | Function definition | Binds command with arguments domain: str, *words: str, **extra: Any . | Defines the callable during module or class initialization; body runs on invocation. | command |
| 56 | action = _find(context, domain, *words) | Assignment / annotation | Updates action from _find(context, domain, *words). | Evaluated in MockPlanner.propose.command; state changes may affect later calls. | action |
| 57 | kind = "motion" if domain == "motion" else "manipulation" | Assignment / annotation | Updates kind from 'motion' if domain == 'motion' else 'manipulation'. | Evaluated in MockPlanner.propose.command; state changes may affect later calls. | kind |
| 58 | if action is not None: | Conditional | Checks action is not None. | Only the matching branch executes in MockPlanner.propose.command. | Branch body |
| 59 | steps.append({"kind": kind, "action_id": action.action_id, "description": action.label, **extra}) | Function or method call | Applies steps.append to {'kind': kind, 'action_id': action.action_id, 'description': action.label, **extra}. | Runs when MockPlanner.propose.command reaches the expression. | steps.append |
| 60 | else:  # what the operator asked for does not exist on this robot: say so, never substitute | Statement / continuation | Contributes else: # what the operator asked for does not exist on this robot: say so, never substitute to the surrounding expression, declaration or configuration. | Interpreted in MockPlanner.propose.command; effects depend on adjacent lines. | Enclosing construct |
| 61 | steps.append({"kind": "report", "description": f"No {' '.join(words)} action in this robot's {domain} catalog"}) | Function or method call | Applies steps.append to {'kind': 'report', 'description': f"No {' '.join(words)} action in this robot's {domain} catalog"}. | Runs when MockPlanner.propose.command reaches the expression. | steps.append |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | if any(w in text for w in ("status", "check", "inspect")): | Conditional | Checks any((w in text for w in ('status', 'check', 'inspect'))). | Only the matching branch executes in MockPlanner.propose. | Branch body |
| 64 | steps += [{"kind": "inspect_state", "target": "health", "description": "Read robot health"}, | Assignment / annotation | Updates steps from [{'kind': 'inspect_state', 'target': 'health', 'description': 'Read robot health'}, {'kind': 'inspect_state', 'target': 'sensors', 'description': 'Read sensor …. | Evaluated in MockPlanner.propose; state changes may affect later calls. | steps |
| 65 | {"kind": "inspect_state", "target": "sensors", "description": "Read sensor state"}] | Statement / continuation | Contributes {"kind": "inspect_state", "target": "sensors", "description": "Read sensor state"}] to the surrounding expression, declaration or configuration. | Interpreted in MockPlanner.propose; effects depend on adjacent lines. | Enclosing construct |
| 66 | if "wave" in text: | Conditional | Checks 'wave' in text. | Only the matching branch executes in MockPlanner.propose. | Branch body |
| 67 | steps.append({"kind": "inspect_state", "target": "health", "description": "Read robot health"}) | Function or method call | Applies steps.append to {'kind': 'inspect_state', 'target': 'health', 'description': 'Read robot health'}. | Runs when MockPlanner.propose reaches the expression. | steps.append |
| 68 | command("motion", "wave") | Function or method call | Applies command to 'motion', 'wave'. | Runs when MockPlanner.propose reaches the expression. | command |
| 69 | if "open" in text and "hand" in text: | Conditional | Checks 'open' in text and 'hand' in text. | Only the matching branch executes in MockPlanner.propose. | Branch body |
| 70 | command("manipulation", "hand_open") | Function or method call | Applies command to 'manipulation', 'hand_open'. | Runs when MockPlanner.propose reaches the expression. | command |
| 71 | if "close" in text and "hand" in text: | Conditional | Checks 'close' in text and 'hand' in text. | Only the matching branch executes in MockPlanner.propose. | Branch body |
| 72 | command("manipulation", "hand_close") | Function or method call | Applies command to 'manipulation', 'hand_close'. | Runs when MockPlanner.propose reaches the expression. | command |
| 73 | if "grasp" in text: | Conditional | Checks 'grasp' in text. | Only the matching branch executes in MockPlanner.propose. | Branch body |
| 74 | closure = next((n for n in _numbers(text) if 0 &lt;= n &lt;= 1), 0.5) | Assignment / annotation | Updates closure from next((n for n in _numbers(text) if 0 &lt;= n &lt;= 1), 0.5). | Evaluated in MockPlanner.propose; state changes may affect later calls. | closure |
| 75 | command("manipulation", "grasp", closure=closure) | Function or method call | Applies command to 'manipulation', 'grasp'. | Runs when MockPlanner.propose reaches the expression. | command |
| 76 | if "go to" in text or "navigate" in text: | Conditional | Checks 'go to' in text or 'navigate' in text. | Only the matching branch executes in MockPlanner.propose. | Branch body |
| 77 | xy = _numbers(text) + [0.0, 0.0] | Assignment / annotation | Updates xy from _numbers(text) + [0.0, 0.0]. | Evaluated in MockPlanner.propose; state changes may affect later calls. | xy |
| 78 | steps.append({"kind": "navigate", "pose": {"frame": "map", "x": xy[0], "y": xy[1]}, "description": "Navigation goal"}) | Function or method call | Applies steps.append to {'kind': 'navigate', 'pose': {'frame': 'map', 'x': xy[0], 'y': xy[1]}, 'description': 'Navigation goal'}. | Runs when MockPlanner.propose reaches the expression. | steps.append |
| 79 | if "wait" in text: | Conditional | Checks 'wait' in text. | Only the matching branch executes in MockPlanner.propose. | Branch body |
| 80 | steps.append({"kind": "wait", "condition": "no_active_motion", "description": "Wait until no motion is active"}) | Function or method call | Applies steps.append to {'kind': 'wait', 'condition': 'no_active_motion', 'description': 'Wait until no motion is active'}. | Runs when MockPlanner.propose reaches the expression. | steps.append |
| 81 | # Hazardous requests are proposed as asked; the orchestrator refuses protected actions. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 | for phrase, ids in (("damp", ("damp", "mode_damping")), ("zero torque", ("zero_torque",)), ("lie down", ("stand_to_lie", "lie_down"))): | Iteration | Binds (phrase, ids) for members of (('damp', ('damp', 'mode_damping')), ('zero torque', ('zero_torque',)), ('lie down', ('stand_to_lie', 'lie_down'))). | Repeats the enclosed operations in MockPlanner.propose. | Loop body |
| 83 | if phrase in text: | Conditional | Checks phrase in text. | Only the matching branch executes in MockPlanner.propose. | Branch body |
| 84 | action = next((a for a in context.actions if a.domain == "motion" and a.action_id in ids), None) | Assignment / annotation | Updates action from next((a for a in context.actions if a.domain == 'motion' and a.action_id in ids), None). | Evaluated in MockPlanner.propose; state changes may affect later calls. | action |
| 85 | if action is not None: | Conditional | Checks action is not None. | Only the matching branch executes in MockPlanner.propose. | Branch body |
| 86 | steps.append({"kind": "motion", "action_id": action.action_id, "description": action.label}) | Function or method call | Applies steps.append to {'kind': 'motion', 'action_id': action.action_id, 'description': action.label}. | Runs when MockPlanner.propose reaches the expression. | steps.append |
| 87 | if steps: | Conditional | Checks steps. | Only the matching branch executes in MockPlanner.propose. | Branch body |
| 88 | steps.append({"kind": "report", "description": "Report the result"}) | Function or method call | Applies steps.append to {'kind': 'report', 'description': 'Report the result'}. | Runs when MockPlanner.propose reaches the expression. | steps.append |
| 89 | return {"summary": f"{len(steps)} step(s) for: {intent[:120]}", "steps": steps} | Return | Exits with {'summary': f'{len(steps)} step(s) for: {intent[:120]}', 'steps': steps}. | Control and any result return to the caller. | Caller |

<a id="f-54565e7aca8f78"></a>

#### 10.341 Booster_T2/dashboard/backend/app/services/command_guard.py

- Package and format — · python · dashboard Python service. 75 lines.
- Role Command target isolation (Stage 05.05, gap G23)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/services/command_policy.py](#f-57b5b05689db41), [Booster_T2/dashboard/backend/app/services/errors.py](#f-55742bf496bd1c).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_service.py](part_038.md#f-7eab64a7f8a71c), [Booster_T2/dashboard/backend/app/robots/booster_t2/teleop_service.py](part_039.md#f-bc0c236ff9ecd0), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/services/navigation_service.py](part_042.md#f-9d557791aeca0c), [Booster_T2/dashboard/backend/tests/manipulation_fakes.py](part_044.md#f-72081d41a6b7ee), [Booster_T2/dashboard/backend/tests/test_adapter_framework.py](part_044.md#f-f44f6f78f595d2), [Booster_T2/dashboard/backend/tests/test_command_target_guard.py](part_045.md#f-14d35e15cdc0cb), [Booster_T2/dashboard/backend/tests/test_identity_contract.py](part_046.md#f-3b52bfb50b4310).
- Definitions ActiveRobotSource L28, CommandGate L34, CommandTargetMismatch L40, ensure_command_target L60, active L31, command_block L37, __init__ L43.

**Original source with line numbers**

```python
    1  """Command target isolation (Stage 05.05, gap G23).
    2  
    3  Each command path serves exactly one robot (``command_robot_id``): today the
    4  Booster T2 ROS teleop topics and the T2 motion catalog. A command is only
    5  accepted while that robot is the active robot. Otherwise it is rejected
    6  before any side effect: it is never retargeted, never falls back to another
    7  robot, and never changes the active robot.
    8  
    9  Stage 10: when the active-robot source is the runtime manager it also
   10  answers ``command_block`` (503 RUNTIME_UNAVAILABLE). Since Stage 21 the rule
   11  is the one command policy (``command_policy``): movement needs a RUNNING
   12  runtime and a CONNECTED command path; STOP needs a RUNNING runtime; dry runs
   13  and simulations need neither. Same guard, same error model; no second one.
   14  """
   15  
   16  from __future__ import annotations
   17  
   18  from typing import Optional, Protocol
   19  
   20  from app.models.common import ErrorCode
   21  from app.models.robots import RobotDescriptor
   22  from app.services.command_policy import CommandKind
   23  from app.services.errors import ApiProblem
   24  
   25  MISMATCH_CODE = ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH.value
   26  
   27  
   28  class ActiveRobotSource(Protocol):
   29      """What the guard needs from the registry: the active robot only."""
   30  
   31      def active(self) -> RobotDescriptor: ...
   32  
   33  
   34  class CommandGate(ActiveRobotSource, Protocol):
   35      """An active-robot source that also knows lifecycle state (RobotRuntimeManager)."""
   36  
   37      def command_block(self, robot_id: str, command: str, kind: "CommandKind" = ...) -> Optional[ApiProblem]: ...
   38  
   39  
   40  class CommandTargetMismatch(ApiProblem, RuntimeError):
   41      """HTTP 409 ``ROBOT_COMMAND_TARGET_MISMATCH``; ``robot_id`` is the command's robot."""
   42  
   43      def __init__(self, active_robot_id: str, command_robot_id: str, command: str) -> None:
   44          self.active_robot_id = active_robot_id
   45          self.command_robot_id = command_robot_id
   46          self.command = command
   47          super().__init__(
   48              ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH,
   49              f"{command} refused: the active robot is {active_robot_id}, "
   50              f"but this command path serves {command_robot_id}",
   51              robot_id=command_robot_id,
   52              details={
   53                  "active_robot_id": active_robot_id,
   54                  "command_robot_id": command_robot_id,
   55                  "command": command,
   56              },
   57          )
   58  
   59  
   60  def ensure_command_target(
   61      registry: ActiveRobotSource, command_robot_id: str, command: str, kind: CommandKind = CommandKind.MOVEMENT
   62  ) -> None:
   63      """Raise CommandTargetMismatch unless the active robot is the command's robot,
   64      then the lifecycle refusal of a ``CommandGate`` source, if any.
   65  
   66      ``kind`` (Stage 21) selects the command policy row: movement (default, the
   67      strictest), stop, or software (dry run / simulation)."""
   68      active_id = registry.active().id
   69      if active_id != command_robot_id:
   70          raise CommandTargetMismatch(active_id, command_robot_id, command)
   71      gate = getattr(registry, "command_block", None)
   72      if gate is not None:
   73          problem = gate(command_robot_id, command, kind)
   74          if problem is not None:
   75              raise problem
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Command target isolation (Stage 05.05, gap G23). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Each command path serves exactly one robot (``command_robot_id``): today the | Statement / continuation | Contributes Each command path serves exactly one robot (``command_robot_id``): today the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | Booster T2 ROS teleop topics and the T2 motion catalog. A command is only | Statement / continuation | Contributes Booster T2 ROS teleop topics and the T2 motion catalog. A command is only to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | accepted while that robot is the active robot. Otherwise it is rejected | Statement / continuation | Contributes accepted while that robot is the active robot. Otherwise it is rejected to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | before any side effect: it is never retargeted, never falls back to another | Statement / continuation | Contributes before any side effect: it is never retargeted, never falls back to another to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | robot, and never changes the active robot. | Statement / continuation | Contributes robot, and never changes the active robot. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | Stage 10: when the active-robot source is the runtime manager it also | Statement / continuation | Contributes Stage 10: when the active-robot source is the runtime manager it also to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | answers ``command_block`` (503 RUNTIME_UNAVAILABLE). Since Stage 21 the rule | Statement / continuation | Contributes answers ``command_block`` (503 RUNTIME_UNAVAILABLE). Since Stage 21 the rule to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | is the one command policy (``command_policy``): movement needs a RUNNING | Statement / continuation | Contributes is the one command policy (``command_policy``): movement needs a RUNNING to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | runtime and a CONNECTED command path; STOP needs a RUNNING runtime; dry runs | Statement / continuation | Contributes runtime and a CONNECTED command path; STOP needs a RUNNING runtime; dry runs to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | and simulations need neither. Same guard, same error model; no second one. | Statement / continuation | Contributes and simulations need neither. Same guard, same error model; no second one. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from typing import Optional, Protocol | Python import | from typing import Optional, Protocol | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | from app.models.common import ErrorCode | Python import | from app.models.common import ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.models.robots import RobotDescriptor | Python import | from app.models.robots import RobotDescriptor | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.services.command_policy import CommandKind | Python import | from app.services.command_policy import CommandKind | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | MISMATCH_CODE = ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH.value | Assignment / annotation | Updates MISMATCH_CODE from ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH.value. | Evaluated in module / file scope; state changes may affect later calls. | MISMATCH_CODE |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | class ActiveRobotSource(Protocol): | Class definition | Binds ActiveRobotSource with bases Protocol. | Class body is evaluated when the definition is reached. | ActiveRobotSource |
| 29 | """What the guard needs from the registry: the active robot only.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | def active(self) -&gt; RobotDescriptor: ... | Function definition | Binds active with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | active |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | class CommandGate(ActiveRobotSource, Protocol): | Class definition | Binds CommandGate with bases ActiveRobotSource, Protocol. | Class body is evaluated when the definition is reached. | CommandGate |
| 35 | """An active-robot source that also knows lifecycle state (RobotRuntimeManager).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | def command_block(self, robot_id: str, command: str, kind: "CommandKind" = ...) -&gt; Optional[ApiProblem]: ... | Function definition | Binds command_block with arguments self, robot_id: str, command: str, kind: 'CommandKind'=... . | Defines the callable during module or class initialization; body runs on invocation. | command_block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | class CommandTargetMismatch(ApiProblem, RuntimeError): | Class definition | Binds CommandTargetMismatch with bases ApiProblem, RuntimeError. | Class body is evaluated when the definition is reached. | CommandTargetMismatch |
| 41 | """HTTP 409 ``ROBOT_COMMAND_TARGET_MISMATCH``; ``robot_id`` is the command's robot.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | def __init__(self, active_robot_id: str, command_robot_id: str, command: str) -&gt; None: | Function definition | Binds __init__ with arguments self, active_robot_id: str, command_robot_id: str, command: str . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 44 | self.active_robot_id = active_robot_id | Assignment / annotation | Updates self.active_robot_id from active_robot_id. | Evaluated in CommandTargetMismatch.__init__; state changes may affect later calls. | self.active_robot_id |
| 45 | self.command_robot_id = command_robot_id | Assignment / annotation | Updates self.command_robot_id from command_robot_id. | Evaluated in CommandTargetMismatch.__init__; state changes may affect later calls. | self.command_robot_id |
| 46 | self.command = command | Assignment / annotation | Updates self.command from command. | Evaluated in CommandTargetMismatch.__init__; state changes may affect later calls. | self.command |
| 47 | super().__init__( | Function or method call | Applies super().__init__ to ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH, f'{command} refused: the active robot is {active_robot_id}, but this command path serves {command_robot…. | Runs when CommandTargetMismatch.__init__ reaches the expression. | super().__init__ |
| 48 | ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH, | Statement / continuation | Contributes ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH, to the surrounding expression, declaration or configuration. | Interpreted in CommandTargetMismatch.__init__; effects depend on adjacent lines. | Enclosing construct |
| 49 | f"{command} refused: the active robot is {active_robot_id}, " | Statement / continuation | Contributes f"{command} refused: the active robot is {active_robot_id}, " to the surrounding expression, declaration or configuration. | Interpreted in CommandTargetMismatch.__init__; effects depend on adjacent lines. | Enclosing construct |
| 50 | f"but this command path serves {command_robot_id}", | Statement / continuation | Contributes f"but this command path serves {command_robot_id}", to the surrounding expression, declaration or configuration. | Interpreted in CommandTargetMismatch.__init__; effects depend on adjacent lines. | Enclosing construct |
| 51 | robot_id=command_robot_id, | Statement / continuation | Contributes robot_id=command_robot_id, to the surrounding expression, declaration or configuration. | Interpreted in CommandTargetMismatch.__init__; effects depend on adjacent lines. | Enclosing construct |
| 52 | details={ | Statement / continuation | Contributes details={ to the surrounding expression, declaration or configuration. | Interpreted in CommandTargetMismatch.__init__; effects depend on adjacent lines. | Enclosing construct |
| 53 | "active_robot_id": active_robot_id, | Statement / continuation | Contributes "active_robot_id": active_robot_id, to the surrounding expression, declaration or configuration. | Interpreted in CommandTargetMismatch.__init__; effects depend on adjacent lines. | Enclosing construct |
| 54 | "command_robot_id": command_robot_id, | Statement / continuation | Contributes "command_robot_id": command_robot_id, to the surrounding expression, declaration or configuration. | Interpreted in CommandTargetMismatch.__init__; effects depend on adjacent lines. | Enclosing construct |
| 55 | "command": command, | Statement / continuation | Contributes "command": command, to the surrounding expression, declaration or configuration. | Interpreted in CommandTargetMismatch.__init__; effects depend on adjacent lines. | Enclosing construct |
| 56 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | def ensure_command_target( | Function definition | Binds ensure_command_target with arguments registry: ActiveRobotSource, command_robot_id: str, command: str, kind: CommandKind=CommandKind.MOVEMENT . | Defines the callable during module or class initialization; body runs on invocation. | ensure_command_target |
| 61 | registry: ActiveRobotSource, command_robot_id: str, command: str, kind: CommandKind = CommandKind.MOVEMENT | Statement / continuation | Contributes registry: ActiveRobotSource, command_robot_id: str, command: str, kind: CommandKind = CommandKind.MOVEMENT to the surrounding expression, declaration or configuration. | Interpreted in ensure_command_target; effects depend on adjacent lines. | Enclosing construct |
| 62 | ) -&gt; None: | Statement / continuation | Contributes ) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in ensure_command_target; effects depend on adjacent lines. | Enclosing construct |
| 63 | """Raise CommandTargetMismatch unless the active robot is the command's robot, | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 64 | then the lifecycle refusal of a ``CommandGate`` source, if any. | Statement / continuation | Contributes then the lifecycle refusal of a ``CommandGate`` source, if any. to the surrounding expression, declaration or configuration. | Interpreted in ensure_command_target; effects depend on adjacent lines. | Enclosing construct |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | ``kind`` (Stage 21) selects the command policy row: movement (default, the | Statement / continuation | Contributes ``kind`` (Stage 21) selects the command policy row: movement (default, the to the surrounding expression, declaration or configuration. | Interpreted in ensure_command_target; effects depend on adjacent lines. | Enclosing construct |
| 67 | strictest), stop, or software (dry run / simulation).""" | Statement / continuation | Contributes strictest), stop, or software (dry run / simulation).""" to the surrounding expression, declaration or configuration. | Interpreted in ensure_command_target; effects depend on adjacent lines. | Enclosing construct |
| 68 | active_id = registry.active().id | Assignment / annotation | Updates active_id from registry.active().id. | Evaluated in ensure_command_target; state changes may affect later calls. | active_id |
| 69 | if active_id != command_robot_id: | Conditional | Checks active_id != command_robot_id. | Only the matching branch executes in ensure_command_target. | Branch body |
| 70 | raise CommandTargetMismatch(active_id, command_robot_id, command) | Exception | Raises CommandTargetMismatch(active_id, command_robot_id, command). | Unwinds until a compatible handler catches it. | Exception handlers |
| 71 | gate = getattr(registry, "command_block", None) | Assignment / annotation | Updates gate from getattr(registry, 'command_block', None). | Evaluated in ensure_command_target; state changes may affect later calls. | gate |
| 72 | if gate is not None: | Conditional | Checks gate is not None. | Only the matching branch executes in ensure_command_target. | Branch body |
| 73 | problem = gate(command_robot_id, command, kind) | Assignment / annotation | Updates problem from gate(command_robot_id, command, kind). | Evaluated in ensure_command_target; state changes may affect later calls. | problem |
| 74 | if problem is not None: | Conditional | Checks problem is not None. | Only the matching branch executes in ensure_command_target. | Branch body |
| 75 | raise problem | Exception | Raises problem. | Unwinds until a compatible handler catches it. | Exception handlers |

<a id="f-57b5b05689db41"></a>

#### 10.342 Booster_T2/dashboard/backend/app/services/command_policy.py

- Package and format — · python · dashboard Python service. 132 lines.
- Role Command permission policy (Stage 21): the one lifecycle and connection rule..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/runtime.py](part_037.md#f-4448b6ac67adf6), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](part_040.md#f-283b9e3d572616).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_service.py](part_038.md#f-7eab64a7f8a71c), [Booster_T2/dashboard/backend/app/robots/booster_t2/teleop_service.py](part_039.md#f-bc0c236ff9ecd0), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/services/command_guard.py](#f-54565e7aca8f78), [Booster_T2/dashboard/backend/app/services/navigation_service.py](part_042.md#f-9d557791aeca0c), [Booster_T2/dashboard/backend/app/services/physical_policy.py](part_042.md#f-a83ed31c73b38e), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/dashboard/backend/tests/manipulation_fakes.py](part_044.md#f-72081d41a6b7ee), [Booster_T2/dashboard/backend/tests/test_command_policy.py](part_045.md#f-452104616232c8).
- Definitions CommandKind L51, CommandReason L57, command_kind L85, command_path_connection L91, CommandConditions L98, Refusal L107, command_refusal L113.

**Original source with line numbers**

```python
    1  """Command permission policy (Stage 21): the one lifecycle and connection rule.
    2  
    3  Every command path (Teleop, Motions, later ones) reaches it through the
    4  command guard (``ensure_command_target`` -> ``RobotRuntimeManager.command_block``),
    5  always with the target robot's own state. Robot-specific prerequisites
    6  (Booster deadman / lease, Unitree enabled / initialized / armed, validation)
    7  stay in each robot's path; physical execution has its own policy (Stage 22).
    8  
    9  Command kinds:
   10  
   11  * ``movement``: moves the robot or enables motion (teleop velocity,
   12    deadman, execute request; physical motion requests).
   13  * ``stop``: the teleop STOP (zero velocity, deadman and execute released);
   14    it only restricts motion.
   15  * ``software``: dry runs and simulations; nothing reaches the robot.
   16  
   17  Matrix (first refusal wins):
   18  
   19  ==================  ==========  ==========  ==========
   20  condition           movement    stop        software
   21  ==================  ==========  ==========  ==========
   22  switching           refused     refused     refused
   23  runtime FAILED      refused     refused     allowed
   24  runtime not RUNNING refused     refused     allowed
   25  link CONNECTED      allowed     allowed     allowed
   26  link DEGRADED       refused*    allowed     allowed
   27  link CONNECTING     refused     allowed     allowed
   28  link RECONNECTING   refused     allowed     allowed
   29  link STALE          refused     allowed     allowed
   30  link OFFLINE        refused     allowed     allowed
   31  link ERROR          refused     allowed     allowed
   32  ==================  ==========  ==========  ==========
   33  
   34  The link is the worst state of the hops on the command path
   35  (``ConnectionHop.command_path``): *a degraded hop off the command path does
   36  not refuse movement. STOP keeps the Stage 10 rule: it passes every link state
   37  while the runtime runs (it only restricts motion; the robot's path reports
   38  a publish failure itself). Software modes need neither the runtime nor the
   39  link, only the target and no switch.
   40  """
   41  
   42  from __future__ import annotations
   43  
   44  from dataclasses import dataclass, field
   45  from enum import Enum
   46  from typing import Any, Iterable, Optional
   47  
   48  from app.models.runtime import ConnectionHop, ConnectionState, RuntimeState, worst_connection
   49  
   50  
   51  class CommandKind(str, Enum):
   52      MOVEMENT = "movement"
   53      STOP = "stop"
   54      SOFTWARE = "software"
   55  
   56  
   57  class CommandReason(str, Enum):
   58      """Structured refusal reasons (``details.reason`` of the common error)."""
   59  
   60      SWITCHING = "switching"
   61      RUNTIME_FAILED = "runtime_failed"
   62      RUNTIME_UNAVAILABLE = "runtime_unavailable"
   63      CONNECTING = "connecting"
   64      RECONNECTING = "reconnecting"
   65      TELEMETRY_STALE = "telemetry_stale"
   66      ROBOT_OFFLINE = "robot_offline"
   67      CONNECTION_ERROR = "connection_error"
   68      COMMAND_PATH_DEGRADED = "command_path_degraded"
   69      # Raised by the paths and policies around this one (same vocabulary).
   70      COMMANDS_DISABLED = "commands_disabled"
   71      CAPABILITY_UNAVAILABLE = "capability_unavailable"
   72      PHYSICAL_EXECUTION_DISABLED = "physical_execution_disabled"
   73  
   74  
   75  CONNECTION_REASONS: dict[ConnectionState, CommandReason] = {
   76      ConnectionState.DEGRADED: CommandReason.COMMAND_PATH_DEGRADED,
   77      ConnectionState.CONNECTING: CommandReason.CONNECTING,
   78      ConnectionState.RECONNECTING: CommandReason.RECONNECTING,
   79      ConnectionState.STALE: CommandReason.TELEMETRY_STALE,
   80      ConnectionState.OFFLINE: CommandReason.ROBOT_OFFLINE,
   81      ConnectionState.ERROR: CommandReason.CONNECTION_ERROR,
   82  }
   83  
   84  
   85  def command_kind(mode: Any) -> CommandKind:
   86      """The policy row of a motion request mode: dry runs and simulations are software-only."""
   87      value = getattr(mode, "value", mode)
   88      return CommandKind.SOFTWARE if value in ("dry_run", "simulate") else CommandKind.MOVEMENT
   89  
   90  
   91  def command_path_connection(hops: Iterable[ConnectionHop], fallback: ConnectionState) -> ConnectionState:
   92      """Worst state of the hops a command travels; ``fallback`` when no hop is reported."""
   93      states = [h.state for h in hops if h.command_path]
   94      return worst_connection(states) if states else fallback
   95  
   96  
   97  @dataclass(frozen=True)
   98  class CommandConditions:
   99      """One robot's state as the policy sees it (never another robot's)."""
  100  
  101      runtime_state: RuntimeState
  102      command_connection: ConnectionState
  103      switching: Optional[tuple[str, str]] = None
  104  
  105  
  106  @dataclass(frozen=True)
  107  class Refusal:
  108      reason: CommandReason
  109      message: str
  110      details: dict[str, Any] = field(default_factory=dict)
  111  
  112  
  113  def command_refusal(robot_id: str, command: str, kind: CommandKind, conditions: CommandConditions) -> Optional[Refusal]:
  114      """Why ``command`` (of ``kind``) for ``robot_id`` must be refused now, or None."""
  115      if conditions.switching is not None:
  116          a, b = conditions.switching
  117          return Refusal(CommandReason.SWITCHING, f"{command} refused: the active robot is switching ({a} -> {b})",
  118                         {"from_robot_id": a, "to_robot_id": b})
  119      if kind == CommandKind.SOFTWARE:
  120          return None
  121      state = conditions.runtime_state
  122      if state != RuntimeState.RUNNING:
  123          reason = CommandReason.RUNTIME_FAILED if state == RuntimeState.FAILED else CommandReason.RUNTIME_UNAVAILABLE
  124          return Refusal(reason, f"{command} refused: the {robot_id} runtime is {state.value}", {"runtime_state": state.value})
  125      if kind == CommandKind.STOP:
  126          return None
  127      link = conditions.command_connection
  128      if link != ConnectionState.CONNECTED:
  129          only_stop = "; only STOP is accepted"
  130          return Refusal(CONNECTION_REASONS[link], f"{command} refused: {robot_id} is {link.value}{only_stop}",
  131                         {"connection_state": link.value})
  132      return None
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Command permission policy (Stage 21): the one lifecycle and connection rule. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Every command path (Teleop, Motions, later ones) reaches it through the | Statement / continuation | Contributes Every command path (Teleop, Motions, later ones) reaches it through the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | command guard (``ensure_command_target`` -&gt; ``RobotRuntimeManager.command_block``), | Statement / continuation | Contributes command guard (``ensure_command_target`` -&gt; ``RobotRuntimeManager.command_block``), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | always with the target robot's own state. Robot-specific prerequisites | Statement / continuation | Contributes always with the target robot's own state. Robot-specific prerequisites to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | (Booster deadman / lease, Unitree enabled / initialized / armed, validation) | Statement / continuation | Contributes (Booster deadman / lease, Unitree enabled / initialized / armed, validation) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | stay in each robot's path; physical execution has its own policy (Stage 22). | Statement / continuation | Contributes stay in each robot's path; physical execution has its own policy (Stage 22). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | Command kinds: | Statement / continuation | Contributes Command kinds: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | * ``movement``: moves the robot or enables motion (teleop velocity, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | deadman, execute request; physical motion requests). | Statement / continuation | Contributes deadman, execute request; physical motion requests). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | * ``stop``: the teleop STOP (zero velocity, deadman and execute released); | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | it only restricts motion. | Statement / continuation | Contributes it only restricts motion. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | * ``software``: dry runs and simulations; nothing reaches the robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | Matrix (first refusal wins): | Statement / continuation | Contributes Matrix (first refusal wins): to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | ==================  ==========  ==========  ========== | Statement / continuation | Contributes ================== ========== ========== ========== to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | condition           movement    stop        software | Statement / continuation | Contributes condition movement stop software to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | ==================  ==========  ==========  ========== | Statement / continuation | Contributes ================== ========== ========== ========== to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | switching           refused     refused     refused | Statement / continuation | Contributes switching refused refused refused to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | runtime FAILED      refused     refused     allowed | Statement / continuation | Contributes runtime FAILED refused refused allowed to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | runtime not RUNNING refused     refused     allowed | Statement / continuation | Contributes runtime not RUNNING refused refused allowed to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | link CONNECTED      allowed     allowed     allowed | Statement / continuation | Contributes link CONNECTED allowed allowed allowed to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | link DEGRADED       refused*    allowed     allowed | Statement / continuation | Contributes link DEGRADED refused* allowed allowed to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | link CONNECTING     refused     allowed     allowed | Statement / continuation | Contributes link CONNECTING refused allowed allowed to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | link RECONNECTING   refused     allowed     allowed | Statement / continuation | Contributes link RECONNECTING refused allowed allowed to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | link STALE          refused     allowed     allowed | Statement / continuation | Contributes link STALE refused allowed allowed to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | link OFFLINE        refused     allowed     allowed | Statement / continuation | Contributes link OFFLINE refused allowed allowed to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | link ERROR          refused     allowed     allowed | Statement / continuation | Contributes link ERROR refused allowed allowed to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | ==================  ==========  ==========  ========== | Statement / continuation | Contributes ================== ========== ========== ========== to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | The link is the worst state of the hops on the command path | Statement / continuation | Contributes The link is the worst state of the hops on the command path to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | (``ConnectionHop.command_path``): *a degraded hop off the command path does | Statement / continuation | Contributes (``ConnectionHop.command_path``): *a degraded hop off the command path does to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | not refuse movement. STOP keeps the Stage 10 rule: it passes every link state | Statement / continuation | Contributes not refuse movement. STOP keeps the Stage 10 rule: it passes every link state to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | while the runtime runs (it only restricts motion; the robot's path reports | Statement / continuation | Contributes while the runtime runs (it only restricts motion; the robot's path reports to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | a publish failure itself). Software modes need neither the runtime nor the | Statement / continuation | Contributes a publish failure itself). Software modes need neither the runtime nor the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | link, only the target and no switch. | Statement / continuation | Contributes link, only the target and no switch. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | from dataclasses import dataclass, field | Python import | from dataclasses import dataclass, field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 45 | from enum import Enum | Python import | from enum import Enum | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 46 | from typing import Any, Iterable, Optional | Python import | from typing import Any, Iterable, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | from app.models.runtime import ConnectionHop, ConnectionState, RuntimeState, worst_connection | Python import | from app.models.runtime import ConnectionHop, ConnectionState, RuntimeState, worst_connection | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | class CommandKind(str, Enum): | Class definition | Binds CommandKind with bases str, Enum. | Class body is evaluated when the definition is reached. | CommandKind |
| 52 | MOVEMENT = "movement" | Assignment / annotation | Updates MOVEMENT from 'movement'. | Evaluated in CommandKind; state changes may affect later calls. | MOVEMENT |
| 53 | STOP = "stop" | Assignment / annotation | Updates STOP from 'stop'. | Evaluated in CommandKind; state changes may affect later calls. | STOP |
| 54 | SOFTWARE = "software" | Assignment / annotation | Updates SOFTWARE from 'software'. | Evaluated in CommandKind; state changes may affect later calls. | SOFTWARE |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | class CommandReason(str, Enum): | Class definition | Binds CommandReason with bases str, Enum. | Class body is evaluated when the definition is reached. | CommandReason |
| 58 | """Structured refusal reasons (``details.reason`` of the common error).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | SWITCHING = "switching" | Assignment / annotation | Updates SWITCHING from 'switching'. | Evaluated in CommandReason; state changes may affect later calls. | SWITCHING |
| 61 | RUNTIME_FAILED = "runtime_failed" | Assignment / annotation | Updates RUNTIME_FAILED from 'runtime_failed'. | Evaluated in CommandReason; state changes may affect later calls. | RUNTIME_FAILED |
| 62 | RUNTIME_UNAVAILABLE = "runtime_unavailable" | Assignment / annotation | Updates RUNTIME_UNAVAILABLE from 'runtime_unavailable'. | Evaluated in CommandReason; state changes may affect later calls. | RUNTIME_UNAVAILABLE |
| 63 | CONNECTING = "connecting" | Assignment / annotation | Updates CONNECTING from 'connecting'. | Evaluated in CommandReason; state changes may affect later calls. | CONNECTING |
| 64 | RECONNECTING = "reconnecting" | Assignment / annotation | Updates RECONNECTING from 'reconnecting'. | Evaluated in CommandReason; state changes may affect later calls. | RECONNECTING |
| 65 | TELEMETRY_STALE = "telemetry_stale" | Assignment / annotation | Updates TELEMETRY_STALE from 'telemetry_stale'. | Evaluated in CommandReason; state changes may affect later calls. | TELEMETRY_STALE |
| 66 | ROBOT_OFFLINE = "robot_offline" | Assignment / annotation | Updates ROBOT_OFFLINE from 'robot_offline'. | Evaluated in CommandReason; state changes may affect later calls. | ROBOT_OFFLINE |
| 67 | CONNECTION_ERROR = "connection_error" | Assignment / annotation | Updates CONNECTION_ERROR from 'connection_error'. | Evaluated in CommandReason; state changes may affect later calls. | CONNECTION_ERROR |
| 68 | COMMAND_PATH_DEGRADED = "command_path_degraded" | Assignment / annotation | Updates COMMAND_PATH_DEGRADED from 'command_path_degraded'. | Evaluated in CommandReason; state changes may affect later calls. | COMMAND_PATH_DEGRADED |
| 69 | # Raised by the paths and policies around this one (same vocabulary). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 70 | COMMANDS_DISABLED = "commands_disabled" | Assignment / annotation | Updates COMMANDS_DISABLED from 'commands_disabled'. | Evaluated in CommandReason; state changes may affect later calls. | COMMANDS_DISABLED |
| 71 | CAPABILITY_UNAVAILABLE = "capability_unavailable" | Assignment / annotation | Updates CAPABILITY_UNAVAILABLE from 'capability_unavailable'. | Evaluated in CommandReason; state changes may affect later calls. | CAPABILITY_UNAVAILABLE |
| 72 | PHYSICAL_EXECUTION_DISABLED = "physical_execution_disabled" | Assignment / annotation | Updates PHYSICAL_EXECUTION_DISABLED from 'physical_execution_disabled'. | Evaluated in CommandReason; state changes may affect later calls. | PHYSICAL_EXECUTION_DISABLED |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | CONNECTION_REASONS: dict[ConnectionState, CommandReason] = { | Assignment / annotation | Updates CONNECTION_REASONS from {ConnectionState.DEGRADED: CommandReason.COMMAND_PATH_DEGRADED, ConnectionState.CONNECTING: CommandReason.CONNECTING, ConnectionState.RECONNECTING: CommandReas…. | Evaluated in module / file scope; state changes may affect later calls. | CONNECTION_REASONS |
| 76 | ConnectionState.DEGRADED: CommandReason.COMMAND_PATH_DEGRADED, | Statement / continuation | Contributes ConnectionState.DEGRADED: CommandReason.COMMAND_PATH_DEGRADED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | ConnectionState.CONNECTING: CommandReason.CONNECTING, | Statement / continuation | Contributes ConnectionState.CONNECTING: CommandReason.CONNECTING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | ConnectionState.RECONNECTING: CommandReason.RECONNECTING, | Statement / continuation | Contributes ConnectionState.RECONNECTING: CommandReason.RECONNECTING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | ConnectionState.STALE: CommandReason.TELEMETRY_STALE, | Statement / continuation | Contributes ConnectionState.STALE: CommandReason.TELEMETRY_STALE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | ConnectionState.OFFLINE: CommandReason.ROBOT_OFFLINE, | Statement / continuation | Contributes ConnectionState.OFFLINE: CommandReason.ROBOT_OFFLINE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | ConnectionState.ERROR: CommandReason.CONNECTION_ERROR, | Statement / continuation | Contributes ConnectionState.ERROR: CommandReason.CONNECTION_ERROR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | def command_kind(mode: Any) -&gt; CommandKind: | Function definition | Binds command_kind with arguments mode: Any . | Defines the callable during module or class initialization; body runs on invocation. | command_kind |
| 86 | """The policy row of a motion request mode: dry runs and simulations are software-only.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 87 | value = getattr(mode, "value", mode) | Assignment / annotation | Updates value from getattr(mode, 'value', mode). | Evaluated in command_kind; state changes may affect later calls. | value |
| 88 | return CommandKind.SOFTWARE if value in ("dry_run", "simulate") else CommandKind.MOVEMENT | Return | Exits with CommandKind.SOFTWARE if value in ('dry_run', 'simulate') else CommandKind.MOVEMENT. | Control and any result return to the caller. | Caller |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | def command_path_connection(hops: Iterable[ConnectionHop], fallback: ConnectionState) -&gt; ConnectionState: | Function definition | Binds command_path_connection with arguments hops: Iterable[ConnectionHop], fallback: ConnectionState . | Defines the callable during module or class initialization; body runs on invocation. | command_path_connection |
| 92 | """Worst state of the hops a command travels; ``fallback`` when no hop is reported.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 93 | states = [h.state for h in hops if h.command_path] | Assignment / annotation | Updates states from [h.state for h in hops if h.command_path]. | Evaluated in command_path_connection; state changes may affect later calls. | states |
| 94 | return worst_connection(states) if states else fallback | Return | Exits with worst_connection(states) if states else fallback. | Control and any result return to the caller. | Caller |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 98 | class CommandConditions: | Class definition | Binds CommandConditions with bases object. | Class body is evaluated when the definition is reached. | CommandConditions |
| 99 | """One robot's state as the policy sees it (never another robot's).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | runtime_state: RuntimeState | Assignment / annotation | Updates runtime_state from (annotation only). | Evaluated in CommandConditions; state changes may affect later calls. | runtime_state |
| 102 | command_connection: ConnectionState | Assignment / annotation | Updates command_connection from (annotation only). | Evaluated in CommandConditions; state changes may affect later calls. | command_connection |
| 103 | switching: Optional[tuple[str, str]] = None | Assignment / annotation | Updates switching from None. | Evaluated in CommandConditions; state changes may affect later calls. | switching |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 107 | class Refusal: | Class definition | Binds Refusal with bases object. | Class body is evaluated when the definition is reached. | Refusal |
| 108 | reason: CommandReason | Assignment / annotation | Updates reason from (annotation only). | Evaluated in Refusal; state changes may affect later calls. | reason |
| 109 | message: str | Assignment / annotation | Updates message from (annotation only). | Evaluated in Refusal; state changes may affect later calls. | message |
| 110 | details: dict[str, Any] = field(default_factory=dict) | Assignment / annotation | Updates details from field(default_factory=dict). | Evaluated in Refusal; state changes may affect later calls. | details |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | def command_refusal(robot_id: str, command: str, kind: CommandKind, conditions: CommandConditions) -&gt; Optional[Refusal]: | Function definition | Binds command_refusal with arguments robot_id: str, command: str, kind: CommandKind, conditions: CommandConditions . | Defines the callable during module or class initialization; body runs on invocation. | command_refusal |
| 114 | """Why ``command`` (of ``kind``) for ``robot_id`` must be refused now, or None.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 115 | if conditions.switching is not None: | Conditional | Checks conditions.switching is not None. | Only the matching branch executes in command_refusal. | Branch body |
| 116 | a, b = conditions.switching | Assignment / annotation | Updates (a, b) from conditions.switching. | Evaluated in command_refusal; state changes may affect later calls. | (a, b) |
| 117 | return Refusal(CommandReason.SWITCHING, f"{command} refused: the active robot is switching ({a} -&gt; {b})", | Return | Exits with Refusal(CommandReason.SWITCHING, f'{command} refused: the active robot is switching ({a} -&gt; {b})', {'from_robot_id': a, 'to_robot_id': b}). | Control and any result return to the caller. | Caller |
| 118 | {"from_robot_id": a, "to_robot_id": b}) | Statement / continuation | Contributes {"from_robot_id": a, "to_robot_id": b}) to the surrounding expression, declaration or configuration. | Interpreted in command_refusal; effects depend on adjacent lines. | Enclosing construct |
| 119 | if kind == CommandKind.SOFTWARE: | Conditional | Checks kind == CommandKind.SOFTWARE. | Only the matching branch executes in command_refusal. | Branch body |
| 120 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 121 | state = conditions.runtime_state | Assignment / annotation | Updates state from conditions.runtime_state. | Evaluated in command_refusal; state changes may affect later calls. | state |
| 122 | if state != RuntimeState.RUNNING: | Conditional | Checks state != RuntimeState.RUNNING. | Only the matching branch executes in command_refusal. | Branch body |
| 123 | reason = CommandReason.RUNTIME_FAILED if state == RuntimeState.FAILED else CommandReason.RUNTIME_UNAVAILABLE | Assignment / annotation | Updates reason from CommandReason.RUNTIME_FAILED if state == RuntimeState.FAILED else CommandReason.RUNTIME_UNAVAILABLE. | Evaluated in command_refusal; state changes may affect later calls. | reason |
| 124 | return Refusal(reason, f"{command} refused: the {robot_id} runtime is {state.value}", {"runtime_state": state.value}) | Return | Exits with Refusal(reason, f'{command} refused: the {robot_id} runtime is {state.value}', {'runtime_state': state.value}). | Control and any result return to the caller. | Caller |
| 125 | if kind == CommandKind.STOP: | Conditional | Checks kind == CommandKind.STOP. | Only the matching branch executes in command_refusal. | Branch body |
| 126 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 127 | link = conditions.command_connection | Assignment / annotation | Updates link from conditions.command_connection. | Evaluated in command_refusal; state changes may affect later calls. | link |
| 128 | if link != ConnectionState.CONNECTED: | Conditional | Checks link != ConnectionState.CONNECTED. | Only the matching branch executes in command_refusal. | Branch body |
| 129 | only_stop = "; only STOP is accepted" | Assignment / annotation | Updates only_stop from '; only STOP is accepted'. | Evaluated in command_refusal; state changes may affect later calls. | only_stop |
| 130 | return Refusal(CONNECTION_REASONS[link], f"{command} refused: {robot_id} is {link.value}{only_stop}", | Return | Exits with Refusal(CONNECTION_REASONS[link], f'{command} refused: {robot_id} is {link.value}{only_stop}', {'connection_state': link.value}). | Control and any result return to the caller. | Caller |
| 131 | {"connection_state": link.value}) | Statement / continuation | Contributes {"connection_state": link.value}) to the surrounding expression, declaration or configuration. | Interpreted in command_refusal; effects depend on adjacent lines. | Enclosing construct |
| 132 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |

<a id="f-21f8990901bad7"></a>

#### 10.343 Booster_T2/dashboard/backend/app/services/config_service.py

- Package and format — · python · dashboard Python service. 417 lines.
- Role Robot-neutral configuration (Stages 31-32): schema, effective values, validated changes, persistence..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/config.py](part_035.md#f-a7c0d68f6a4d1c), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/persistence.py](part_035.md#f-64e6a33bdae023), [Booster_T2/dashboard/backend/app/config/schema.py](part_035.md#f-c19f91981537a1), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/config.py](part_036.md#f-6c99e62fb7c914), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/config.py](part_038.md#f-84ec4e0967b45c), [Booster_T2/dashboard/backend/app/robots/unitree_r1/config.py](part_040.md#f-981096676fe3e9), [Booster_T2/dashboard/backend/app/services/errors.py](#f-55742bf496bd1c), [Booster_T2/dashboard/backend/app/services/redaction.py](part_042.md#f-a1968bc3de98d2).
- Referenced by [Booster_T2/dashboard/backend/app/services/container.py](#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/tests/test_config.py](part_046.md#f-30e2ceb74c04ad).
- Definitions ConfigStore L55, MemoryConfigStore L68, collect_specs L97, persistable L108, check_values L113, _replace_path L137, apply_startup L144, load_persisted L157, ConfigService L179, revision L59, values L61, save L63, info L65, __init__ L71, revision L76, values L79, save L82, info L90, __init__ L180, on_change L213, specs L220, _env_set L225, _resolve L228, effective L241, _field L246, view L263, _protected L279, check L310, _require_revision L313, patch L318, _commit L327, export L358, _parse_import L365, import_preview L374, import_apply L389, rollback L399, fact L280.

**Original source with line numbers**

```python
    1  """Robot-neutral configuration (Stages 31-32): schema, effective values, validated changes, persistence.
    2  
    3  Fields come from the common specs (dashboard / common policy) and from each
    4  robot adapter's own ``config_fields()``; protected runtime and safety facts
    5  are read from the runtime manager, health and the physical execution policy
    6  and can never be changed, persisted, imported or exported.
    7  
    8  A change names the revision it was made from (stale writer → 409), is
    9  validated as a whole (any refusal → nothing is applied), is persisted
   10  atomically (Stage 32, ``app.config.persistence``), applies live fields through
   11  their hook and keeps restart-required values pending. Sensitive values are
   12  never returned, logged, written to disk or exported: they live in this session
   13  only.
   14  
   15  Precedence of an effective value (Stage 32):
   16  runtime fact > environment variable (set when the backend started) >
   17  persisted / configured value > code default. A restart-required value takes
   18  effect at the next start (``apply_startup``); until then it is shown pending.
   19  """
   20  
   21  from __future__ import annotations
   22  
   23  import dataclasses
   24  import threading
   25  from typing import Any, Callable, Mapping, Optional, Protocol
   26  
   27  from app.config.persistence import ConfigDocumentError, document, parse_document
   28  from app.config.schema import FieldSpec, dashboard_specs, validate
   29  from app.config.settings import Settings
   30  from app.models.common import ErrorCode
   31  from app.models.config import (
   32      MAX_IMPORT_BYTES,
   33      ConfigChangeResult,
   34      ConfigExport,
   35      ConfigField,
   36      ConfigImportApply,
   37      ConfigImportPreview,
   38      ConfigImportRequest,
   39      ConfigIssue,
   40      ConfigPatch,
   41      ConfigRollback,
   42      ConfigSection,
   43      ConfigView,
   44      ImportChange,
   45      PersistenceInfo,
   46      RejectedValue,
   47  )
   48  from app.models.status import Severity
   49  from app.services.errors import ApiProblem
   50  from app.services.redaction import REDACTED
   51  
   52  DOMAIN_LABELS = {"dashboard": "Dashboard", "common": "Common policy", "protected": "Protected runtime status"}
   53  
   54  
   55  class ConfigStore(Protocol):
   56      """Where configured values are kept: memory (no data directory) or the versioned file (Stage 32)."""
   57  
   58      @property
   59      def revision(self) -> int: ...
   60  
   61      def values(self) -> dict[str, Any]: ...
   62  
   63      def save(self, values: dict[str, Any], expected_revision: int) -> int: ...
   64  
   65      def info(self) -> PersistenceInfo: ...
   66  
   67  
   68  class MemoryConfigStore:
   69      """No data directory: configured values last for this process only."""
   70  
   71      def __init__(self) -> None:
   72          self._revision = 0
   73          self._values: dict[str, Any] = {}
   74  
   75      @property
   76      def revision(self) -> int:
   77          return self._revision
   78  
   79      def values(self) -> dict[str, Any]:
   80          return dict(self._values)
   81  
   82      def save(self, values: dict[str, Any], expected_revision: int) -> int:
   83          if expected_revision != self._revision:
   84              raise ApiProblem(ErrorCode.REVISION_CONFLICT, f"Configuration changed meanwhile (revision {self._revision})",
   85                               details={"expected": expected_revision, "current": self._revision})
   86          self._values = dict(values)
   87          self._revision += 1
   88          return self._revision
   89  
   90      def info(self) -> PersistenceInfo:
   91          return PersistenceInfo(enabled=False, detail="No data directory: configured values are kept in memory only (lost on restart)")
   92  
   93  
   94  # ---- startup (before any service reads the settings) -------------------------------------------------
   95  
   96  
   97  def collect_specs(registry: Any, extra: Optional[list[FieldSpec]] = None) -> dict[str, FieldSpec]:
   98      specs: dict[str, FieldSpec] = {}
   99      for spec in dashboard_specs() + [s for a in registry.adapters() for s in a.config_fields()] + list(extra or []):
  100          if spec.key in specs:
  101              raise ValueError(f"duplicate configuration key {spec.key}")
  102          if spec.domain in ("booster_t2", "unitree_r1") and spec.robot_id != spec.domain:
  103              raise ValueError(f"{spec.key}: a robot field belongs to its own robot")
  104          specs[spec.key] = spec
  105      return specs
  106  
  107  
  108  def persistable(spec: FieldSpec) -> bool:
  109      """Stored on disk / exported: editable, not sensitive (secrets stay in the session or the environment)."""
  110      return spec.editable and not spec.sensitive
  111  
  112  
  113  def check_values(specs: dict[str, FieldSpec], values: dict[str, Any], effective: Callable[[str], Any],
  114                   *, for_storage: bool = False) -> tuple[dict[str, Any], list[RejectedValue]]:
  115      """Valid values and refusals (nothing applied). Protected / unknown / read-only keys are refused."""
  116      ok: dict[str, Any] = {}
  117      rejected: list[RejectedValue] = []
  118      for key, value in values.items():
  119          spec = specs.get(key)
  120          if key.startswith("protected.") or (spec is not None and spec.domain == "protected"):
  121              rejected.append(RejectedValue(key=key[:96], reason="protected", detail="Runtime and safety facts cannot be configured"))
  122          elif spec is None:
  123              rejected.append(RejectedValue(key=key[:96], reason="unknown", detail="No such configuration field"))
  124          elif not spec.editable or (for_storage and not persistable(spec)):
  125              rejected.append(RejectedValue(key=key, reason="read_only", detail=spec.read_only_reason or "Not editable"))
  126          else:
  127              clean, error = validate(spec, value)
  128              if error is None and spec.check is not None:
  129                  error = spec.check(clean, lambda k: ok.get(k, effective(k)))
  130              if error is not None:
  131                  rejected.append(RejectedValue(key=key, reason="invalid", detail=error))
  132              else:
  133                  ok[key] = clean
  134      return ok, rejected
  135  
  136  
  137  def _replace_path(obj: Any, path: str, value: Any) -> Any:
  138      head, _, rest = path.partition(".")
  139      if not rest:
  140          return dataclasses.replace(obj, **{head: value})
  141      return dataclasses.replace(obj, **{head: _replace_path(getattr(obj, head), rest, value)})
  142  
  143  
  144  def apply_startup(settings: Settings, specs: dict[str, FieldSpec], values: dict[str, Any],
  145                    environ: Mapping[str, str]) -> tuple[Settings, set[str]]:
  146      """Settings with the persisted values applied, except where an environment variable is set."""
  147      applied: set[str] = set()
  148      for key, value in values.items():
  149          spec = specs.get(key)
  150          if spec is None or spec.settings_path is None or (spec.env is not None and spec.env in environ):
  151              continue
  152          settings = _replace_path(settings, spec.settings_path, value)
  153          applied.add(key)
  154      return settings, applied
  155  
  156  
  157  def load_persisted(store: Any, specs: dict[str, FieldSpec], settings: Settings) -> tuple[dict[str, Any], list[ConfigIssue]]:
  158      """The persisted values when every one of them is valid; otherwise none (never partly applied)."""
  159      load = getattr(store, "load", None)
  160      if load is None:
  161          return {}, []
  162      result = load()
  163      issues = list(result.issues)
  164      if not result.loaded:
  165          return {}, issues
  166      defaults = {k: s.read(settings) for k, s in specs.items()}
  167      ok, rejected = check_values(specs, result.values, lambda k: result.values.get(k, defaults.get(k)), for_storage=True)
  168      rejected += [RejectedValue(key=k, reason=r, detail=d) for k, r, d in result.rejected]  # type: ignore[arg-type]
  169      if rejected:
  170          detail = "; ".join(f"{r.key}: {r.reason}" for r in rejected[:5])
  171          issues.append(ConfigIssue(severity="error", code="persisted_config_invalid",
  172                                    message=f"The persisted configuration was not applied ({detail}); defaults and environment apply"))
  173          store.accept({}, False, f"Persisted configuration not applied: {detail}")
  174          return {}, issues
  175      store.accept(ok, True)
  176      return ok, issues
  177  
  178  
  179  class ConfigService:
  180      def __init__(
  181          self,
  182          settings: Settings,
  183          registry: Any,
  184          health: Any,
  185          motions: Any,
  186          store: ConfigStore,
  187          environ: Mapping[str, str],
  188          logs: Any = None,
  189          extra_specs: Optional[list[FieldSpec]] = None,
  190          startup_persisted: Optional[set[str]] = None,
  191          issues: Optional[list[ConfigIssue]] = None,
  192          initial_values: Optional[dict[str, Any]] = None,
  193          specs: Optional[dict[str, FieldSpec]] = None,
  194      ) -> None:
  195          self._settings = settings
  196          self._registry = registry
  197          self._health = health
  198          self._motions = motions
  199          self._store = store
  200          self._environ = dict(environ)
  201          self._logs = logs
  202          self._lock = threading.RLock()
  203          self._specs = specs if specs is not None else collect_specs(registry, extra_specs)
  204          # Keys whose effective value at startup came from the persisted configuration.
  205          self._startup_persisted = set(startup_persisted or ())
  206          self._issues = list(issues or [])
  207          self._hooks: dict[str, Callable[[Any], None]] = {}
  208          # Configured values: persisted (valid) values, plus session-only sensitive ones.
  209          self._configured: dict[str, Any] = dict(initial_values if initial_values is not None else store.values())
  210  
  211      # ---- wiring ---------------------------------------------------------------------------------
  212  
  213      def on_change(self, key: str, hook: Callable[[Any], None]) -> None:
  214          """Apply a live field (``restart_required`` False) in the running process."""
  215          spec = self._specs[key]
  216          if spec.restart_required or not spec.editable:
  217              raise ValueError(f"{key} is not a live field")
  218          self._hooks[key] = hook
  219  
  220      def specs(self) -> dict[str, FieldSpec]:
  221          return dict(self._specs)
  222  
  223      # ---- values ---------------------------------------------------------------------------------
  224  
  225      def _env_set(self, spec: FieldSpec) -> bool:
  226          return spec.env is not None and spec.env in self._environ
  227  
  228      def _resolve(self, spec: FieldSpec, configured: dict[str, Any]) -> tuple[Any, Any, str, bool]:
  229          """(effective, configured shown, source, pending_restart)."""
  230          started = spec.read(self._settings)
  231          has = spec.key in configured
  232          if self._env_set(spec):
  233              return started, configured.get(spec.key) if has and configured[spec.key] != started else None, "environment", False
  234          if has and not spec.restart_required:
  235              return configured[spec.key], None, "persisted", False
  236          source = "persisted" if spec.key in self._startup_persisted else ("default" if spec.editable or spec.env else "code")
  237          if has and configured[spec.key] != started:
  238              return started, configured[spec.key], source, True
  239          return started, None, source, False
  240  
  241      def effective(self, key: str) -> Any:
  242          spec = self._specs[key]
  243          with self._lock:
  244              return self._resolve(spec, self._configured)[0]
  245  
  246      def _field(self, spec: FieldSpec, configured: dict[str, Any]) -> ConfigField:
  247          effective, shown, source, pending = self._resolve(spec, configured)
  248          hide = (lambda v: REDACTED if v not in (None, "") else v) if spec.sensitive else (lambda v: v)
  249          reason = spec.read_only_reason
  250          if spec.editable and self._env_set(spec):
  251              reason = f"Overridden by {spec.env} (environment); a configured value takes effect only without it"
  252          elif spec.editable and spec.sensitive:
  253              reason = "Sensitive: kept for this session only (never written to disk or exported)"
  254          return ConfigField(
  255              key=spec.key, domain=spec.domain, robot_id=spec.robot_id, label=spec.label, description=spec.description, type=spec.type,
  256              effective_value=hide(effective), configured_value=hide(shown), default_value=hide(spec.default), source=source,
  257              units=spec.units, editable=spec.editable, restart_required=spec.restart_required and spec.editable, pending_restart=pending,
  258              persistable=persistable(spec), sensitive=spec.sensitive, env=spec.env, enum_values=list(spec.enum_values) or None,
  259              minimum=spec.minimum, maximum=spec.maximum, pattern=spec.pattern,
  260              read_only_reason=reason if (not spec.editable or self._env_set(spec) or spec.sensitive) else "",
  261          )
  262  
  263      def view(self) -> ConfigView:
  264          with self._lock:
  265              configured = dict(self._configured)
  266              revision = self._store.revision
  267          sections: list[ConfigSection] = []
  268          for domain in ("dashboard", "common", "booster_t2", "unitree_r1"):
  269              fields = [self._field(s, configured) for s in self._specs.values() if s.domain == domain]
  270              if fields:
  271                  robot = self._registry.get(domain) if domain in ("booster_t2", "unitree_r1") else None
  272                  sections.append(ConfigSection(domain=domain, robot_id=robot.id if robot else None,
  273                                                label=robot.name if robot else DOMAIN_LABELS[domain], fields=fields))
  274          sections.append(self._protected())
  275          return ConfigView(revision=revision, sections=sections, issues=list(self._issues), persistence=self._store.info())
  276  
  277      # ---- protected runtime / safety facts (read-only, never persisted) -----------------------------
  278  
  279      def _protected(self) -> ConfigSection:
  280          def fact(key: str, label: str, value: Any, type_: str = "str", robot_id: Optional[str] = None, detail: str = "") -> ConfigField:
  281              return ConfigField(key=f"protected.{key}", domain="protected", robot_id=robot_id, label=label, description=detail,
  282                                 type=type_, effective_value=value, source="runtime", read_only_reason="A runtime / safety fact, never a setting")
  283  
  284          active = self._registry.active()
  285          fields = [fact("active_robot", "Active robot", active.id, detail="Operator selection (Robot selector), not a setting"),
  286                    fact("physical_execution_policy", "Physical execution policy", "denied (production policy until Stage 43)")]
  287          for descriptor in self._registry.list():
  288              rid = descriptor.id
  289              health = self._health.robot(rid)
  290              fields += [
  291                  fact(f"{rid}.runtime_owner", f"{descriptor.name}: runtime owned here", health.runtime.runtime_owner, "bool", rid),
  292                  fact(f"{rid}.runtime_state", f"{descriptor.name}: runtime state", health.runtime.runtime_state.value, robot_id=rid),
  293                  fact(f"{rid}.connection_state", f"{descriptor.name}: connection", health.runtime.connection_state.value, robot_id=rid),
  294              ]
  295              try:
  296                  physical = self._motions.status(rid).physical
  297              except ApiProblem:
  298                  physical = None
  299              if physical is not None:
  300                  fields += [
  301                      fact(f"{rid}.physical_execution_allowed", f"{descriptor.name}: physical execution allowed",
  302                           physical.physical_execution_allowed, "bool", rid),
  303                      fact(f"{rid}.hardware_acceptance", f"{descriptor.name}: hardware acceptance", physical.hardware_acceptance, robot_id=rid),
  304                  ] + [fact(f"{rid}.prerequisite.{p.key}", f"{descriptor.name}: {p.name}", p.ok, "bool", rid, p.detail)
  305                       for p in physical.prerequisites]
  306          return ConfigSection(domain="protected", label=DOMAIN_LABELS["protected"], fields=fields)
  307  
  308      # ---- changes ------------------------------------------------------------------------------------
  309  
  310      def check(self, values: dict[str, Any], configured: dict[str, Any], *, for_storage: bool = False) -> tuple[dict[str, Any], list[RejectedValue]]:
  311          return check_values(self._specs, values, lambda k: self._resolve(self._specs[k], configured)[0], for_storage=for_storage)
  312  
  313      def _require_revision(self, expected: int) -> None:
  314          if expected != self._store.revision:
  315              raise ApiProblem(ErrorCode.REVISION_CONFLICT, f"Configuration is at revision {self._store.revision}, not {expected}: "
  316                               "reload and apply again", details={"current": self._store.revision, "expected": expected})
  317  
  318      def patch(self, body: ConfigPatch) -> ConfigChangeResult:
  319          with self._lock:
  320              self._require_revision(body.expected_revision)
  321              ok, rejected = self.check(body.values, self._configured)
  322              if rejected:
  323                  raise ApiProblem(ErrorCode.INVALID_REQUEST, "Configuration change refused: nothing was applied",
  324                                   details={"rejected": [r.model_dump() for r in rejected]})
  325              return self._commit({**self._configured, **ok}, ok, body.expected_revision, "configuration changed")
  326  
  327      def _commit(self, merged: dict[str, Any], changed: dict[str, Any], expected: int, what: str) -> ConfigChangeResult:
  328          """Persist (only storable values), then apply. A failed write changes nothing."""
  329          stored = {k: v for k, v in merged.items() if persistable(self._specs[k])}
  330          try:
  331              revision = self._store.save(stored, expected)
  332          except OSError as exc:  # the write failed: the previous file is intact and nothing is applied
  333              raise ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, f"Configuration could not be saved ({type(exc).__name__}); nothing changed",
  334                               details={"capability": "config_persistence"}) from exc
  335          self._configured = dict(merged)
  336          applied, pending, overridden = [], [], []
  337          for key, value in changed.items():
  338              spec = self._specs[key]
  339              if self._env_set(spec):
  340                  overridden.append(key)
  341              elif spec.restart_required:
  342                  (pending if value != spec.read(self._settings) else applied).append(key)
  343              else:
  344                  hook = self._hooks.get(key)
  345                  if hook is not None:
  346                      hook(value)
  347                  applied.append(key)
  348          if self._logs is not None:
  349              shown = {k: (REDACTED if self._specs[k].sensitive else v) for k, v in changed.items()}
  350              self._logs.add(Severity.INFO, "configuration", f"{what} (revision {revision}): {', '.join(sorted(changed)) or 'no values'}",
  351                             category="configuration", code="config_changed",
  352                             details={"values": shown, "pending_restart": pending, "environment_overridden": overridden})
  353          return ConfigChangeResult(revision=revision, applied=applied, pending_restart=pending, environment_overridden=overridden,
  354                                    view=self.view())
  355  
  356      # ---- export / import / rollback (Stage 32) ------------------------------------------------------
  357  
  358      def export(self) -> ConfigExport:
  359          """The persisted (configured) values that are safe to move: never secrets, runtime facts or safety state."""
  360          with self._lock:
  361              values = {k: v for k, v in self._configured.items() if persistable(self._specs[k])}
  362              doc = document(values, self._store.revision, stamp="exported_at")
  363          return ConfigExport(**doc)
  364  
  365      def _parse_import(self, content: str) -> tuple[Any, dict[str, Any], list[RejectedValue]]:
  366          try:
  367              parsed = parse_document(content, max_bytes=MAX_IMPORT_BYTES)
  368          except ConfigDocumentError as exc:
  369              raise ApiProblem(ErrorCode.INVALID_REQUEST, f"Not a configuration export: {exc}") from exc
  370          ok, rejected = self.check(parsed.values, self._configured, for_storage=True)
  371          rejected = [RejectedValue(key=k, reason=r, detail=d) for k, r, d in parsed.rejected] + rejected  # type: ignore[arg-type]
  372          return parsed, ok, rejected
  373  
  374      def import_preview(self, body: ConfigImportRequest) -> ConfigImportPreview:
  375          with self._lock:
  376              parsed, ok, rejected = self._parse_import(body.content)
  377              changes, unchanged = [], []
  378              for key, value in ok.items():
  379                  spec = self._specs[key]
  380                  current = self._configured.get(key, self._resolve(spec, self._configured)[0])
  381                  if current == value:
  382                      unchanged.append(key)
  383                  else:
  384                      changes.append(ImportChange(key=key, current=current, new=value, restart_required=spec.restart_required,
  385                                                  environment_overridden=self._env_set(spec)))
  386          return ConfigImportPreview(schema_version=parsed.schema_version, migrated_from=parsed.migrated_from, changes=changes,
  387                                     unchanged=unchanged, rejected=rejected, can_apply=not rejected)
  388  
  389      def import_apply(self, body: ConfigImportApply) -> ConfigChangeResult:
  390          with self._lock:
  391              self._require_revision(body.expected_revision)
  392              _, ok, rejected = self._parse_import(body.content)
  393              if rejected:
  394                  raise ApiProblem(ErrorCode.INVALID_REQUEST, "Import refused: it contains values that cannot be imported; nothing was applied",
  395                                   details={"rejected": [r.model_dump() for r in rejected]})
  396              changed = {k: v for k, v in ok.items() if self._configured.get(k) != v}
  397              return self._commit({**self._configured, **ok}, changed, body.expected_revision, "configuration imported")
  398  
  399      def rollback(self, body: ConfigRollback) -> ConfigChangeResult:
  400          """Restore the previous persisted file's values (validated like an import)."""
  401          backup = getattr(self._store, "backup", None)
  402          with self._lock:
  403              self._require_revision(body.expected_revision)
  404              try:
  405                  previous = backup() if backup is not None else None
  406              except ConfigDocumentError as exc:
  407                  raise ApiProblem(ErrorCode.INVALID_REQUEST, f"The previous configuration is not readable: {exc}") from exc
  408              if previous is None:
  409                  raise ApiProblem(ErrorCode.NOT_FOUND, "There is no previous configuration to roll back to")
  410              ok, rejected = self.check(previous.values, {}, for_storage=True)
  411              if rejected or previous.rejected:
  412                  raise ApiProblem(ErrorCode.INVALID_REQUEST, "The previous configuration is not valid; nothing was applied",
  413                                   details={"rejected": [r.model_dump() for r in rejected]})
  414              session = {k: v for k, v in self._configured.items() if not persistable(self._specs[k])}
  415              changed = {k: v for k, v in ok.items() if self._configured.get(k) != v}
  416              changed.update({k: self._resolve(self._specs[k], {})[0] for k in self._configured if k not in ok and persistable(self._specs[k])})
  417              return self._commit({**session, **ok}, changed, body.expected_revision, f"configuration rolled back to revision {previous.revision}")
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot-neutral configuration (Stages 31-32): schema, effective values, validated changes, persistence. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Fields come from the common specs (dashboard / common policy) and from each | Statement / continuation | Contributes Fields come from the common specs (dashboard / common policy) and from each to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | robot adapter's own ``config_fields()``; protected runtime and safety facts | Statement / continuation | Contributes robot adapter's own ``config_fields()``; protected runtime and safety facts to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | are read from the runtime manager, health and the physical execution policy | Statement / continuation | Contributes are read from the runtime manager, health and the physical execution policy to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | and can never be changed, persisted, imported or exported. | Statement / continuation | Contributes and can never be changed, persisted, imported or exported. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | A change names the revision it was made from (stale writer → 409), is | Statement / continuation | Contributes A change names the revision it was made from (stale writer → 409), is to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | validated as a whole (any refusal → nothing is applied), is persisted | Statement / continuation | Contributes validated as a whole (any refusal → nothing is applied), is persisted to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | atomically (Stage 32, ``app.config.persistence``), applies live fields through | Statement / continuation | Contributes atomically (Stage 32, ``app.config.persistence``), applies live fields through to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | their hook and keeps restart-required values pending. Sensitive values are | Statement / continuation | Contributes their hook and keeps restart-required values pending. Sensitive values are to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | never returned, logged, written to disk or exported: they live in this session | Statement / continuation | Contributes never returned, logged, written to disk or exported: they live in this session to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | only. | Statement / continuation | Contributes only. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | Precedence of an effective value (Stage 32): | Statement / continuation | Contributes Precedence of an effective value (Stage 32): to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | runtime fact &gt; environment variable (set when the backend started) &gt; | Statement / continuation | Contributes runtime fact &gt; environment variable (set when the backend started) &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | persisted / configured value &gt; code default. A restart-required value takes | Statement / continuation | Contributes persisted / configured value &gt; code default. A restart-required value takes to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | effect at the next start (``apply_startup``); until then it is shown pending. | Statement / continuation | Contributes effect at the next start (``apply_startup``); until then it is shown pending. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | import dataclasses | Python import | import dataclasses | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from typing import Any, Callable, Mapping, Optional, Protocol | Python import | from typing import Any, Callable, Mapping, Optional, Protocol | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | from app.config.persistence import ConfigDocumentError, document, parse_document | Python import | from app.config.persistence import ConfigDocumentError, document, parse_document | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.config.schema import FieldSpec, dashboard_specs, validate | Python import | from app.config.schema import FieldSpec, dashboard_specs, validate | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from app.models.common import ErrorCode | Python import | from app.models.common import ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from app.models.config import ( | Python import | from app.models.config import MAX_IMPORT_BYTES, ConfigChangeResult, ConfigExport, ConfigField, ConfigImportApply, ConfigImportPreview, ConfigImportRequest, ConfigIssue, Confi… | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | MAX_IMPORT_BYTES, | Statement / continuation | Contributes MAX_IMPORT_BYTES, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | ConfigChangeResult, | Statement / continuation | Contributes ConfigChangeResult, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | ConfigExport, | Statement / continuation | Contributes ConfigExport, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | ConfigField, | Statement / continuation | Contributes ConfigField, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | ConfigImportApply, | Statement / continuation | Contributes ConfigImportApply, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | ConfigImportPreview, | Statement / continuation | Contributes ConfigImportPreview, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | ConfigImportRequest, | Statement / continuation | Contributes ConfigImportRequest, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | ConfigIssue, | Statement / continuation | Contributes ConfigIssue, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | ConfigPatch, | Statement / continuation | Contributes ConfigPatch, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | ConfigRollback, | Statement / continuation | Contributes ConfigRollback, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | ConfigSection, | Statement / continuation | Contributes ConfigSection, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | ConfigView, | Statement / continuation | Contributes ConfigView, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | ImportChange, | Statement / continuation | Contributes ImportChange, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | PersistenceInfo, | Statement / continuation | Contributes PersistenceInfo, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | RejectedValue, | Statement / continuation | Contributes RejectedValue, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | from app.models.status import Severity | Python import | from app.models.status import Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 49 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 50 | from app.services.redaction import REDACTED | Python import | from app.services.redaction import REDACTED | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | DOMAIN_LABELS = {"dashboard": "Dashboard", "common": "Common policy", "protected": "Protected runtime status"} | Assignment / annotation | Updates DOMAIN_LABELS from {'dashboard': 'Dashboard', 'common': 'Common policy', 'protected': 'Protected runtime status'}. | Evaluated in module / file scope; state changes may affect later calls. | DOMAIN_LABELS |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | class ConfigStore(Protocol): | Class definition | Binds ConfigStore with bases Protocol. | Class body is evaluated when the definition is reached. | ConfigStore |
| 56 | """Where configured values are kept: memory (no data directory) or the versioned file (Stage 32).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in ConfigStore; effects depend on adjacent lines. | Enclosing construct |
| 59 | def revision(self) -&gt; int: ... | Function definition | Binds revision with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | revision |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | def values(self) -&gt; dict[str, Any]: ... | Function definition | Binds values with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | values |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | def save(self, values: dict[str, Any], expected_revision: int) -&gt; int: ... | Function definition | Binds save with arguments self, values: dict[str, Any], expected_revision: int . | Defines the callable during module or class initialization; body runs on invocation. | save |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | def info(self) -&gt; PersistenceInfo: ... | Function definition | Binds info with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | info |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | class MemoryConfigStore: | Class definition | Binds MemoryConfigStore with bases object. | Class body is evaluated when the definition is reached. | MemoryConfigStore |
| 69 | """No data directory: configured values last for this process only.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | def __init__(self) -&gt; None: | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 72 | self._revision = 0 | Assignment / annotation | Updates self._revision from 0. | Evaluated in MemoryConfigStore.__init__; state changes may affect later calls. | self._revision |
| 73 | self._values: dict[str, Any] = {} | Assignment / annotation | Updates self._values from {}. | Evaluated in MemoryConfigStore.__init__; state changes may affect later calls. | self._values |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in MemoryConfigStore; effects depend on adjacent lines. | Enclosing construct |
| 76 | def revision(self) -&gt; int: | Function definition | Binds revision with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | revision |
| 77 | return self._revision | Return | Exits with self._revision. | Control and any result return to the caller. | Caller |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | def values(self) -&gt; dict[str, Any]: | Function definition | Binds values with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | values |
| 80 | return dict(self._values) | Return | Exits with dict(self._values). | Control and any result return to the caller. | Caller |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | def save(self, values: dict[str, Any], expected_revision: int) -&gt; int: | Function definition | Binds save with arguments self, values: dict[str, Any], expected_revision: int . | Defines the callable during module or class initialization; body runs on invocation. | save |
| 83 | if expected_revision != self._revision: | Conditional | Checks expected_revision != self._revision. | Only the matching branch executes in MemoryConfigStore.save. | Branch body |
| 84 | raise ApiProblem(ErrorCode.REVISION_CONFLICT, f"Configuration changed meanwhile (revision {self._revision})", | Exception | Raises ApiProblem(ErrorCode.REVISION_CONFLICT, f'Configuration changed meanwhile (revision {self._revision})', details={'expected': expected_revision, …. | Unwinds until a compatible handler catches it. | Exception handlers |
| 85 | details={"expected": expected_revision, "current": self._revision}) | Statement / continuation | Contributes details={"expected": expected_revision, "current": self._revision}) to the surrounding expression, declaration or configuration. | Interpreted in MemoryConfigStore.save; effects depend on adjacent lines. | Enclosing construct |
| 86 | self._values = dict(values) | Assignment / annotation | Updates self._values from dict(values). | Evaluated in MemoryConfigStore.save; state changes may affect later calls. | self._values |
| 87 | self._revision += 1 | Assignment / annotation | Updates self._revision from 1. | Evaluated in MemoryConfigStore.save; state changes may affect later calls. | self._revision |
| 88 | return self._revision | Return | Exits with self._revision. | Control and any result return to the caller. | Caller |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | def info(self) -&gt; PersistenceInfo: | Function definition | Binds info with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | info |
| 91 | return PersistenceInfo(enabled=False, detail="No data directory: configured values are kept in memory only (lost on restart)") | Return | Exits with PersistenceInfo(enabled=False, detail='No data directory: configured values are kept in memory only (lost on restart)'). | Control and any result return to the caller. | Caller |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | # ---- startup (before any service reads the settings) ------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | def collect_specs(registry: Any, extra: Optional[list[FieldSpec]] = None) -&gt; dict[str, FieldSpec]: | Function definition | Binds collect_specs with arguments registry: Any, extra: Optional[list[FieldSpec]]=None . | Defines the callable during module or class initialization; body runs on invocation. | collect_specs |
| 98 | specs: dict[str, FieldSpec] = {} | Assignment / annotation | Updates specs from {}. | Evaluated in collect_specs; state changes may affect later calls. | specs |
| 99 | for spec in dashboard_specs() + [s for a in registry.adapters() for s in a.config_fields()] + list(extra or []): | Iteration | Binds spec for members of dashboard_specs() + [s for a in registry.adapters() for s in a.config_fields()] + list(extra or []). | Repeats the enclosed operations in collect_specs. | Loop body |
| 100 | if spec.key in specs: | Conditional | Checks spec.key in specs. | Only the matching branch executes in collect_specs. | Branch body |
| 101 | raise ValueError(f"duplicate configuration key {spec.key}") | Exception | Raises ValueError(f'duplicate configuration key {spec.key}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 102 | if spec.domain in ("booster_t2", "unitree_r1") and spec.robot_id != spec.domain: | Conditional | Checks spec.domain in ('booster_t2', 'unitree_r1') and spec.robot_id != spec.domain. | Only the matching branch executes in collect_specs. | Branch body |
| 103 | raise ValueError(f"{spec.key}: a robot field belongs to its own robot") | Exception | Raises ValueError(f'{spec.key}: a robot field belongs to its own robot'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 104 | specs[spec.key] = spec | Assignment / annotation | Updates specs[spec.key] from spec. | Evaluated in collect_specs; state changes may affect later calls. | specs[spec.key] |
| 105 | return specs | Return | Exits with specs. | Control and any result return to the caller. | Caller |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | def persistable(spec: FieldSpec) -&gt; bool: | Function definition | Binds persistable with arguments spec: FieldSpec . | Defines the callable during module or class initialization; body runs on invocation. | persistable |
| 109 | """Stored on disk / exported: editable, not sensitive (secrets stay in the session or the environment).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 110 | return spec.editable and not spec.sensitive | Return | Exits with spec.editable and (not spec.sensitive). | Control and any result return to the caller. | Caller |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | def check_values(specs: dict[str, FieldSpec], values: dict[str, Any], effective: Callable[[str], Any], | Function definition | Binds check_values with arguments specs: dict[str, FieldSpec], values: dict[str, Any], effective: Callable[[str], Any], *, for_storage: bool=False . | Defines the callable during module or class initialization; body runs on invocation. | check_values |
| 114 | *, for_storage: bool = False) -&gt; tuple[dict[str, Any], list[RejectedValue]]: | Statement / continuation | Contributes *, for_storage: bool = False) -&gt; tuple[dict[str, Any], list[RejectedValue]]: to the surrounding expression, declaration or configuration. | Interpreted in check_values; effects depend on adjacent lines. | Enclosing construct |
| 115 | """Valid values and refusals (nothing applied). Protected / unknown / read-only keys are refused.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 116 | ok: dict[str, Any] = {} | Assignment / annotation | Updates ok from {}. | Evaluated in check_values; state changes may affect later calls. | ok |
| 117 | rejected: list[RejectedValue] = [] | Assignment / annotation | Updates rejected from []. | Evaluated in check_values; state changes may affect later calls. | rejected |
| 118 | for key, value in values.items(): | Iteration | Binds (key, value) for members of values.items(). | Repeats the enclosed operations in check_values. | Loop body |
| 119 | spec = specs.get(key) | Assignment / annotation | Updates spec from specs.get(key). | Evaluated in check_values; state changes may affect later calls. | spec |
| 120 | if key.startswith("protected.") or (spec is not None and spec.domain == "protected"): | Conditional | Checks key.startswith('protected.') or (spec is not None and spec.domain == 'protected'). | Only the matching branch executes in check_values. | Branch body |
| 121 | rejected.append(RejectedValue(key=key[:96], reason="protected", detail="Runtime and safety facts cannot be configured")) | Function or method call | Applies rejected.append to RejectedValue(key=key[:96], reason='protected', detail='Runtime and safety facts cannot be configured'). | Runs when check_values reaches the expression. | rejected.append |
| 122 | elif spec is None: | Conditional | Checks spec is None. | Only the matching branch executes in check_values. | Branch body |
| 123 | rejected.append(RejectedValue(key=key[:96], reason="unknown", detail="No such configuration field")) | Function or method call | Applies rejected.append to RejectedValue(key=key[:96], reason='unknown', detail='No such configuration field'). | Runs when check_values reaches the expression. | rejected.append |
| 124 | elif not spec.editable or (for_storage and not persistable(spec)): | Conditional | Checks not spec.editable or (for_storage and (not persistable(spec))). | Only the matching branch executes in check_values. | Branch body |
| 125 | rejected.append(RejectedValue(key=key, reason="read_only", detail=spec.read_only_reason or "Not editable")) | Function or method call | Applies rejected.append to RejectedValue(key=key, reason='read_only', detail=spec.read_only_reason or 'Not editable'). | Runs when check_values reaches the expression. | rejected.append |
| 126 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in check_values; effects depend on adjacent lines. | Enclosing construct |
| 127 | clean, error = validate(spec, value) | Assignment / annotation | Updates (clean, error) from validate(spec, value). | Evaluated in check_values; state changes may affect later calls. | (clean, error) |
| 128 | if error is None and spec.check is not None: | Conditional | Checks error is None and spec.check is not None. | Only the matching branch executes in check_values. | Branch body |
| 129 | error = spec.check(clean, lambda k: ok.get(k, effective(k))) | Assignment / annotation | Updates error from spec.check(clean, lambda k: ok.get(k, effective(k))). | Evaluated in check_values; state changes may affect later calls. | error |
| 130 | if error is not None: | Conditional | Checks error is not None. | Only the matching branch executes in check_values. | Branch body |
| 131 | rejected.append(RejectedValue(key=key, reason="invalid", detail=error)) | Function or method call | Applies rejected.append to RejectedValue(key=key, reason='invalid', detail=error). | Runs when check_values reaches the expression. | rejected.append |
| 132 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in check_values; effects depend on adjacent lines. | Enclosing construct |
| 133 | ok[key] = clean | Assignment / annotation | Updates ok[key] from clean. | Evaluated in check_values; state changes may affect later calls. | ok[key] |
| 134 | return ok, rejected | Return | Exits with (ok, rejected). | Control and any result return to the caller. | Caller |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | def _replace_path(obj: Any, path: str, value: Any) -&gt; Any: | Function definition | Binds _replace_path with arguments obj: Any, path: str, value: Any . | Defines the callable during module or class initialization; body runs on invocation. | _replace_path |
| 138 | head, _, rest = path.partition(".") | Assignment / annotation | Updates (head, _, rest) from path.partition('.'). | Evaluated in _replace_path; state changes may affect later calls. | (head, _, rest) |
| 139 | if not rest: | Conditional | Checks not rest. | Only the matching branch executes in _replace_path. | Branch body |
| 140 | return dataclasses.replace(obj, **{head: value}) | Return | Exits with dataclasses.replace(obj, **{head: value}). | Control and any result return to the caller. | Caller |
| 141 | return dataclasses.replace(obj, **{head: _replace_path(getattr(obj, head), rest, value)}) | Return | Exits with dataclasses.replace(obj, **{head: _replace_path(getattr(obj, head), rest, value)}). | Control and any result return to the caller. | Caller |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | def apply_startup(settings: Settings, specs: dict[str, FieldSpec], values: dict[str, Any], | Function definition | Binds apply_startup with arguments settings: Settings, specs: dict[str, FieldSpec], values: dict[str, Any], environ: Mapping[str, str] . | Defines the callable during module or class initialization; body runs on invocation. | apply_startup |
| 145 | environ: Mapping[str, str]) -&gt; tuple[Settings, set[str]]: | Statement / continuation | Contributes environ: Mapping[str, str]) -&gt; tuple[Settings, set[str]]: to the surrounding expression, declaration or configuration. | Interpreted in apply_startup; effects depend on adjacent lines. | Enclosing construct |
| 146 | """Settings with the persisted values applied, except where an environment variable is set.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 147 | applied: set[str] = set() | Assignment / annotation | Updates applied from set(). | Evaluated in apply_startup; state changes may affect later calls. | applied |
| 148 | for key, value in values.items(): | Iteration | Binds (key, value) for members of values.items(). | Repeats the enclosed operations in apply_startup. | Loop body |
| 149 | spec = specs.get(key) | Assignment / annotation | Updates spec from specs.get(key). | Evaluated in apply_startup; state changes may affect later calls. | spec |
| 150 | if spec is None or spec.settings_path is None or (spec.env is not None and spec.env in environ): | Conditional | Checks spec is None or spec.settings_path is None or (spec.env is not None and spec.env in environ). | Only the matching branch executes in apply_startup. | Branch body |
| 151 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in apply_startup; effects depend on adjacent lines. | Enclosing construct |
| 152 | settings = _replace_path(settings, spec.settings_path, value) | Assignment / annotation | Updates settings from _replace_path(settings, spec.settings_path, value). | Evaluated in apply_startup; state changes may affect later calls. | settings |
| 153 | applied.add(key) | Function or method call | Applies applied.add to key. | Runs when apply_startup reaches the expression. | applied.add |
| 154 | return settings, applied | Return | Exits with (settings, applied). | Control and any result return to the caller. | Caller |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | def load_persisted(store: Any, specs: dict[str, FieldSpec], settings: Settings) -&gt; tuple[dict[str, Any], list[ConfigIssue]]: | Function definition | Binds load_persisted with arguments store: Any, specs: dict[str, FieldSpec], settings: Settings . | Defines the callable during module or class initialization; body runs on invocation. | load_persisted |
| 158 | """The persisted values when every one of them is valid; otherwise none (never partly applied).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 159 | load = getattr(store, "load", None) | Assignment / annotation | Updates load from getattr(store, 'load', None). | Evaluated in load_persisted; state changes may affect later calls. | load |
| 160 | if load is None: | Conditional | Checks load is None. | Only the matching branch executes in load_persisted. | Branch body |
| 161 | return {}, [] | Return | Exits with ({}, []). | Control and any result return to the caller. | Caller |
| 162 | result = load() | Assignment / annotation | Updates result from load(). | Evaluated in load_persisted; state changes may affect later calls. | result |
| 163 | issues = list(result.issues) | Assignment / annotation | Updates issues from list(result.issues). | Evaluated in load_persisted; state changes may affect later calls. | issues |
| 164 | if not result.loaded: | Conditional | Checks not result.loaded. | Only the matching branch executes in load_persisted. | Branch body |
| 165 | return {}, issues | Return | Exits with ({}, issues). | Control and any result return to the caller. | Caller |
| 166 | defaults = {k: s.read(settings) for k, s in specs.items()} | Assignment / annotation | Updates defaults from {k: s.read(settings) for k, s in specs.items()}. | Evaluated in load_persisted; state changes may affect later calls. | defaults |
| 167 | ok, rejected = check_values(specs, result.values, lambda k: result.values.get(k, defaults.get(k)), for_storage=True) | Assignment / annotation | Updates (ok, rejected) from check_values(specs, result.values, lambda k: result.values.get(k, defaults.get(k)), for_storage=True). | Evaluated in load_persisted; state changes may affect later calls. | (ok, rejected) |
| 168 | rejected += [RejectedValue(key=k, reason=r, detail=d) for k, r, d in result.rejected]  # type: ignore[arg-type] | Assignment / annotation | Updates rejected from [RejectedValue(key=k, reason=r, detail=d) for k, r, d in result.rejected]. | Evaluated in load_persisted; state changes may affect later calls. | rejected |
| 169 | if rejected: | Conditional | Checks rejected. | Only the matching branch executes in load_persisted. | Branch body |
| 170 | detail = "; ".join(f"{r.key}: {r.reason}" for r in rejected[:5]) | Assignment / annotation | Updates detail from '; '.join((f'{r.key}: {r.reason}' for r in rejected[:5])). | Evaluated in load_persisted; state changes may affect later calls. | detail |
| 171 | issues.append(ConfigIssue(severity="error", code="persisted_config_invalid", | Function or method call | Applies issues.append to ConfigIssue(severity='error', code='persisted_config_invalid', message=f'The persisted configuration was not applied ({detail}); defaults and en…. | Runs when load_persisted reaches the expression. | issues.append |
| 172 | message=f"The persisted configuration was not applied ({detail}); defaults and environment apply")) | Statement / continuation | Contributes message=f"The persisted configuration was not applied ({detail}); defaults and environment apply")) to the surrounding expression, declaration or configuration. | Interpreted in load_persisted; effects depend on adjacent lines. | Enclosing construct |
| 173 | store.accept({}, False, f"Persisted configuration not applied: {detail}") | Function or method call | Applies store.accept to {}, False, f'Persisted configuration not applied: {detail}'. | Runs when load_persisted reaches the expression. | store.accept |
| 174 | return {}, issues | Return | Exits with ({}, issues). | Control and any result return to the caller. | Caller |
| 175 | store.accept(ok, True) | Function or method call | Applies store.accept to ok, True. | Runs when load_persisted reaches the expression. | store.accept |
| 176 | return ok, issues | Return | Exits with (ok, issues). | Control and any result return to the caller. | Caller |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | class ConfigService: | Class definition | Binds ConfigService with bases object. | Class body is evaluated when the definition is reached. | ConfigService |
| 180 | def __init__( | Function definition | Binds __init__ with arguments self, settings: Settings, registry: Any, health: Any, motions: Any, store: ConfigStore, environ: Mapping[str, str], logs: Any=Non… . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 181 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in ConfigService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 182 | settings: Settings, | Statement / continuation | Contributes settings: Settings, to the surrounding expression, declaration or configuration. | Interpreted in ConfigService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 183 | registry: Any, | Statement / continuation | Contributes registry: Any, to the surrounding expression, declaration or configuration. | Interpreted in ConfigService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 184 | health: Any, | Statement / continuation | Contributes health: Any, to the surrounding expression, declaration or configuration. | Interpreted in ConfigService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 185 | motions: Any, | Statement / continuation | Contributes motions: Any, to the surrounding expression, declaration or configuration. | Interpreted in ConfigService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 186 | store: ConfigStore, | Statement / continuation | Contributes store: ConfigStore, to the surrounding expression, declaration or configuration. | Interpreted in ConfigService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 187 | environ: Mapping[str, str], | Statement / continuation | Contributes environ: Mapping[str, str], to the surrounding expression, declaration or configuration. | Interpreted in ConfigService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 188 | logs: Any = None, | Statement / continuation | Contributes logs: Any = None, to the surrounding expression, declaration or configuration. | Interpreted in ConfigService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 189 | extra_specs: Optional[list[FieldSpec]] = None, | Statement / continuation | Contributes extra_specs: Optional[list[FieldSpec]] = None, to the surrounding expression, declaration or configuration. | Interpreted in ConfigService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 190 | startup_persisted: Optional[set[str]] = None, | Statement / continuation | Contributes startup_persisted: Optional[set[str]] = None, to the surrounding expression, declaration or configuration. | Interpreted in ConfigService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 191 | issues: Optional[list[ConfigIssue]] = None, | Statement / continuation | Contributes issues: Optional[list[ConfigIssue]] = None, to the surrounding expression, declaration or configuration. | Interpreted in ConfigService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 192 | initial_values: Optional[dict[str, Any]] = None, | Statement / continuation | Contributes initial_values: Optional[dict[str, Any]] = None, to the surrounding expression, declaration or configuration. | Interpreted in ConfigService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 193 | specs: Optional[dict[str, FieldSpec]] = None, | Statement / continuation | Contributes specs: Optional[dict[str, FieldSpec]] = None, to the surrounding expression, declaration or configuration. | Interpreted in ConfigService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 194 | ) -&gt; None: | Statement / continuation | Contributes ) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in ConfigService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 195 | self._settings = settings | Assignment / annotation | Updates self._settings from settings. | Evaluated in ConfigService.__init__; state changes may affect later calls. | self._settings |
| 196 | self._registry = registry | Assignment / annotation | Updates self._registry from registry. | Evaluated in ConfigService.__init__; state changes may affect later calls. | self._registry |
| 197 | self._health = health | Assignment / annotation | Updates self._health from health. | Evaluated in ConfigService.__init__; state changes may affect later calls. | self._health |
| 198 | self._motions = motions | Assignment / annotation | Updates self._motions from motions. | Evaluated in ConfigService.__init__; state changes may affect later calls. | self._motions |
| 199 | self._store = store | Assignment / annotation | Updates self._store from store. | Evaluated in ConfigService.__init__; state changes may affect later calls. | self._store |
| 200 | self._environ = dict(environ) | Assignment / annotation | Updates self._environ from dict(environ). | Evaluated in ConfigService.__init__; state changes may affect later calls. | self._environ |
| 201 | self._logs = logs | Assignment / annotation | Updates self._logs from logs. | Evaluated in ConfigService.__init__; state changes may affect later calls. | self._logs |
| 202 | self._lock = threading.RLock() | Assignment / annotation | Updates self._lock from threading.RLock(). | Evaluated in ConfigService.__init__; state changes may affect later calls. | self._lock |
| 203 | self._specs = specs if specs is not None else collect_specs(registry, extra_specs) | Assignment / annotation | Updates self._specs from specs if specs is not None else collect_specs(registry, extra_specs). | Evaluated in ConfigService.__init__; state changes may affect later calls. | self._specs |
| 204 | # Keys whose effective value at startup came from the persisted configuration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 205 | self._startup_persisted = set(startup_persisted or ()) | Assignment / annotation | Updates self._startup_persisted from set(startup_persisted or ()). | Evaluated in ConfigService.__init__; state changes may affect later calls. | self._startup_persisted |
| 206 | self._issues = list(issues or []) | Assignment / annotation | Updates self._issues from list(issues or []). | Evaluated in ConfigService.__init__; state changes may affect later calls. | self._issues |
| 207 | self._hooks: dict[str, Callable[[Any], None]] = {} | Assignment / annotation | Updates self._hooks from {}. | Evaluated in ConfigService.__init__; state changes may affect later calls. | self._hooks |
| 208 | # Configured values: persisted (valid) values, plus session-only sensitive ones. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 209 | self._configured: dict[str, Any] = dict(initial_values if initial_values is not None else store.values()) | Assignment / annotation | Updates self._configured from dict(initial_values if initial_values is not None else store.values()). | Evaluated in ConfigService.__init__; state changes may affect later calls. | self._configured |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 | # ---- wiring --------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | def on_change(self, key: str, hook: Callable[[Any], None]) -&gt; None: | Function definition | Binds on_change with arguments self, key: str, hook: Callable[[Any], None] . | Defines the callable during module or class initialization; body runs on invocation. | on_change |
| 214 | """Apply a live field (``restart_required`` False) in the running process.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 215 | spec = self._specs[key] | Assignment / annotation | Updates spec from self._specs[key]. | Evaluated in ConfigService.on_change; state changes may affect later calls. | spec |
| 216 | if spec.restart_required or not spec.editable: | Conditional | Checks spec.restart_required or not spec.editable. | Only the matching branch executes in ConfigService.on_change. | Branch body |
| 217 | raise ValueError(f"{key} is not a live field") | Exception | Raises ValueError(f'{key} is not a live field'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 218 | self._hooks[key] = hook | Assignment / annotation | Updates self._hooks[key] from hook. | Evaluated in ConfigService.on_change; state changes may affect later calls. | self._hooks[key] |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | def specs(self) -&gt; dict[str, FieldSpec]: | Function definition | Binds specs with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | specs |
| 221 | return dict(self._specs) | Return | Exits with dict(self._specs). | Control and any result return to the caller. | Caller |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 | # ---- values --------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 | def _env_set(self, spec: FieldSpec) -&gt; bool: | Function definition | Binds _env_set with arguments self, spec: FieldSpec . | Defines the callable during module or class initialization; body runs on invocation. | _env_set |
| 226 | return spec.env is not None and spec.env in self._environ | Return | Exits with spec.env is not None and spec.env in self._environ. | Control and any result return to the caller. | Caller |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | def _resolve(self, spec: FieldSpec, configured: dict[str, Any]) -&gt; tuple[Any, Any, str, bool]: | Function definition | Binds _resolve with arguments self, spec: FieldSpec, configured: dict[str, Any] . | Defines the callable during module or class initialization; body runs on invocation. | _resolve |
| 229 | """(effective, configured shown, source, pending_restart).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 230 | started = spec.read(self._settings) | Assignment / annotation | Updates started from spec.read(self._settings). | Evaluated in ConfigService._resolve; state changes may affect later calls. | started |
| 231 | has = spec.key in configured | Assignment / annotation | Updates has from spec.key in configured. | Evaluated in ConfigService._resolve; state changes may affect later calls. | has |
| 232 | if self._env_set(spec): | Conditional | Checks self._env_set(spec). | Only the matching branch executes in ConfigService._resolve. | Branch body |
| 233 | return started, configured.get(spec.key) if has and configured[spec.key] != started else None, "environment", False | Return | Exits with (started, configured.get(spec.key) if has and configured[spec.key] != started else None, 'environment', False). | Control and any result return to the caller. | Caller |
| 234 | if has and not spec.restart_required: | Conditional | Checks has and (not spec.restart_required). | Only the matching branch executes in ConfigService._resolve. | Branch body |
| 235 | return configured[spec.key], None, "persisted", False | Return | Exits with (configured[spec.key], None, 'persisted', False). | Control and any result return to the caller. | Caller |
| 236 | source = "persisted" if spec.key in self._startup_persisted else ("default" if spec.editable or spec.env else "code") | Assignment / annotation | Updates source from 'persisted' if spec.key in self._startup_persisted else 'default' if spec.editable or spec.env else 'code'. | Evaluated in ConfigService._resolve; state changes may affect later calls. | source |
| 237 | if has and configured[spec.key] != started: | Conditional | Checks has and configured[spec.key] != started. | Only the matching branch executes in ConfigService._resolve. | Branch body |
| 238 | return started, configured[spec.key], source, True | Return | Exits with (started, configured[spec.key], source, True). | Control and any result return to the caller. | Caller |
| 239 | return started, None, source, False | Return | Exits with (started, None, source, False). | Control and any result return to the caller. | Caller |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 | def effective(self, key: str) -&gt; Any: | Function definition | Binds effective with arguments self, key: str . | Defines the callable during module or class initialization; body runs on invocation. | effective |
| 242 | spec = self._specs[key] | Assignment / annotation | Updates spec from self._specs[key]. | Evaluated in ConfigService.effective; state changes may affect later calls. | spec |
| 243 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 244 | return self._resolve(spec, self._configured)[0] | Return | Exits with self._resolve(spec, self._configured)[0]. | Control and any result return to the caller. | Caller |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | def _field(self, spec: FieldSpec, configured: dict[str, Any]) -&gt; ConfigField: | Function definition | Binds _field with arguments self, spec: FieldSpec, configured: dict[str, Any] . | Defines the callable during module or class initialization; body runs on invocation. | _field |
| 247 | effective, shown, source, pending = self._resolve(spec, configured) | Assignment / annotation | Updates (effective, shown, source, pending) from self._resolve(spec, configured). | Evaluated in ConfigService._field; state changes may affect later calls. | (effective, shown, source, pending) |
| 248 | hide = (lambda v: REDACTED if v not in (None, "") else v) if spec.sensitive else (lambda v: v) | Assignment / annotation | Updates hide from (lambda v: REDACTED if v not in (None, '') else v) if spec.sensitive else lambda v: v. | Evaluated in ConfigService._field; state changes may affect later calls. | hide |
| 249 | reason = spec.read_only_reason | Assignment / annotation | Updates reason from spec.read_only_reason. | Evaluated in ConfigService._field; state changes may affect later calls. | reason |
| 250 | if spec.editable and self._env_set(spec): | Conditional | Checks spec.editable and self._env_set(spec). | Only the matching branch executes in ConfigService._field. | Branch body |
| 251 | reason = f"Overridden by {spec.env} (environment); a configured value takes effect only without it" | Assignment / annotation | Updates reason from f'Overridden by {spec.env} (environment); a configured value takes effect only without it'. | Evaluated in ConfigService._field; state changes may affect later calls. | reason |
| 252 | elif spec.editable and spec.sensitive: | Conditional | Checks spec.editable and spec.sensitive. | Only the matching branch executes in ConfigService._field. | Branch body |
| 253 | reason = "Sensitive: kept for this session only (never written to disk or exported)" | Assignment / annotation | Updates reason from 'Sensitive: kept for this session only (never written to disk or exported)'. | Evaluated in ConfigService._field; state changes may affect later calls. | reason |
| 254 | return ConfigField( | Return | Exits with ConfigField(key=spec.key, domain=spec.domain, robot_id=spec.robot_id, label=spec.label, description=spec.description, type=spec.type, effective_…. | Control and any result return to the caller. | Caller |
| 255 | key=spec.key, domain=spec.domain, robot_id=spec.robot_id, label=spec.label, description=spec.description, type=spec.type, | Statement / continuation | Contributes key=spec.key, domain=spec.domain, robot_id=spec.robot_id, label=spec.label, description=spec.description, type=spec.type, to the surrounding expression, declaration or configuration. | Interpreted in ConfigService._field; effects depend on adjacent lines. | Enclosing construct |
| 256 | effective_value=hide(effective), configured_value=hide(shown), default_value=hide(spec.default), source=source, | Function or method call | Applies hide to effective. | Runs when ConfigService._field reaches the expression. | hide |
| 257 | units=spec.units, editable=spec.editable, restart_required=spec.restart_required and spec.editable, pending_restart=pending, | Statement / continuation | Contributes units=spec.units, editable=spec.editable, restart_required=spec.restart_required and spec.editable, pending_restart=pending, to the surrounding expression, declaration or configuration. | Interpreted in ConfigService._field; effects depend on adjacent lines. | Enclosing construct |
| 258 | persistable=persistable(spec), sensitive=spec.sensitive, env=spec.env, enum_values=list(spec.enum_values) or None, | Function or method call | Applies persistable to spec. | Runs when ConfigService._field reaches the expression. | persistable |
| 259 | minimum=spec.minimum, maximum=spec.maximum, pattern=spec.pattern, | Statement / continuation | Contributes minimum=spec.minimum, maximum=spec.maximum, pattern=spec.pattern, to the surrounding expression, declaration or configuration. | Interpreted in ConfigService._field; effects depend on adjacent lines. | Enclosing construct |
| 260 | read_only_reason=reason if (not spec.editable or self._env_set(spec) or spec.sensitive) else "", | Function or method call | Applies self._env_set to spec. | Runs when ConfigService._field reaches the expression. | self._env_set |
| 261 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 262 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 263 | def view(self) -&gt; ConfigView: | Function definition | Binds view with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | view |
| 264 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 265 | configured = dict(self._configured) | Assignment / annotation | Updates configured from dict(self._configured). | Evaluated in ConfigService.view; state changes may affect later calls. | configured |
| 266 | revision = self._store.revision | Assignment / annotation | Updates revision from self._store.revision. | Evaluated in ConfigService.view; state changes may affect later calls. | revision |
| 267 | sections: list[ConfigSection] = [] | Assignment / annotation | Updates sections from []. | Evaluated in ConfigService.view; state changes may affect later calls. | sections |
| 268 | for domain in ("dashboard", "common", "booster_t2", "unitree_r1"): | Iteration | Binds domain for members of ('dashboard', 'common', 'booster_t2', 'unitree_r1'). | Repeats the enclosed operations in ConfigService.view. | Loop body |
| 269 | fields = [self._field(s, configured) for s in self._specs.values() if s.domain == domain] | Assignment / annotation | Updates fields from [self._field(s, configured) for s in self._specs.values() if s.domain == domain]. | Evaluated in ConfigService.view; state changes may affect later calls. | fields |
| 270 | if fields: | Conditional | Checks fields. | Only the matching branch executes in ConfigService.view. | Branch body |
| 271 | robot = self._registry.get(domain) if domain in ("booster_t2", "unitree_r1") else None | Assignment / annotation | Updates robot from self._registry.get(domain) if domain in ('booster_t2', 'unitree_r1') else None. | Evaluated in ConfigService.view; state changes may affect later calls. | robot |
| 272 | sections.append(ConfigSection(domain=domain, robot_id=robot.id if robot else None, | Function or method call | Applies sections.append to ConfigSection(domain=domain, robot_id=robot.id if robot else None, label=robot.name if robot else DOMAIN_LABELS[domain], fields=fields). | Runs when ConfigService.view reaches the expression. | sections.append |
| 273 | label=robot.name if robot else DOMAIN_LABELS[domain], fields=fields)) | Statement / continuation | Contributes label=robot.name if robot else DOMAIN_LABELS[domain], fields=fields)) to the surrounding expression, declaration or configuration. | Interpreted in ConfigService.view; effects depend on adjacent lines. | Enclosing construct |
| 274 | sections.append(self._protected()) | Function or method call | Applies sections.append to self._protected(). | Runs when ConfigService.view reaches the expression. | sections.append |
| 275 | return ConfigView(revision=revision, sections=sections, issues=list(self._issues), persistence=self._store.info()) | Return | Exits with ConfigView(revision=revision, sections=sections, issues=list(self._issues), persistence=self._store.info()). | Control and any result return to the caller. | Caller |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 | # ---- protected runtime / safety facts (read-only, never persisted) ----------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 278 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 279 | def _protected(self) -&gt; ConfigSection: | Function definition | Binds _protected with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _protected |
| 280 | def fact(key: str, label: str, value: Any, type_: str = "str", robot_id: Optional[str] = None, detail: str = "") -&gt; ConfigField: | Function definition | Binds fact with arguments key: str, label: str, value: Any, type_: str='str', robot_id: Optional[str]=None, detail: str='' . | Defines the callable during module or class initialization; body runs on invocation. | fact |
| 281 | return ConfigField(key=f"protected.{key}", domain="protected", robot_id=robot_id, label=label, description=detail, | Return | Exits with ConfigField(key=f'protected.{key}', domain='protected', robot_id=robot_id, label=label, description=detail, type=type_, effective_value=value, s…. | Control and any result return to the caller. | Caller |
| 282 | type=type_, effective_value=value, source="runtime", read_only_reason="A runtime / safety fact, never a setting") | Statement / continuation | Contributes type=type_, effective_value=value, source="runtime", read_only_reason="A runtime / safety fact, never a setting") to the surrounding expression, declaration or configuration. | Interpreted in ConfigService._protected.fact; effects depend on adjacent lines. | Enclosing construct |
| 283 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 284 | active = self._registry.active() | Assignment / annotation | Updates active from self._registry.active(). | Evaluated in ConfigService._protected; state changes may affect later calls. | active |
| 285 | fields = [fact("active_robot", "Active robot", active.id, detail="Operator selection (Robot selector), not a setting"), | Assignment / annotation | Updates fields from [fact('active_robot', 'Active robot', active.id, detail='Operator selection (Robot selector), not a setting'), fact('physical_execution_policy', 'Physical exec…. | Evaluated in ConfigService._protected; state changes may affect later calls. | fields |
| 286 | fact("physical_execution_policy", "Physical execution policy", "denied (production policy until Stage 43)")] | Function or method call | Applies fact to 'physical_execution_policy', 'Physical execution policy', 'denied (production policy until Stage 43)'. | Runs when ConfigService._protected reaches the expression. | fact |
| 287 | for descriptor in self._registry.list(): | Iteration | Binds descriptor for members of self._registry.list(). | Repeats the enclosed operations in ConfigService._protected. | Loop body |
| 288 | rid = descriptor.id | Assignment / annotation | Updates rid from descriptor.id. | Evaluated in ConfigService._protected; state changes may affect later calls. | rid |
| 289 | health = self._health.robot(rid) | Assignment / annotation | Updates health from self._health.robot(rid). | Evaluated in ConfigService._protected; state changes may affect later calls. | health |
| 290 | fields += [ | Assignment / annotation | Updates fields from [fact(f'{rid}.runtime_owner', f'{descriptor.name}: runtime owned here', health.runtime.runtime_owner, 'bool', rid), fact(f'{rid}.runtime_state', f'{descriptor.…. | Evaluated in ConfigService._protected; state changes may affect later calls. | fields |
| 291 | fact(f"{rid}.runtime_owner", f"{descriptor.name}: runtime owned here", health.runtime.runtime_owner, "bool", rid), | Function or method call | Applies fact to f'{rid}.runtime_owner', f'{descriptor.name}: runtime owned here', health.runtime.runtime_owner, 'bool', rid. | Runs when ConfigService._protected reaches the expression. | fact |
| 292 | fact(f"{rid}.runtime_state", f"{descriptor.name}: runtime state", health.runtime.runtime_state.value, robot_id=rid), | Function or method call | Applies fact to f'{rid}.runtime_state', f'{descriptor.name}: runtime state', health.runtime.runtime_state.value. | Runs when ConfigService._protected reaches the expression. | fact |
| 293 | fact(f"{rid}.connection_state", f"{descriptor.name}: connection", health.runtime.connection_state.value, robot_id=rid), | Function or method call | Applies fact to f'{rid}.connection_state', f'{descriptor.name}: connection', health.runtime.connection_state.value. | Runs when ConfigService._protected reaches the expression. | fact |
| 294 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 295 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in ConfigService._protected; effects depend on adjacent lines. | Enclosing construct |
| 296 | physical = self._motions.status(rid).physical | Assignment / annotation | Updates physical from self._motions.status(rid).physical. | Evaluated in ConfigService._protected; state changes may affect later calls. | physical |
| 297 | except ApiProblem: | Statement / continuation | Contributes except ApiProblem: to the surrounding expression, declaration or configuration. | Interpreted in ConfigService._protected; effects depend on adjacent lines. | Enclosing construct |
| 298 | physical = None | Assignment / annotation | Updates physical from None. | Evaluated in ConfigService._protected; state changes may affect later calls. | physical |
| 299 | if physical is not None: | Conditional | Checks physical is not None. | Only the matching branch executes in ConfigService._protected. | Branch body |
| 300 | fields += [ | Assignment / annotation | Updates fields from [fact(f'{rid}.physical_execution_allowed', f'{descriptor.name}: physical execution allowed', physical.physical_execution_allowed, 'bool', rid), fact(f'{rid}.ha…. | Evaluated in ConfigService._protected; state changes may affect later calls. | fields |
| 301 | fact(f"{rid}.physical_execution_allowed", f"{descriptor.name}: physical execution allowed", | Function or method call | Applies fact to f'{rid}.physical_execution_allowed', f'{descriptor.name}: physical execution allowed', physical.physical_execution_allowed, 'bool', rid. | Runs when ConfigService._protected reaches the expression. | fact |
| 302 | physical.physical_execution_allowed, "bool", rid), | Statement / continuation | Contributes physical.physical_execution_allowed, "bool", rid), to the surrounding expression, declaration or configuration. | Interpreted in ConfigService._protected; effects depend on adjacent lines. | Enclosing construct |
| 303 | fact(f"{rid}.hardware_acceptance", f"{descriptor.name}: hardware acceptance", physical.hardware_acceptance, robot_id=rid), | Function or method call | Applies fact to f'{rid}.hardware_acceptance', f'{descriptor.name}: hardware acceptance', physical.hardware_acceptance. | Runs when ConfigService._protected reaches the expression. | fact |
| 304 | ] + [fact(f"{rid}.prerequisite.{p.key}", f"{descriptor.name}: {p.name}", p.ok, "bool", rid, p.detail) | Function or method call | Applies fact to f'{rid}.prerequisite.{p.key}', f'{descriptor.name}: {p.name}', p.ok, 'bool', rid, p.detail. | Runs when ConfigService._protected reaches the expression. | fact |
| 305 | for p in physical.prerequisites] | Statement / continuation | Contributes for p in physical.prerequisites] to the surrounding expression, declaration or configuration. | Interpreted in ConfigService._protected; effects depend on adjacent lines. | Enclosing construct |
| 306 | return ConfigSection(domain="protected", label=DOMAIN_LABELS["protected"], fields=fields) | Return | Exits with ConfigSection(domain='protected', label=DOMAIN_LABELS['protected'], fields=fields). | Control and any result return to the caller. | Caller |
| 307 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 308 | # ---- changes ------------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 309 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 310 | def check(self, values: dict[str, Any], configured: dict[str, Any], *, for_storage: bool = False) -&gt; tuple[dict[str, Any], list[RejectedValue]]: | Function definition | Binds check with arguments self, values: dict[str, Any], configured: dict[str, Any], *, for_storage: bool=False . | Defines the callable during module or class initialization; body runs on invocation. | check |
| 311 | return check_values(self._specs, values, lambda k: self._resolve(self._specs[k], configured)[0], for_storage=for_storage) | Return | Exits with check_values(self._specs, values, lambda k: self._resolve(self._specs[k], configured)[0], for_storage=for_storage). | Control and any result return to the caller. | Caller |
| 312 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 313 | def _require_revision(self, expected: int) -&gt; None: | Function definition | Binds _require_revision with arguments self, expected: int . | Defines the callable during module or class initialization; body runs on invocation. | _require_revision |
| 314 | if expected != self._store.revision: | Conditional | Checks expected != self._store.revision. | Only the matching branch executes in ConfigService._require_revision. | Branch body |
| 315 | raise ApiProblem(ErrorCode.REVISION_CONFLICT, f"Configuration is at revision {self._store.revision}, not {expected}: " | Exception | Raises ApiProblem(ErrorCode.REVISION_CONFLICT, f'Configuration is at revision {self._store.revision}, not {expected}: reload and apply again', details=…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 316 | "reload and apply again", details={"current": self._store.revision, "expected": expected}) | Statement / continuation | Contributes "reload and apply again", details={"current": self._store.revision, "expected": expected}) to the surrounding expression, declaration or configuration. | Interpreted in ConfigService._require_revision; effects depend on adjacent lines. | Enclosing construct |
| 317 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 318 | def patch(self, body: ConfigPatch) -&gt; ConfigChangeResult: | Function definition | Binds patch with arguments self, body: ConfigPatch . | Defines the callable during module or class initialization; body runs on invocation. | patch |
| 319 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 320 | self._require_revision(body.expected_revision) | Function or method call | Applies self._require_revision to body.expected_revision. | Runs when ConfigService.patch reaches the expression. | self._require_revision |
| 321 | ok, rejected = self.check(body.values, self._configured) | Assignment / annotation | Updates (ok, rejected) from self.check(body.values, self._configured). | Evaluated in ConfigService.patch; state changes may affect later calls. | (ok, rejected) |
| 322 | if rejected: | Conditional | Checks rejected. | Only the matching branch executes in ConfigService.patch. | Branch body |
| 323 | raise ApiProblem(ErrorCode.INVALID_REQUEST, "Configuration change refused: nothing was applied", | Exception | Raises ApiProblem(ErrorCode.INVALID_REQUEST, 'Configuration change refused: nothing was applied', details={'rejected': [r.model_dump() for r in rejecte…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 324 | details={"rejected": [r.model_dump() for r in rejected]}) | Function or method call | Applies r.model_dump to the configured arguments. | Runs when ConfigService.patch reaches the expression. | r.model_dump |
| 325 | return self._commit({**self._configured, **ok}, ok, body.expected_revision, "configuration changed") | Return | Exits with self._commit({**self._configured, **ok}, ok, body.expected_revision, 'configuration changed'). | Control and any result return to the caller. | Caller |
| 326 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 327 | def _commit(self, merged: dict[str, Any], changed: dict[str, Any], expected: int, what: str) -&gt; ConfigChangeResult: | Function definition | Binds _commit with arguments self, merged: dict[str, Any], changed: dict[str, Any], expected: int, what: str . | Defines the callable during module or class initialization; body runs on invocation. | _commit |
| 328 | """Persist (only storable values), then apply. A failed write changes nothing.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 329 | stored = {k: v for k, v in merged.items() if persistable(self._specs[k])} | Assignment / annotation | Updates stored from {k: v for k, v in merged.items() if persistable(self._specs[k])}. | Evaluated in ConfigService._commit; state changes may affect later calls. | stored |
| 330 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in ConfigService._commit; effects depend on adjacent lines. | Enclosing construct |
| 331 | revision = self._store.save(stored, expected) | Assignment / annotation | Updates revision from self._store.save(stored, expected). | Evaluated in ConfigService._commit; state changes may affect later calls. | revision |
| 332 | except OSError as exc:  # the write failed: the previous file is intact and nothing is applied | Statement / continuation | Contributes except OSError as exc: # the write failed: the previous file is intact and nothing is applied to the surrounding expression, declaration or configuration. | Interpreted in ConfigService._commit; effects depend on adjacent lines. | Enclosing construct |
| 333 | raise ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, f"Configuration could not be saved ({type(exc).__name__}); nothing changed", | Exception | Raises ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, f'Configuration could not be saved ({type(exc).__name__}); nothing changed', details={'capability':…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 334 | details={"capability": "config_persistence"}) from exc | Statement / continuation | Contributes details={"capability": "config_persistence"}) from exc to the surrounding expression, declaration or configuration. | Interpreted in ConfigService._commit; effects depend on adjacent lines. | Enclosing construct |
| 335 | self._configured = dict(merged) | Assignment / annotation | Updates self._configured from dict(merged). | Evaluated in ConfigService._commit; state changes may affect later calls. | self._configured |
| 336 | applied, pending, overridden = [], [], [] | Assignment / annotation | Updates (applied, pending, overridden) from ([], [], []). | Evaluated in ConfigService._commit; state changes may affect later calls. | (applied, pending, overridden) |
| 337 | for key, value in changed.items(): | Iteration | Binds (key, value) for members of changed.items(). | Repeats the enclosed operations in ConfigService._commit. | Loop body |
| 338 | spec = self._specs[key] | Assignment / annotation | Updates spec from self._specs[key]. | Evaluated in ConfigService._commit; state changes may affect later calls. | spec |
| 339 | if self._env_set(spec): | Conditional | Checks self._env_set(spec). | Only the matching branch executes in ConfigService._commit. | Branch body |
| 340 | overridden.append(key) | Function or method call | Applies overridden.append to key. | Runs when ConfigService._commit reaches the expression. | overridden.append |
| 341 | elif spec.restart_required: | Conditional | Checks spec.restart_required. | Only the matching branch executes in ConfigService._commit. | Branch body |
| 342 | (pending if value != spec.read(self._settings) else applied).append(key) | Function or method call | Applies (pending if value != spec.read(self._settings) else applied).append to key. | Runs when ConfigService._commit reaches the expression. | (pending if value != spec.read(self._settings) else applied).append |
| 343 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in ConfigService._commit; effects depend on adjacent lines. | Enclosing construct |
| 344 | hook = self._hooks.get(key) | Assignment / annotation | Updates hook from self._hooks.get(key). | Evaluated in ConfigService._commit; state changes may affect later calls. | hook |
| 345 | if hook is not None: | Conditional | Checks hook is not None. | Only the matching branch executes in ConfigService._commit. | Branch body |
| 346 | hook(value) | Function or method call | Applies hook to value. | Runs when ConfigService._commit reaches the expression. | hook |
| 347 | applied.append(key) | Function or method call | Applies applied.append to key. | Runs when ConfigService._commit reaches the expression. | applied.append |
| 348 | if self._logs is not None: | Conditional | Checks self._logs is not None. | Only the matching branch executes in ConfigService._commit. | Branch body |
| 349 | shown = {k: (REDACTED if self._specs[k].sensitive else v) for k, v in changed.items()} | Assignment / annotation | Updates shown from {k: REDACTED if self._specs[k].sensitive else v for k, v in changed.items()}. | Evaluated in ConfigService._commit; state changes may affect later calls. | shown |
| 350 | self._logs.add(Severity.INFO, "configuration", f"{what} (revision {revision}): {', '.join(sorted(changed)) or 'no values'}", | Function or method call | Applies self._logs.add to Severity.INFO, 'configuration', f'{what} (revision {revision}): {', '.join(sorted(changed)) or 'no values'}'. | Runs when ConfigService._commit reaches the expression. | self._logs.add |
| 351 | category="configuration", code="config_changed", | Statement / continuation | Contributes category="configuration", code="config_changed", to the surrounding expression, declaration or configuration. | Interpreted in ConfigService._commit; effects depend on adjacent lines. | Enclosing construct |
| 352 | details={"values": shown, "pending_restart": pending, "environment_overridden": overridden}) | Statement / continuation | Contributes details={"values": shown, "pending_restart": pending, "environment_overridden": overridden}) to the surrounding expression, declaration or configuration. | Interpreted in ConfigService._commit; effects depend on adjacent lines. | Enclosing construct |
| 353 | return ConfigChangeResult(revision=revision, applied=applied, pending_restart=pending, environment_overridden=overridden, | Return | Exits with ConfigChangeResult(revision=revision, applied=applied, pending_restart=pending, environment_overridden=overridden, view=self.view()). | Control and any result return to the caller. | Caller |
| 354 | view=self.view()) | Function or method call | Applies self.view to the configured arguments. | Runs when ConfigService._commit reaches the expression. | self.view |
| 355 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 356 | # ---- export / import / rollback (Stage 32) ------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 357 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 358 | def export(self) -&gt; ConfigExport: | Function definition | Binds export with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | export |
| 359 | """The persisted (configured) values that are safe to move: never secrets, runtime facts or safety state.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 360 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 361 | values = {k: v for k, v in self._configured.items() if persistable(self._specs[k])} | Assignment / annotation | Updates values from {k: v for k, v in self._configured.items() if persistable(self._specs[k])}. | Evaluated in ConfigService.export; state changes may affect later calls. | values |
| 362 | doc = document(values, self._store.revision, stamp="exported_at") | Assignment / annotation | Updates doc from document(values, self._store.revision, stamp='exported_at'). | Evaluated in ConfigService.export; state changes may affect later calls. | doc |
| 363 | return ConfigExport(**doc) | Return | Exits with ConfigExport(**doc). | Control and any result return to the caller. | Caller |
| 364 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 365 | def _parse_import(self, content: str) -&gt; tuple[Any, dict[str, Any], list[RejectedValue]]: | Function definition | Binds _parse_import with arguments self, content: str . | Defines the callable during module or class initialization; body runs on invocation. | _parse_import |
| 366 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in ConfigService._parse_import; effects depend on adjacent lines. | Enclosing construct |
| 367 | parsed = parse_document(content, max_bytes=MAX_IMPORT_BYTES) | Assignment / annotation | Updates parsed from parse_document(content, max_bytes=MAX_IMPORT_BYTES). | Evaluated in ConfigService._parse_import; state changes may affect later calls. | parsed |
| 368 | except ConfigDocumentError as exc: | Statement / continuation | Contributes except ConfigDocumentError as exc: to the surrounding expression, declaration or configuration. | Interpreted in ConfigService._parse_import; effects depend on adjacent lines. | Enclosing construct |
| 369 | raise ApiProblem(ErrorCode.INVALID_REQUEST, f"Not a configuration export: {exc}") from exc | Exception | Raises ApiProblem(ErrorCode.INVALID_REQUEST, f'Not a configuration export: {exc}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 370 | ok, rejected = self.check(parsed.values, self._configured, for_storage=True) | Assignment / annotation | Updates (ok, rejected) from self.check(parsed.values, self._configured, for_storage=True). | Evaluated in ConfigService._parse_import; state changes may affect later calls. | (ok, rejected) |
| 371 | rejected = [RejectedValue(key=k, reason=r, detail=d) for k, r, d in parsed.rejected] + rejected  # type: ignore[arg-type] | Assignment / annotation | Updates rejected from [RejectedValue(key=k, reason=r, detail=d) for k, r, d in parsed.rejected] + rejected. | Evaluated in ConfigService._parse_import; state changes may affect later calls. | rejected |
| 372 | return parsed, ok, rejected | Return | Exits with (parsed, ok, rejected). | Control and any result return to the caller. | Caller |
| 373 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 374 | def import_preview(self, body: ConfigImportRequest) -&gt; ConfigImportPreview: | Function definition | Binds import_preview with arguments self, body: ConfigImportRequest . | Defines the callable during module or class initialization; body runs on invocation. | import_preview |
| 375 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 376 | parsed, ok, rejected = self._parse_import(body.content) | Assignment / annotation | Updates (parsed, ok, rejected) from self._parse_import(body.content). | Evaluated in ConfigService.import_preview; state changes may affect later calls. | (parsed, ok, rejected) |
| 377 | changes, unchanged = [], [] | Assignment / annotation | Updates (changes, unchanged) from ([], []). | Evaluated in ConfigService.import_preview; state changes may affect later calls. | (changes, unchanged) |
| 378 | for key, value in ok.items(): | Iteration | Binds (key, value) for members of ok.items(). | Repeats the enclosed operations in ConfigService.import_preview. | Loop body |
| 379 | spec = self._specs[key] | Assignment / annotation | Updates spec from self._specs[key]. | Evaluated in ConfigService.import_preview; state changes may affect later calls. | spec |
| 380 | current = self._configured.get(key, self._resolve(spec, self._configured)[0]) | Assignment / annotation | Updates current from self._configured.get(key, self._resolve(spec, self._configured)[0]). | Evaluated in ConfigService.import_preview; state changes may affect later calls. | current |
| 381 | if current == value: | Conditional | Checks current == value. | Only the matching branch executes in ConfigService.import_preview. | Branch body |
| 382 | unchanged.append(key) | Function or method call | Applies unchanged.append to key. | Runs when ConfigService.import_preview reaches the expression. | unchanged.append |
| 383 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in ConfigService.import_preview; effects depend on adjacent lines. | Enclosing construct |
| 384 | changes.append(ImportChange(key=key, current=current, new=value, restart_required=spec.restart_required, | Function or method call | Applies changes.append to ImportChange(key=key, current=current, new=value, restart_required=spec.restart_required, environment_overridden=self._env_set(spec)). | Runs when ConfigService.import_preview reaches the expression. | changes.append |
| 385 | environment_overridden=self._env_set(spec))) | Function or method call | Applies self._env_set to spec. | Runs when ConfigService.import_preview reaches the expression. | self._env_set |
| 386 | return ConfigImportPreview(schema_version=parsed.schema_version, migrated_from=parsed.migrated_from, changes=changes, | Return | Exits with ConfigImportPreview(schema_version=parsed.schema_version, migrated_from=parsed.migrated_from, changes=changes, unchanged=unchanged, rejected=rej…. | Control and any result return to the caller. | Caller |
| 387 | unchanged=unchanged, rejected=rejected, can_apply=not rejected) | Statement / continuation | Contributes unchanged=unchanged, rejected=rejected, can_apply=not rejected) to the surrounding expression, declaration or configuration. | Interpreted in ConfigService.import_preview; effects depend on adjacent lines. | Enclosing construct |
| 388 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 389 | def import_apply(self, body: ConfigImportApply) -&gt; ConfigChangeResult: | Function definition | Binds import_apply with arguments self, body: ConfigImportApply . | Defines the callable during module or class initialization; body runs on invocation. | import_apply |
| 390 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 391 | self._require_revision(body.expected_revision) | Function or method call | Applies self._require_revision to body.expected_revision. | Runs when ConfigService.import_apply reaches the expression. | self._require_revision |
| 392 | _, ok, rejected = self._parse_import(body.content) | Assignment / annotation | Updates (_, ok, rejected) from self._parse_import(body.content). | Evaluated in ConfigService.import_apply; state changes may affect later calls. | (_, ok, rejected) |
| 393 | if rejected: | Conditional | Checks rejected. | Only the matching branch executes in ConfigService.import_apply. | Branch body |
| 394 | raise ApiProblem(ErrorCode.INVALID_REQUEST, "Import refused: it contains values that cannot be imported; nothing was applied", | Exception | Raises ApiProblem(ErrorCode.INVALID_REQUEST, 'Import refused: it contains values that cannot be imported; nothing was applied', details={'rejected': [r…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 395 | details={"rejected": [r.model_dump() for r in rejected]}) | Function or method call | Applies r.model_dump to the configured arguments. | Runs when ConfigService.import_apply reaches the expression. | r.model_dump |
| 396 | changed = {k: v for k, v in ok.items() if self._configured.get(k) != v} | Assignment / annotation | Updates changed from {k: v for k, v in ok.items() if self._configured.get(k) != v}. | Evaluated in ConfigService.import_apply; state changes may affect later calls. | changed |
| 397 | return self._commit({**self._configured, **ok}, changed, body.expected_revision, "configuration imported") | Return | Exits with self._commit({**self._configured, **ok}, changed, body.expected_revision, 'configuration imported'). | Control and any result return to the caller. | Caller |
| 398 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 399 | def rollback(self, body: ConfigRollback) -&gt; ConfigChangeResult: | Function definition | Binds rollback with arguments self, body: ConfigRollback . | Defines the callable during module or class initialization; body runs on invocation. | rollback |
| 400 | """Restore the previous persisted file's values (validated like an import).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 401 | backup = getattr(self._store, "backup", None) | Assignment / annotation | Updates backup from getattr(self._store, 'backup', None). | Evaluated in ConfigService.rollback; state changes may affect later calls. | backup |
| 402 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 403 | self._require_revision(body.expected_revision) | Function or method call | Applies self._require_revision to body.expected_revision. | Runs when ConfigService.rollback reaches the expression. | self._require_revision |
| 404 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in ConfigService.rollback; effects depend on adjacent lines. | Enclosing construct |
| 405 | previous = backup() if backup is not None else None | Assignment / annotation | Updates previous from backup() if backup is not None else None. | Evaluated in ConfigService.rollback; state changes may affect later calls. | previous |
| 406 | except ConfigDocumentError as exc: | Statement / continuation | Contributes except ConfigDocumentError as exc: to the surrounding expression, declaration or configuration. | Interpreted in ConfigService.rollback; effects depend on adjacent lines. | Enclosing construct |
| 407 | raise ApiProblem(ErrorCode.INVALID_REQUEST, f"The previous configuration is not readable: {exc}") from exc | Exception | Raises ApiProblem(ErrorCode.INVALID_REQUEST, f'The previous configuration is not readable: {exc}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 408 | if previous is None: | Conditional | Checks previous is None. | Only the matching branch executes in ConfigService.rollback. | Branch body |
| 409 | raise ApiProblem(ErrorCode.NOT_FOUND, "There is no previous configuration to roll back to") | Exception | Raises ApiProblem(ErrorCode.NOT_FOUND, 'There is no previous configuration to roll back to'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 410 | ok, rejected = self.check(previous.values, {}, for_storage=True) | Assignment / annotation | Updates (ok, rejected) from self.check(previous.values, {}, for_storage=True). | Evaluated in ConfigService.rollback; state changes may affect later calls. | (ok, rejected) |
| 411 | if rejected or previous.rejected: | Conditional | Checks rejected or previous.rejected. | Only the matching branch executes in ConfigService.rollback. | Branch body |
| 412 | raise ApiProblem(ErrorCode.INVALID_REQUEST, "The previous configuration is not valid; nothing was applied", | Exception | Raises ApiProblem(ErrorCode.INVALID_REQUEST, 'The previous configuration is not valid; nothing was applied', details={'rejected': [r.model_dump() for r…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 413 | details={"rejected": [r.model_dump() for r in rejected]}) | Function or method call | Applies r.model_dump to the configured arguments. | Runs when ConfigService.rollback reaches the expression. | r.model_dump |
| 414 | session = {k: v for k, v in self._configured.items() if not persistable(self._specs[k])} | Assignment / annotation | Updates session from {k: v for k, v in self._configured.items() if not persistable(self._specs[k])}. | Evaluated in ConfigService.rollback; state changes may affect later calls. | session |
| 415 | changed = {k: v for k, v in ok.items() if self._configured.get(k) != v} | Assignment / annotation | Updates changed from {k: v for k, v in ok.items() if self._configured.get(k) != v}. | Evaluated in ConfigService.rollback; state changes may affect later calls. | changed |
| 416 | changed.update({k: self._resolve(self._specs[k], {})[0] for k in self._configured if k not in ok and persistable(self._specs[k])}) | Function or method call | Applies changed.update to {k: self._resolve(self._specs[k], {})[0] for k in self._configured if k not in ok and persistable(self._specs[k])}. | Runs when ConfigService.rollback reaches the expression. | changed.update |
| 417 | return self._commit({**session, **ok}, changed, body.expected_revision, f"configuration rolled back to revision {previous.revision}") | Return | Exits with self._commit({**session, **ok}, changed, body.expected_revision, f'configuration rolled back to revision {previous.revision}'). | Control and any result return to the caller. | Caller |

<a id="f-5bbb15d6c65fbe"></a>

#### 10.344 Booster_T2/dashboard/backend/app/services/container.py

- Package and format — · python · dashboard Python service. 199 lines.
- Role Wires settings, the robot registry and the attached robot's paths for one app..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/config/persistence.py](part_035.md#f-64e6a33bdae023), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/robots/identity.py](part_039.md#f-89fd41027f1ac1), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/services/ai_planner.py](#f-f1a18a96cb4c41), [Booster_T2/dashboard/backend/app/services/config_service.py](#f-21f8990901bad7), [Booster_T2/dashboard/backend/app/services/faces_service.py](#f-b0fda48646630d), [Booster_T2/dashboard/backend/app/services/health_service.py](#f-9069ac61d04c86), [Booster_T2/dashboard/backend/app/services/host_stats.py](#f-5f28f4e9287103), [Booster_T2/dashboard/backend/app/services/log_service.py](#f-afb0771dfa2198), [Booster_T2/dashboard/backend/app/services/manipulation_service.py](#f-239bf91edc95b3), [Booster_T2/dashboard/backend/app/services/mapping_runtime.py](part_042.md#f-2440b3d56f8622), [Booster_T2/dashboard/backend/app/services/motion_requests.py](part_042.md#f-09e0493dae1dcc), [Booster_T2/dashboard/backend/app/services/navigation_service.py](part_042.md#f-9d557791aeca0c), [Booster_T2/dashboard/backend/app/services/perception_runtime.py](part_042.md#f-0460ab3b35e176), [Booster_T2/dashboard/backend/app/services/perception_service.py](part_042.md#f-1c413fc1cf3b54), [Booster_T2/dashboard/backend/app/services/physical_policy.py](part_042.md#f-a83ed31c73b38e), [Booster_T2/dashboard/backend/app/services/replay_service.py](part_042.md#f-aca5706c684730), [Booster_T2/dashboard/backend/app/services/robot_scope.py](part_042.md#f-d3f2db56d45a43), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/dashboard/backend/app/services/safety_service.py](part_043.md#f-d24116d4f0fe2a), [Booster_T2/dashboard/backend/app/services/sensor_service.py](part_043.md#f-f7dfd55466d734), [Booster_T2/dashboard/backend/app/services/task_service.py](part_043.md#f-2e6445915adb0f), [Booster_T2/dashboard/backend/app/services/telemetry_hub.py](part_043.md#f-6c8306be2be8bc), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](part_002.md#f-a4a34ea45a117d).
- Referenced by [Booster_T2/dashboard/backend/app/api/ai.py](part_035.md#f-d3f68ac7172edc), [Booster_T2/dashboard/backend/app/api/config.py](part_035.md#f-a7c0d68f6a4d1c), [Booster_T2/dashboard/backend/app/api/deps.py](part_035.md#f-e81d3780576c3a), [Booster_T2/dashboard/backend/app/api/faces.py](part_035.md#f-66fdd3a4e85c36), [Booster_T2/dashboard/backend/app/api/health.py](part_035.md#f-52b789ed316865), [Booster_T2/dashboard/backend/app/api/logs.py](part_035.md#f-b520422061b48a), [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/api/replay.py](part_035.md#f-2aeead6cb51603), [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/api/teleop.py](part_035.md#f-0d81e68e754ebd), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/websocket/telemetry.py](part_043.md#f-fadf506236a631), [Booster_T2/dashboard/backend/tests/test_dual_robot_mock.py](part_046.md#f-2204ad9ee78e70).
- Definitions Services L50, build_services L103, uptime_s L99, co_hosted_telemetry L162.

**Original source with line numbers**

```python
    1  """Wires settings, the robot registry and the attached robot's paths for one app.
    2  
    3  Robot-neutral (Stages 07–10): the container builds the registry and the
    4  runtime manager, has the manager load one robot's runtime (the process
    5  runtime owner, Stage 10 policy), and wires the common services (logs, hub,
    6  robot lookup) to the paths it returns. It imports no robot package and
    7  constructs no robot object; which classes implement the paths is the
    8  adapter's business.
    9  """
   10  
   11  from __future__ import annotations
   12  
   13  import time
   14  from dataclasses import dataclass, field
   15  from typing import Any, Optional
   16  
   17  from app.config.settings import Settings
   18  from app.models.robots import RobotId
   19  from app.robots.identity import RobotIdentityError, source_robot_id
   20  from app.robots.paths import AdapterAttachError, MotionPath, RuntimeUnavailable, TelemetryPath, TeleopPath
   21  from app.robots.registry import RobotRegistry
   22  from app.services.health_service import HealthService
   23  from app.services.log_service import LogService
   24  import os
   25  
   26  from app.services.ai_planner import MockPlanner
   27  from pathlib import Path
   28  
   29  from app.config.persistence import FileConfigStore
   30  from app.services.config_service import ConfigService, MemoryConfigStore, apply_startup, collect_specs, load_persisted
   31  from app.services.manipulation_service import ManipulationService
   32  from app.services.motion_requests import MotionRequests
   33  from app.services.physical_policy import BOOSTER_SDK_POLICY, PRODUCTION_POLICY, PhysicalExecutionPolicy, PhysicalExecutionService
   34  from app.services.navigation_service import NavigationService
   35  from app.services.faces_service import FacesService
   36  from app.services.host_stats import HostStats
   37  from app.services.mapping_runtime import MappingConfig, MappingRuntime
   38  from app.services.perception_runtime import PerceptionRuntime, RuntimeConfig
   39  from app.services.perception_service import PerceptionService
   40  from app.services.replay_service import ReplayService
   41  from app.services.robot_scope import RobotScope
   42  from app.services.safety_service import SafetyService
   43  from app.services.sensor_service import SensorService
   44  from app.services.runtime_manager import RobotRuntimeManager
   45  from app.services.task_service import TaskService
   46  from app.services.telemetry_hub import TelemetryHub
   47  
   48  
   49  @dataclass
   50  class Services:
   51      settings: Settings
   52      logs: LogService
   53      # The robot registry (one per app): robot lookup and the active robot.
   54      registry: RobotRegistry
   55      # robot_id -> adapter -> availability -> the robot's own path.
   56      robots: RobotScope
   57      # Every motion read and request (Stage 16): robot-scoped, through `robots`.
   58      motion_requests: MotionRequests
   59      # The physical execution policy gate (Stage 22).
   60      physical: PhysicalExecutionService
   61      # Robot-neutral sensor snapshots (Stage 23), through `robots`.
   62      sensors: SensorService
   63      # Robot-neutral safety status (Stage 24): observation and policy presentation only.
   64      safety: SafetyService
   65      # Robot-neutral perception outputs (Stage 25): display only, no perception stack.
   66      perception: PerceptionService
   67      # The dashboard's own perception functions (Perception page): only those switched on run, in a worker process.
   68      perception_runtime: PerceptionRuntime
   69      # Known people of face recognition (Face Recognition tab); the worker saves unknown faces into the same database.
   70      faces: FacesService
   71      # Robot-scoped navigation state and commands (Stage 26), through the guard and physical policy.
   72      navigation: NavigationService
   73      # The dashboard's own RTAB-Map mapping (Navigation page): runs only while the page maps.
   74      mapping: MappingRuntime
   75      # Robot-scoped manipulation state and requests (Stage 27), through the robot's motion path.
   76      manipulation: ManipulationService
   77      # AI task orchestration (Stage 28): plans validated against common catalogs, run through the services above.
   78      tasks: TaskService
   79      # Recorded-session replay (Stage 29): files only, isolated from every live store and command path.
   80      replay: ReplayService
   81      # Robot-neutral configuration schema and validated changes (Stage 31).
   82      config: ConfigService
   83      # Robot whose runtime this backend attached (legacy routes serve it).
   84      feed_robot_id: RobotId
   85      # Owner of every runtime lifecycle and of selection switching (Stage 10);
   86      # the app lifespan starts and stops the owned runtime through it.
   87      runtime_manager: RobotRuntimeManager
   88      # Robot-neutral health built on the manager (Stage 11).
   89      health: HealthService
   90      # Paths the hub streams. Routes reach robot paths only through `robots`.
   91      status: TelemetryPath
   92      teleop: Optional[TeleopPath]
   93      motions: Optional[MotionPath]
   94      hub: TelemetryHub
   95      # Backend process start (monotonic), for /api/health uptime.
   96      started: float = field(default_factory=time.monotonic)
   97  
   98      @property
   99      def uptime_s(self) -> float:
  100          return time.monotonic() - self.started
  101  
  102  
  103  def build_services(
  104      settings: Settings,
  105      feed: Any = None,
  106      registry: RobotRegistry | None = None,
  107      physical_policy: Optional[PhysicalExecutionPolicy] = None,
  108  ) -> Services:
  109      """Build one app's services and attach exactly one robot.
  110  
  111      ``feed`` injects a data source (tests); it must declare its robot
  112      (``robot_id``), and that robot's adapter attaches it. Otherwise the
  113      registry's default robot attaches its own runtime.
  114      """
  115      registry = registry if registry is not None else RobotRegistry()
  116      # Stage 32: persisted configuration (the dashboard's own data directory, never a robot project),
  117      # applied before anything reads the settings; environment variables keep precedence.
  118      specs = collect_specs(registry)
  119      store = (FileConfigStore(Path(settings.data_dir) / "config", tuple(Path(d.workspace) for d in registry.list()))
  120               if settings.data_dir else MemoryConfigStore())
  121      persisted, config_issues = load_persisted(store, specs, settings)
  122      settings, startup_keys = apply_startup(settings, specs, persisted, os.environ)
  123      logs = LogService(settings.log_buffer_size)
  124      attached_id = source_robot_id(feed, "injected feed") if feed is not None else registry.default_robot_id
  125      owner = registry.adapter(attached_id)
  126      if owner is None:
  127          raise RobotIdentityError(f"no adapter registered for {attached_id}")
  128      # ROS Booster SDK runtime enables its own policy; mock/unconfigured feeds retain denial.
  129      policy = physical_policy or PRODUCTION_POLICY
  130      if physical_policy is None and not settings.mock_mode and (feed is None or hasattr(feed, "motion_rpc")):
  131          # The user's ROS launcher enables the Booster SDK action path only.
  132          # Unitree remains governed by its existing acceptance policy.
  133          policy = BOOSTER_SDK_POLICY
  134      manager = RobotRuntimeManager(registry, settings, logs, policy)
  135      # The manager hands itself to the adapter as the command guard's
  136      # active-robot source, so commands also pass its lifecycle check.
  137      paths = manager.load(owner.robot_id, feed=feed)
  138      if paths.telemetry is None or paths.runtime is None:
  139          raise RobotIdentityError(f"{owner.descriptor.name} attached without a telemetry path and runtime")
  140      # Dual-robot mock mode: other robots' simulated runtimes beside the mock owner (the manager
  141      # refuses anything else; a refusal is recorded and reported by health, never fatal).
  142      for other in registry.adapters():
  143          if other.robot_id != owner.robot_id and other.simulated_runtime(settings):
  144              try:
  145                  manager.load(other.robot_id)
  146              except (RuntimeUnavailable, AdapterAttachError):
  147                  pass
  148      scope = RobotScope(registry)
  149      health = HealthService(registry, manager)
  150      motion_requests = MotionRequests(scope, manager.physical)
  151      perception = PerceptionService(scope)
  152      runtime_config = RuntimeConfig.from_environment(settings.data_dir)
  153      faces = FacesService(runtime_config.faces_db, runtime_config.faces_dir, logs)
  154      perception_runtime = PerceptionRuntime(registry, scope, logs, runtime_config, people=faces.count)
  155      # Compute on the Sensors page: the dashboard computer's load (robots do not report their own).
  156      sensors = SensorService(scope, HostStats(perception_cpu=perception_runtime.worker_cpu_percent) if settings.host_stats else None)
  157      navigation = NavigationService(scope, manager, manager.physical, logs)
  158      mapping = MappingRuntime(registry, scope, logs, MappingConfig.from_settings(settings))
  159      manipulation = ManipulationService(scope, motion_requests, perception, logs)
  160      config = ConfigService(settings, registry, health, motion_requests, store, os.environ, logs, specs=specs,
  161                             startup_persisted=startup_keys, issues=config_issues, initial_values=persisted)
  162      def co_hosted_telemetry() -> list[TelemetryPath]:
  163          found = []
  164          for rid in manager.hosted_robot_ids:
  165              telemetry = registry.adapter(rid).paths.telemetry if rid != owner.robot_id else None
  166              if telemetry is not None:
  167                  found.append(telemetry)
  168          return found
  169  
  170      # The live stream follows the selected robot when it has a telemetry path here.
  171      hub = TelemetryHub(paths.telemetry, paths.teleop, logs, settings.telemetry_hz,
  172                         others=co_hosted_telemetry, active=lambda: registry.active().id)
  173      config.on_change("dashboard.telemetry_hz", hub.set_rate)
  174      return Services(
  175          settings=settings,
  176          logs=logs,
  177          registry=registry,
  178          robots=scope,
  179          motion_requests=motion_requests,
  180          physical=manager.physical,
  181          sensors=sensors,
  182          safety=SafetyService(scope, manager, health, manager.physical),
  183          perception=perception,
  184          perception_runtime=perception_runtime,
  185          faces=faces,
  186          navigation=navigation,
  187          mapping=mapping,
  188          manipulation=manipulation,
  189          replay=ReplayService(registry, settings.data_dir, logs),
  190          tasks=TaskService(scope, health, sensors, perception, navigation, manipulation, motion_requests, MockPlanner(), logs=logs),
  191          feed_robot_id=owner.robot_id,
  192          runtime_manager=manager,
  193          health=health,
  194          status=paths.telemetry,
  195          teleop=paths.teleop,
  196          motions=paths.motions,
  197          hub=hub,
  198          config=config,
  199      )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Wires settings, the robot registry and the attached robot's paths for one app. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Robot-neutral (Stages 07–10): the container builds the registry and the | Statement / continuation | Contributes Robot-neutral (Stages 07–10): the container builds the registry and the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | runtime manager, has the manager load one robot's runtime (the process | Statement / continuation | Contributes runtime manager, has the manager load one robot's runtime (the process to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | runtime owner, Stage 10 policy), and wires the common services (logs, hub, | Statement / continuation | Contributes runtime owner, Stage 10 policy), and wires the common services (logs, hub, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | robot lookup) to the paths it returns. It imports no robot package and | Statement / continuation | Contributes robot lookup) to the paths it returns. It imports no robot package and to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | constructs no robot object; which classes implement the paths is the | Statement / continuation | Contributes constructs no robot object; which classes implement the paths is the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | adapter's business. | Statement / continuation | Contributes adapter's business. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from dataclasses import dataclass, field | Python import | from dataclasses import dataclass, field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.models.robots import RobotId | Python import | from app.models.robots import RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.robots.identity import RobotIdentityError, source_robot_id | Python import | from app.robots.identity import RobotIdentityError, source_robot_id | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from app.robots.paths import AdapterAttachError, MotionPath, RuntimeUnavailable, TelemetryPath, TeleopPath | Python import | from app.robots.paths import AdapterAttachError, MotionPath, RuntimeUnavailable, TelemetryPath, TeleopPath | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.services.health_service import HealthService | Python import | from app.services.health_service import HealthService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | from app.services.ai_planner import MockPlanner | Python import | from app.services.ai_planner import MockPlanner | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | from app.config.persistence import FileConfigStore | Python import | from app.config.persistence import FileConfigStore | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from app.services.config_service import ConfigService, MemoryConfigStore, apply_startup, collect_specs, load_persisted | Python import | from app.services.config_service import ConfigService, MemoryConfigStore, apply_startup, collect_specs, load_persisted | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from app.services.manipulation_service import ManipulationService | Python import | from app.services.manipulation_service import ManipulationService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from app.services.motion_requests import MotionRequests | Python import | from app.services.motion_requests import MotionRequests | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | from app.services.physical_policy import BOOSTER_SDK_POLICY, PRODUCTION_POLICY, PhysicalExecutionPolicy, PhysicalExecutionService | Python import | from app.services.physical_policy import BOOSTER_SDK_POLICY, PRODUCTION_POLICY, PhysicalExecutionPolicy, PhysicalExecutionService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 | from app.services.navigation_service import NavigationService | Python import | from app.services.navigation_service import NavigationService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 | from app.services.faces_service import FacesService | Python import | from app.services.faces_service import FacesService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 36 | from app.services.host_stats import HostStats | Python import | from app.services.host_stats import HostStats | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 37 | from app.services.mapping_runtime import MappingConfig, MappingRuntime | Python import | from app.services.mapping_runtime import MappingConfig, MappingRuntime | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 38 | from app.services.perception_runtime import PerceptionRuntime, RuntimeConfig | Python import | from app.services.perception_runtime import PerceptionRuntime, RuntimeConfig | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 39 | from app.services.perception_service import PerceptionService | Python import | from app.services.perception_service import PerceptionService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 40 | from app.services.replay_service import ReplayService | Python import | from app.services.replay_service import ReplayService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 41 | from app.services.robot_scope import RobotScope | Python import | from app.services.robot_scope import RobotScope | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 42 | from app.services.safety_service import SafetyService | Python import | from app.services.safety_service import SafetyService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 43 | from app.services.sensor_service import SensorService | Python import | from app.services.sensor_service import SensorService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 44 | from app.services.runtime_manager import RobotRuntimeManager | Python import | from app.services.runtime_manager import RobotRuntimeManager | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 45 | from app.services.task_service import TaskService | Python import | from app.services.task_service import TaskService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 46 | from app.services.telemetry_hub import TelemetryHub | Python import | from app.services.telemetry_hub import TelemetryHub | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | @dataclass | Statement / continuation | Contributes @dataclass to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | class Services: | Class definition | Binds Services with bases object. | Class body is evaluated when the definition is reached. | Services |
| 51 | settings: Settings | Assignment / annotation | Updates settings from (annotation only). | Evaluated in Services; state changes may affect later calls. | settings |
| 52 | logs: LogService | Assignment / annotation | Updates logs from (annotation only). | Evaluated in Services; state changes may affect later calls. | logs |
| 53 | # The robot registry (one per app): robot lookup and the active robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 54 | registry: RobotRegistry | Assignment / annotation | Updates registry from (annotation only). | Evaluated in Services; state changes may affect later calls. | registry |
| 55 | # robot_id -&gt; adapter -&gt; availability -&gt; the robot's own path. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 56 | robots: RobotScope | Assignment / annotation | Updates robots from (annotation only). | Evaluated in Services; state changes may affect later calls. | robots |
| 57 | # Every motion read and request (Stage 16): robot-scoped, through `robots`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | motion_requests: MotionRequests | Assignment / annotation | Updates motion_requests from (annotation only). | Evaluated in Services; state changes may affect later calls. | motion_requests |
| 59 | # The physical execution policy gate (Stage 22). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | physical: PhysicalExecutionService | Assignment / annotation | Updates physical from (annotation only). | Evaluated in Services; state changes may affect later calls. | physical |
| 61 | # Robot-neutral sensor snapshots (Stage 23), through `robots`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 62 | sensors: SensorService | Assignment / annotation | Updates sensors from (annotation only). | Evaluated in Services; state changes may affect later calls. | sensors |
| 63 | # Robot-neutral safety status (Stage 24): observation and policy presentation only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 64 | safety: SafetyService | Assignment / annotation | Updates safety from (annotation only). | Evaluated in Services; state changes may affect later calls. | safety |
| 65 | # Robot-neutral perception outputs (Stage 25): display only, no perception stack. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 | perception: PerceptionService | Assignment / annotation | Updates perception from (annotation only). | Evaluated in Services; state changes may affect later calls. | perception |
| 67 | # The dashboard's own perception functions (Perception page): only those switched on run, in a worker process. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 68 | perception_runtime: PerceptionRuntime | Assignment / annotation | Updates perception_runtime from (annotation only). | Evaluated in Services; state changes may affect later calls. | perception_runtime |
| 69 | # Known people of face recognition (Face Recognition tab); the worker saves unknown faces into the same database. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 70 | faces: FacesService | Assignment / annotation | Updates faces from (annotation only). | Evaluated in Services; state changes may affect later calls. | faces |
| 71 | # Robot-scoped navigation state and commands (Stage 26), through the guard and physical policy. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 | navigation: NavigationService | Assignment / annotation | Updates navigation from (annotation only). | Evaluated in Services; state changes may affect later calls. | navigation |
| 73 | # The dashboard's own RTAB-Map mapping (Navigation page): runs only while the page maps. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 | mapping: MappingRuntime | Assignment / annotation | Updates mapping from (annotation only). | Evaluated in Services; state changes may affect later calls. | mapping |
| 75 | # Robot-scoped manipulation state and requests (Stage 27), through the robot's motion path. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | manipulation: ManipulationService | Assignment / annotation | Updates manipulation from (annotation only). | Evaluated in Services; state changes may affect later calls. | manipulation |
| 77 | # AI task orchestration (Stage 28): plans validated against common catalogs, run through the services above. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 78 | tasks: TaskService | Assignment / annotation | Updates tasks from (annotation only). | Evaluated in Services; state changes may affect later calls. | tasks |
| 79 | # Recorded-session replay (Stage 29): files only, isolated from every live store and command path. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 80 | replay: ReplayService | Assignment / annotation | Updates replay from (annotation only). | Evaluated in Services; state changes may affect later calls. | replay |
| 81 | # Robot-neutral configuration schema and validated changes (Stage 31). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 | config: ConfigService | Assignment / annotation | Updates config from (annotation only). | Evaluated in Services; state changes may affect later calls. | config |
| 83 | # Robot whose runtime this backend attached (legacy routes serve it). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 84 | feed_robot_id: RobotId | Assignment / annotation | Updates feed_robot_id from (annotation only). | Evaluated in Services; state changes may affect later calls. | feed_robot_id |
| 85 | # Owner of every runtime lifecycle and of selection switching (Stage 10); | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 86 | # the app lifespan starts and stops the owned runtime through it. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 87 | runtime_manager: RobotRuntimeManager | Assignment / annotation | Updates runtime_manager from (annotation only). | Evaluated in Services; state changes may affect later calls. | runtime_manager |
| 88 | # Robot-neutral health built on the manager (Stage 11). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 89 | health: HealthService | Assignment / annotation | Updates health from (annotation only). | Evaluated in Services; state changes may affect later calls. | health |
| 90 | # Paths the hub streams. Routes reach robot paths only through `robots`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 91 | status: TelemetryPath | Assignment / annotation | Updates status from (annotation only). | Evaluated in Services; state changes may affect later calls. | status |
| 92 | teleop: Optional[TeleopPath] | Assignment / annotation | Updates teleop from (annotation only). | Evaluated in Services; state changes may affect later calls. | teleop |
| 93 | motions: Optional[MotionPath] | Assignment / annotation | Updates motions from (annotation only). | Evaluated in Services; state changes may affect later calls. | motions |
| 94 | hub: TelemetryHub | Assignment / annotation | Updates hub from (annotation only). | Evaluated in Services; state changes may affect later calls. | hub |
| 95 | # Backend process start (monotonic), for /api/health uptime. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 96 | started: float = field(default_factory=time.monotonic) | Assignment / annotation | Updates started from field(default_factory=time.monotonic). | Evaluated in Services; state changes may affect later calls. | started |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in Services; effects depend on adjacent lines. | Enclosing construct |
| 99 | def uptime_s(self) -&gt; float: | Function definition | Binds uptime_s with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | uptime_s |
| 100 | return time.monotonic() - self.started | Return | Exits with time.monotonic() - self.started. | Control and any result return to the caller. | Caller |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | def build_services( | Function definition | Binds build_services with arguments settings: Settings, feed: Any=None, registry: RobotRegistry \| None=None, physical_policy: Optional[PhysicalExecutionPolicy]=None . | Defines the callable during module or class initialization; body runs on invocation. | build_services |
| 104 | settings: Settings, | Statement / continuation | Contributes settings: Settings, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 105 | feed: Any = None, | Statement / continuation | Contributes feed: Any = None, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 106 | registry: RobotRegistry \| None = None, | Statement / continuation | Contributes registry: RobotRegistry \| None = None, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 107 | physical_policy: Optional[PhysicalExecutionPolicy] = None, | Statement / continuation | Contributes physical_policy: Optional[PhysicalExecutionPolicy] = None, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 108 | ) -&gt; Services: | Statement / continuation | Contributes ) -&gt; Services: to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 109 | """Build one app's services and attach exactly one robot. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | ``feed`` injects a data source (tests); it must declare its robot | Statement / continuation | Contributes ``feed`` injects a data source (tests); it must declare its robot to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 112 | (``robot_id``), and that robot's adapter attaches it. Otherwise the | Statement / continuation | Contributes (``robot_id``), and that robot's adapter attaches it. Otherwise the to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 113 | registry's default robot attaches its own runtime. | Statement / continuation | Contributes registry's default robot attaches its own runtime. to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 114 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 115 | registry = registry if registry is not None else RobotRegistry() | Assignment / annotation | Updates registry from registry if registry is not None else RobotRegistry(). | Evaluated in build_services; state changes may affect later calls. | registry |
| 116 | # Stage 32: persisted configuration (the dashboard's own data directory, never a robot project), | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 117 | # applied before anything reads the settings; environment variables keep precedence. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 118 | specs = collect_specs(registry) | Assignment / annotation | Updates specs from collect_specs(registry). | Evaluated in build_services; state changes may affect later calls. | specs |
| 119 | store = (FileConfigStore(Path(settings.data_dir) / "config", tuple(Path(d.workspace) for d in registry.list())) | Assignment / annotation | Updates store from FileConfigStore(Path(settings.data_dir) / 'config', tuple((Path(d.workspace) for d in registry.list()))) if settings.data_dir else MemoryConfigStore(). | Evaluated in build_services; state changes may affect later calls. | store |
| 120 | if settings.data_dir else MemoryConfigStore()) | Function or method call | Applies MemoryConfigStore to the configured arguments. | Runs when build_services reaches the expression. | MemoryConfigStore |
| 121 | persisted, config_issues = load_persisted(store, specs, settings) | Assignment / annotation | Updates (persisted, config_issues) from load_persisted(store, specs, settings). | Evaluated in build_services; state changes may affect later calls. | (persisted, config_issues) |
| 122 | settings, startup_keys = apply_startup(settings, specs, persisted, os.environ) | Assignment / annotation | Updates (settings, startup_keys) from apply_startup(settings, specs, persisted, os.environ). | Evaluated in build_services; state changes may affect later calls. | (settings, startup_keys) |
| 123 | logs = LogService(settings.log_buffer_size) | Assignment / annotation | Updates logs from LogService(settings.log_buffer_size). | Evaluated in build_services; state changes may affect later calls. | logs |
| 124 | attached_id = source_robot_id(feed, "injected feed") if feed is not None else registry.default_robot_id | Assignment / annotation | Updates attached_id from source_robot_id(feed, 'injected feed') if feed is not None else registry.default_robot_id. | Evaluated in build_services; state changes may affect later calls. | attached_id |
| 125 | owner = registry.adapter(attached_id) | Assignment / annotation | Updates owner from registry.adapter(attached_id). | Evaluated in build_services; state changes may affect later calls. | owner |
| 126 | if owner is None: | Conditional | Checks owner is None. | Only the matching branch executes in build_services. | Branch body |
| 127 | raise RobotIdentityError(f"no adapter registered for {attached_id}") | Exception | Raises RobotIdentityError(f'no adapter registered for {attached_id}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 128 | # ROS Booster SDK runtime enables its own policy; mock/unconfigured feeds retain denial. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 129 | policy = physical_policy or PRODUCTION_POLICY | Assignment / annotation | Updates policy from physical_policy or PRODUCTION_POLICY. | Evaluated in build_services; state changes may affect later calls. | policy |
| 130 | if physical_policy is None and not settings.mock_mode and (feed is None or hasattr(feed, "motion_rpc")): | Conditional | Checks physical_policy is None and (not settings.mock_mode) and (feed is None or hasattr(feed, 'motion_rpc')). | Only the matching branch executes in build_services. | Branch body |
| 131 | # The user's ROS launcher enables the Booster SDK action path only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 132 | # Unitree remains governed by its existing acceptance policy. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 133 | policy = BOOSTER_SDK_POLICY | Assignment / annotation | Updates policy from BOOSTER_SDK_POLICY. | Evaluated in build_services; state changes may affect later calls. | policy |
| 134 | manager = RobotRuntimeManager(registry, settings, logs, policy) | Assignment / annotation | Updates manager from RobotRuntimeManager(registry, settings, logs, policy). | Evaluated in build_services; state changes may affect later calls. | manager |
| 135 | # The manager hands itself to the adapter as the command guard's | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 136 | # active-robot source, so commands also pass its lifecycle check. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 137 | paths = manager.load(owner.robot_id, feed=feed) | Assignment / annotation | Updates paths from manager.load(owner.robot_id, feed=feed). | Evaluated in build_services; state changes may affect later calls. | paths |
| 138 | if paths.telemetry is None or paths.runtime is None: | Conditional | Checks paths.telemetry is None or paths.runtime is None. | Only the matching branch executes in build_services. | Branch body |
| 139 | raise RobotIdentityError(f"{owner.descriptor.name} attached without a telemetry path and runtime") | Exception | Raises RobotIdentityError(f'{owner.descriptor.name} attached without a telemetry path and runtime'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 140 | # Dual-robot mock mode: other robots' simulated runtimes beside the mock owner (the manager | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 141 | # refuses anything else; a refusal is recorded and reported by health, never fatal). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 142 | for other in registry.adapters(): | Iteration | Binds other for members of registry.adapters(). | Repeats the enclosed operations in build_services. | Loop body |
| 143 | if other.robot_id != owner.robot_id and other.simulated_runtime(settings): | Conditional | Checks other.robot_id != owner.robot_id and other.simulated_runtime(settings). | Only the matching branch executes in build_services. | Branch body |
| 144 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 145 | manager.load(other.robot_id) | Function or method call | Applies manager.load to other.robot_id. | Runs when build_services reaches the expression. | manager.load |
| 146 | except (RuntimeUnavailable, AdapterAttachError): | Statement / continuation | Contributes except (RuntimeUnavailable, AdapterAttachError): to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 147 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 148 | scope = RobotScope(registry) | Assignment / annotation | Updates scope from RobotScope(registry). | Evaluated in build_services; state changes may affect later calls. | scope |
| 149 | health = HealthService(registry, manager) | Assignment / annotation | Updates health from HealthService(registry, manager). | Evaluated in build_services; state changes may affect later calls. | health |
| 150 | motion_requests = MotionRequests(scope, manager.physical) | Assignment / annotation | Updates motion_requests from MotionRequests(scope, manager.physical). | Evaluated in build_services; state changes may affect later calls. | motion_requests |
| 151 | perception = PerceptionService(scope) | Assignment / annotation | Updates perception from PerceptionService(scope). | Evaluated in build_services; state changes may affect later calls. | perception |
| 152 | runtime_config = RuntimeConfig.from_environment(settings.data_dir) | Assignment / annotation | Updates runtime_config from RuntimeConfig.from_environment(settings.data_dir). | Evaluated in build_services; state changes may affect later calls. | runtime_config |
| 153 | faces = FacesService(runtime_config.faces_db, runtime_config.faces_dir, logs) | Assignment / annotation | Updates faces from FacesService(runtime_config.faces_db, runtime_config.faces_dir, logs). | Evaluated in build_services; state changes may affect later calls. | faces |
| 154 | perception_runtime = PerceptionRuntime(registry, scope, logs, runtime_config, people=faces.count) | Assignment / annotation | Updates perception_runtime from PerceptionRuntime(registry, scope, logs, runtime_config, people=faces.count). | Evaluated in build_services; state changes may affect later calls. | perception_runtime |
| 155 | # Compute on the Sensors page: the dashboard computer's load (robots do not report their own). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 156 | sensors = SensorService(scope, HostStats(perception_cpu=perception_runtime.worker_cpu_percent) if settings.host_stats else None) | Assignment / annotation | Updates sensors from SensorService(scope, HostStats(perception_cpu=perception_runtime.worker_cpu_percent) if settings.host_stats else None). | Evaluated in build_services; state changes may affect later calls. | sensors |
| 157 | navigation = NavigationService(scope, manager, manager.physical, logs) | Assignment / annotation | Updates navigation from NavigationService(scope, manager, manager.physical, logs). | Evaluated in build_services; state changes may affect later calls. | navigation |
| 158 | mapping = MappingRuntime(registry, scope, logs, MappingConfig.from_settings(settings)) | Assignment / annotation | Updates mapping from MappingRuntime(registry, scope, logs, MappingConfig.from_settings(settings)). | Evaluated in build_services; state changes may affect later calls. | mapping |
| 159 | manipulation = ManipulationService(scope, motion_requests, perception, logs) | Assignment / annotation | Updates manipulation from ManipulationService(scope, motion_requests, perception, logs). | Evaluated in build_services; state changes may affect later calls. | manipulation |
| 160 | config = ConfigService(settings, registry, health, motion_requests, store, os.environ, logs, specs=specs, | Assignment / annotation | Updates config from ConfigService(settings, registry, health, motion_requests, store, os.environ, logs, specs=specs, startup_persisted=startup_keys, issues=config_issues, initial_…. | Evaluated in build_services; state changes may affect later calls. | config |
| 161 | startup_persisted=startup_keys, issues=config_issues, initial_values=persisted) | Statement / continuation | Contributes startup_persisted=startup_keys, issues=config_issues, initial_values=persisted) to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 162 | def co_hosted_telemetry() -&gt; list[TelemetryPath]: | Function definition | Binds co_hosted_telemetry with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | co_hosted_telemetry |
| 163 | found = [] | Assignment / annotation | Updates found from []. | Evaluated in build_services.co_hosted_telemetry; state changes may affect later calls. | found |
| 164 | for rid in manager.hosted_robot_ids: | Iteration | Binds rid for members of manager.hosted_robot_ids. | Repeats the enclosed operations in build_services.co_hosted_telemetry. | Loop body |
| 165 | telemetry = registry.adapter(rid).paths.telemetry if rid != owner.robot_id else None | Assignment / annotation | Updates telemetry from registry.adapter(rid).paths.telemetry if rid != owner.robot_id else None. | Evaluated in build_services.co_hosted_telemetry; state changes may affect later calls. | telemetry |
| 166 | if telemetry is not None: | Conditional | Checks telemetry is not None. | Only the matching branch executes in build_services.co_hosted_telemetry. | Branch body |
| 167 | found.append(telemetry) | Function or method call | Applies found.append to telemetry. | Runs when build_services.co_hosted_telemetry reaches the expression. | found.append |
| 168 | return found | Return | Exits with found. | Control and any result return to the caller. | Caller |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | # The live stream follows the selected robot when it has a telemetry path here. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 171 | hub = TelemetryHub(paths.telemetry, paths.teleop, logs, settings.telemetry_hz, | Assignment / annotation | Updates hub from TelemetryHub(paths.telemetry, paths.teleop, logs, settings.telemetry_hz, others=co_hosted_telemetry, active=lambda: registry.active().id). | Evaluated in build_services; state changes may affect later calls. | hub |
| 172 | others=co_hosted_telemetry, active=lambda: registry.active().id) | Function or method call | Applies registry.active to the configured arguments. | Runs when build_services reaches the expression. | registry.active |
| 173 | config.on_change("dashboard.telemetry_hz", hub.set_rate) | Function or method call | Applies config.on_change to 'dashboard.telemetry_hz', hub.set_rate. | Runs when build_services reaches the expression. | config.on_change |
| 174 | return Services( | Return | Exits with Services(settings=settings, logs=logs, registry=registry, robots=scope, motion_requests=motion_requests, physical=manager.physical, sensors=sens…. | Control and any result return to the caller. | Caller |
| 175 | settings=settings, | Statement / continuation | Contributes settings=settings, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 176 | logs=logs, | Statement / continuation | Contributes logs=logs, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 177 | registry=registry, | Statement / continuation | Contributes registry=registry, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 178 | robots=scope, | Statement / continuation | Contributes robots=scope, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 179 | motion_requests=motion_requests, | Statement / continuation | Contributes motion_requests=motion_requests, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 180 | physical=manager.physical, | Statement / continuation | Contributes physical=manager.physical, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 181 | sensors=sensors, | Statement / continuation | Contributes sensors=sensors, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 182 | safety=SafetyService(scope, manager, health, manager.physical), | Function or method call | Applies SafetyService to scope, manager, health, manager.physical. | Runs when build_services reaches the expression. | SafetyService |
| 183 | perception=perception, | Statement / continuation | Contributes perception=perception, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 184 | perception_runtime=perception_runtime, | Statement / continuation | Contributes perception_runtime=perception_runtime, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 185 | faces=faces, | Statement / continuation | Contributes faces=faces, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 186 | navigation=navigation, | Statement / continuation | Contributes navigation=navigation, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 187 | mapping=mapping, | Statement / continuation | Contributes mapping=mapping, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 188 | manipulation=manipulation, | Statement / continuation | Contributes manipulation=manipulation, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 189 | replay=ReplayService(registry, settings.data_dir, logs), | Function or method call | Applies ReplayService to registry, settings.data_dir, logs. | Runs when build_services reaches the expression. | ReplayService |
| 190 | tasks=TaskService(scope, health, sensors, perception, navigation, manipulation, motion_requests, MockPlanner(), logs=logs), | Function or method call | Applies TaskService to scope, health, sensors, perception, navigation, manipulation, motion_requests, MockPlanner(). | Runs when build_services reaches the expression. | TaskService |
| 191 | feed_robot_id=owner.robot_id, | Statement / continuation | Contributes feed_robot_id=owner.robot_id, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 192 | runtime_manager=manager, | Statement / continuation | Contributes runtime_manager=manager, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 193 | health=health, | Statement / continuation | Contributes health=health, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 194 | status=paths.telemetry, | Statement / continuation | Contributes status=paths.telemetry, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 195 | teleop=paths.teleop, | Statement / continuation | Contributes teleop=paths.teleop, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 196 | motions=paths.motions, | Statement / continuation | Contributes motions=paths.motions, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 197 | hub=hub, | Statement / continuation | Contributes hub=hub, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 198 | config=config, | Statement / continuation | Contributes config=config, to the surrounding expression, declaration or configuration. | Interpreted in build_services; effects depend on adjacent lines. | Enclosing construct |
| 199 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-55742bf496bd1c"></a>

#### 10.345 Booster_T2/dashboard/backend/app/services/errors.py

- Package and format — · python · dashboard Python service. 41 lines.
- Role Common API error (Stage 06)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86).
- Referenced by [Booster_T2/dashboard/backend/app/api/errors.py](part_035.md#f-73a6e8251fb8f0), [Booster_T2/dashboard/backend/app/config/persistence.py](part_035.md#f-64e6a33bdae023), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_service.py](part_038.md#f-7eab64a7f8a71c), [Booster_T2/dashboard/backend/app/robots/booster_t2/teleop_service.py](part_039.md#f-bc0c236ff9ecd0), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/services/command_guard.py](#f-54565e7aca8f78), [Booster_T2/dashboard/backend/app/services/config_service.py](#f-21f8990901bad7), [Booster_T2/dashboard/backend/app/services/faces_service.py](#f-b0fda48646630d), [Booster_T2/dashboard/backend/app/services/manipulation_service.py](#f-239bf91edc95b3), [Booster_T2/dashboard/backend/app/services/mapping_runtime.py](part_042.md#f-2440b3d56f8622), [Booster_T2/dashboard/backend/app/services/motion_requests.py](part_042.md#f-09e0493dae1dcc), [Booster_T2/dashboard/backend/app/services/navigation_service.py](part_042.md#f-9d557791aeca0c), [Booster_T2/dashboard/backend/app/services/perception_runtime.py](part_042.md#f-0460ab3b35e176), [Booster_T2/dashboard/backend/app/services/perception_service.py](part_042.md#f-1c413fc1cf3b54), [Booster_T2/dashboard/backend/app/services/physical_policy.py](part_042.md#f-a83ed31c73b38e), [Booster_T2/dashboard/backend/app/services/replay_service.py](part_042.md#f-aca5706c684730), [Booster_T2/dashboard/backend/app/services/robot_scope.py](part_042.md#f-d3f2db56d45a43), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/dashboard/backend/app/services/sensor_service.py](part_043.md#f-f7dfd55466d734), [Booster_T2/dashboard/backend/app/services/task_service.py](part_043.md#f-2e6445915adb0f), [Booster_T2/dashboard/backend/tests/manipulation_fakes.py](part_044.md#f-72081d41a6b7ee), [Booster_T2/dashboard/backend/tests/test_mapping_runtime.py](part_047.md#f-2a3d1defa9b48d), [Booster_T2/dashboard/backend/tests/test_perception_runtime.py](part_047.md#f-324632eb29fb07), [Booster_T2/dashboard/backend/tests/test_physical_policy.py](part_048.md#f-16f789b76a75ef), [Booster_T2/dashboard/backend/tests/test_unitree_motion_path.py](part_049.md#f-1fb4642e4e0ae4), [Booster_T2/dashboard/backend/tests/unitree_sim_driver.py](part_049.md#f-a59a030a5af76c).
- Definitions ApiProblem L15, __init__ L16, status_code L31, body L34.

**Original source with line numbers**

```python
    1  """Common API error (Stage 06).
    2  
    3  Services raise ``ApiProblem`` (or a domain subclass) and stay free of FastAPI.
    4  ``app.api.errors`` turns it into ``{"detail": ApiErrorBody}`` with the HTTP
    5  status fixed by ``ERROR_STATUS``.
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  from typing import Any, Optional
   11  
   12  from app.models.common import ERROR_STATUS, RETRYABLE_CODES, ApiErrorBody, ErrorCode
   13  
   14  
   15  class ApiProblem(Exception):
   16      def __init__(
   17          self,
   18          code: ErrorCode,
   19          message: str,
   20          *,
   21          robot_id: Optional[str] = None,
   22          details: Optional[dict[str, Any]] = None,
   23      ) -> None:
   24          super().__init__(message)
   25          self.code = code
   26          self.message = message
   27          self.robot_id = robot_id
   28          self.details = details
   29  
   30      @property
   31      def status_code(self) -> int:
   32          return ERROR_STATUS[self.code]
   33  
   34      def body(self) -> ApiErrorBody:
   35          return ApiErrorBody(
   36              code=self.code,
   37              message=self.message,
   38              robot_id=self.robot_id,
   39              retryable=self.code in RETRYABLE_CODES,
   40              details=self.details,
   41          )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Common API error (Stage 06). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Services raise ``ApiProblem`` (or a domain subclass) and stay free of FastAPI. | Statement / continuation | Contributes Services raise ``ApiProblem`` (or a domain subclass) and stay free of FastAPI. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | ``app.api.errors`` turns it into ``{"detail": ApiErrorBody}`` with the HTTP | Statement / continuation | Contributes ``app.api.errors`` turns it into ``{"detail": ApiErrorBody}`` with the HTTP to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | status fixed by ``ERROR_STATUS``. | Statement / continuation | Contributes status fixed by ``ERROR_STATUS``. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from app.models.common import ERROR_STATUS, RETRYABLE_CODES, ApiErrorBody, ErrorCode | Python import | from app.models.common import ERROR_STATUS, RETRYABLE_CODES, ApiErrorBody, ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | class ApiProblem(Exception): | Class definition | Binds ApiProblem with bases Exception. | Class body is evaluated when the definition is reached. | ApiProblem |
| 16 | def __init__( | Function definition | Binds __init__ with arguments self, code: ErrorCode, message: str, *, robot_id: Optional[str]=None, details: Optional[dict[str, Any]]=None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 17 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in ApiProblem.__init__; effects depend on adjacent lines. | Enclosing construct |
| 18 | code: ErrorCode, | Statement / continuation | Contributes code: ErrorCode, to the surrounding expression, declaration or configuration. | Interpreted in ApiProblem.__init__; effects depend on adjacent lines. | Enclosing construct |
| 19 | message: str, | Statement / continuation | Contributes message: str, to the surrounding expression, declaration or configuration. | Interpreted in ApiProblem.__init__; effects depend on adjacent lines. | Enclosing construct |
| 20 | *, | Statement / continuation | Contributes *, to the surrounding expression, declaration or configuration. | Interpreted in ApiProblem.__init__; effects depend on adjacent lines. | Enclosing construct |
| 21 | robot_id: Optional[str] = None, | Statement / continuation | Contributes robot_id: Optional[str] = None, to the surrounding expression, declaration or configuration. | Interpreted in ApiProblem.__init__; effects depend on adjacent lines. | Enclosing construct |
| 22 | details: Optional[dict[str, Any]] = None, | Statement / continuation | Contributes details: Optional[dict[str, Any]] = None, to the surrounding expression, declaration or configuration. | Interpreted in ApiProblem.__init__; effects depend on adjacent lines. | Enclosing construct |
| 23 | ) -&gt; None: | Statement / continuation | Contributes ) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in ApiProblem.__init__; effects depend on adjacent lines. | Enclosing construct |
| 24 | super().__init__(message) | Function or method call | Applies super().__init__ to message. | Runs when ApiProblem.__init__ reaches the expression. | super().__init__ |
| 25 | self.code = code | Assignment / annotation | Updates self.code from code. | Evaluated in ApiProblem.__init__; state changes may affect later calls. | self.code |
| 26 | self.message = message | Assignment / annotation | Updates self.message from message. | Evaluated in ApiProblem.__init__; state changes may affect later calls. | self.message |
| 27 | self.robot_id = robot_id | Assignment / annotation | Updates self.robot_id from robot_id. | Evaluated in ApiProblem.__init__; state changes may affect later calls. | self.robot_id |
| 28 | self.details = details | Assignment / annotation | Updates self.details from details. | Evaluated in ApiProblem.__init__; state changes may affect later calls. | self.details |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in ApiProblem; effects depend on adjacent lines. | Enclosing construct |
| 31 | def status_code(self) -&gt; int: | Function definition | Binds status_code with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | status_code |
| 32 | return ERROR_STATUS[self.code] | Return | Exits with ERROR_STATUS[self.code]. | Control and any result return to the caller. | Caller |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | def body(self) -&gt; ApiErrorBody: | Function definition | Binds body with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | body |
| 35 | return ApiErrorBody( | Return | Exits with ApiErrorBody(code=self.code, message=self.message, robot_id=self.robot_id, retryable=self.code in RETRYABLE_CODES, details=self.details). | Control and any result return to the caller. | Caller |
| 36 | code=self.code, | Statement / continuation | Contributes code=self.code, to the surrounding expression, declaration or configuration. | Interpreted in ApiProblem.body; effects depend on adjacent lines. | Enclosing construct |
| 37 | message=self.message, | Statement / continuation | Contributes message=self.message, to the surrounding expression, declaration or configuration. | Interpreted in ApiProblem.body; effects depend on adjacent lines. | Enclosing construct |
| 38 | robot_id=self.robot_id, | Statement / continuation | Contributes robot_id=self.robot_id, to the surrounding expression, declaration or configuration. | Interpreted in ApiProblem.body; effects depend on adjacent lines. | Enclosing construct |
| 39 | retryable=self.code in RETRYABLE_CODES, | Statement / continuation | Contributes retryable=self.code in RETRYABLE_CODES, to the surrounding expression, declaration or configuration. | Interpreted in ApiProblem.body; effects depend on adjacent lines. | Enclosing construct |
| 40 | details=self.details, | Statement / continuation | Contributes details=self.details, to the surrounding expression, declaration or configuration. | Interpreted in ApiProblem.body; effects depend on adjacent lines. | Enclosing construct |
| 41 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-b0fda48646630d"></a>

#### 10.346 Booster_T2/dashboard/backend/app/services/faces_service.py

- Package and format — · python · dashboard Python service. 112 lines.
- Role Known people of face recognition: list, rename, merge, delete, auto-save setting..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/faces.py](part_035.md#f-66fdd3a4e85c36), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/faces.py](part_036.md#f-af6df02de809e0), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/services/errors.py](#f-55742bf496bd1c), [Booster_T2/dashboard/backend/app/services/log_service.py](#f-afb0771dfa2198), [Booster_T2/dashboard/backend/perception_worker/face_db.py](part_044.md#f-c5b25afecdaaf7).
- Referenced by [Booster_T2/dashboard/backend/app/services/container.py](#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/tests/test_faces.py](part_046.md#f-ca7c0f7e2297ba).
- Definitions _ms L23, FacesService L27, __init__ L28, db L35, _problem L41, _person L46, _log L54, people L59, count L64, thumbnail L67, rename L75, merge L84, delete_person L93, delete_sample L102, set_auto_save L109.

**Original source with line numbers**

```python
    1  """Known people of face recognition: list, rename, merge, delete, auto-save setting.
    2  
    3  The perception worker saves unknown faces as "Person N" in the same SQLite
    4  file (``perception_worker.face_db``) and re-reads it when it changes, so a
    5  rename here shows on the Perception page within a second. The database is
    6  opened on first use only.
    7  """
    8  
    9  from __future__ import annotations
   10  
   11  from typing import Optional
   12  
   13  from app.models.common import ErrorCode
   14  from app.models.faces import FaceSample, KnownPeople, KnownPerson
   15  from app.models.status import Severity
   16  from app.services.errors import ApiProblem
   17  from app.services.log_service import LogService
   18  from perception_worker.face_db import FaceDb, FaceDbError
   19  
   20  PREFIX = "/api/faces"
   21  
   22  
   23  def _ms(seconds: Optional[float]) -> Optional[float]:
   24      return None if seconds is None else seconds * 1000.0
   25  
   26  
   27  class FacesService:
   28      def __init__(self, db_path: str, faces_dir: str, logs: LogService) -> None:
   29          self.db_path = db_path
   30          self.faces_dir = faces_dir
   31          self._logs = logs
   32          self._db: Optional[FaceDb] = None
   33  
   34      @property
   35      def db(self) -> FaceDb:
   36          if self._db is None:
   37              self._db = FaceDb(self.db_path)
   38          return self._db
   39  
   40      @staticmethod
   41      def _problem(exc: FaceDbError) -> ApiProblem:
   42          code = ErrorCode.NOT_FOUND if exc.code == "not_found" else ErrorCode.INVALID_REQUEST
   43          return ApiProblem(code, str(exc), details={"reason": exc.code})
   44  
   45      @staticmethod
   46      def _person(p: dict) -> KnownPerson:  # type: ignore[type-arg]
   47          return KnownPerson(
   48              id=p["id"], name=p["name"], auto=p["auto"], created_at=_ms(p["created_at"]) or 0.0, updated_at=_ms(p["updated_at"]) or 0.0,
   49              last_seen=_ms(p["last_seen"]), seen_count=p["seen_count"],
   50              samples=[FaceSample(id=s["id"], source=s["source"], created_at=_ms(s["created_at"]) or 0.0, url=f"{PREFIX}/samples/{s['id']}/image")
   51                       for s in p["samples"]],
   52          )
   53  
   54      def _log(self, message: str, code: str, **details: object) -> None:
   55          self._logs.add(Severity.INFO, "perception", message, category="perception", code=code, details=details)
   56  
   57      # ---- reads -------------------------------------------------------------------------------
   58  
   59      def people(self) -> KnownPeople:
   60          people = [self._person(p) for p in self.db.people()]
   61          return KnownPeople(people=people, auto_save=self.db.auto_save(), total_samples=sum(len(p.samples) for p in people),
   62                             faces_dir=self.faces_dir, database=self.db_path)
   63  
   64      def count(self) -> int:
   65          return self.db.count()
   66  
   67      def thumbnail(self, sample_id: int) -> bytes:
   68          data = self.db.thumbnail(sample_id)
   69          if data is None:
   70              raise ApiProblem(ErrorCode.NOT_FOUND, f"No face sample {sample_id}")
   71          return data
   72  
   73      # ---- writes ------------------------------------------------------------------------------
   74  
   75      def rename(self, person_id: int, name: str) -> KnownPerson:
   76          try:
   77              before = self.db.person(person_id)["name"]
   78              person = self.db.rename(person_id, name)
   79          except FaceDbError as exc:
   80              raise self._problem(exc) from exc
   81          self._log(f"Face recognition: {before} renamed to {person['name']}", "face_rename", person_id=person_id)
   82          return self._person(person)
   83  
   84      def merge(self, person_id: int, into: int) -> KnownPerson:
   85          try:
   86              source = self.db.person(person_id)["name"]
   87              person = self.db.merge(person_id, into)
   88          except FaceDbError as exc:
   89              raise self._problem(exc) from exc
   90          self._log(f"Face recognition: {source} merged into {person['name']}", "face_merge", person_id=person_id, into=into)
   91          return self._person(person)
   92  
   93      def delete_person(self, person_id: int) -> KnownPeople:
   94          try:
   95              name = self.db.person(person_id)["name"]
   96              self.db.delete_person(person_id)
   97          except FaceDbError as exc:
   98              raise self._problem(exc) from exc
   99          self._log(f"Face recognition: {name} deleted", "face_delete", person_id=person_id)
  100          return self.people()
  101  
  102      def delete_sample(self, sample_id: int) -> KnownPeople:
  103          try:
  104              self.db.delete_sample(sample_id)
  105          except FaceDbError as exc:
  106              raise self._problem(exc) from exc
  107          return self.people()
  108  
  109      def set_auto_save(self, on: bool) -> KnownPeople:
  110          self.db.set_auto_save(on)
  111          self._log(f"Face recognition: saving unknown faces {'on' if on else 'off'}", "face_settings", auto_save=on)
  112          return self.people()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Known people of face recognition: list, rename, merge, delete, auto-save setting. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The perception worker saves unknown faces as "Person N" in the same SQLite | Statement / continuation | Contributes The perception worker saves unknown faces as "Person N" in the same SQLite to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | file (``perception_worker.face_db``) and re-reads it when it changes, so a | Statement / continuation | Contributes file (``perception_worker.face_db``) and re-reads it when it changes, so a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | rename here shows on the Perception page within a second. The database is | Statement / continuation | Contributes rename here shows on the Perception page within a second. The database is to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | opened on first use only. | Statement / continuation | Contributes opened on first use only. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from app.models.common import ErrorCode | Python import | from app.models.common import ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from app.models.faces import FaceSample, KnownPeople, KnownPerson | Python import | from app.models.faces import FaceSample, KnownPeople, KnownPerson | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from app.models.status import Severity | Python import | from app.models.status import Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from perception_worker.face_db import FaceDb, FaceDbError | Python import | from perception_worker.face_db import FaceDb, FaceDbError | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | PREFIX = "/api/faces" | Assignment / annotation | Updates PREFIX from '/api/faces'. | Evaluated in module / file scope; state changes may affect later calls. | PREFIX |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | def _ms(seconds: Optional[float]) -&gt; Optional[float]: | Function definition | Binds _ms with arguments seconds: Optional[float] . | Defines the callable during module or class initialization; body runs on invocation. | _ms |
| 24 | return None if seconds is None else seconds * 1000.0 | Return | Exits with None if seconds is None else seconds * 1000.0. | Control and any result return to the caller. | Caller |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | class FacesService: | Class definition | Binds FacesService with bases object. | Class body is evaluated when the definition is reached. | FacesService |
| 28 | def __init__(self, db_path: str, faces_dir: str, logs: LogService) -&gt; None: | Function definition | Binds __init__ with arguments self, db_path: str, faces_dir: str, logs: LogService . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 29 | self.db_path = db_path | Assignment / annotation | Updates self.db_path from db_path. | Evaluated in FacesService.__init__; state changes may affect later calls. | self.db_path |
| 30 | self.faces_dir = faces_dir | Assignment / annotation | Updates self.faces_dir from faces_dir. | Evaluated in FacesService.__init__; state changes may affect later calls. | self.faces_dir |
| 31 | self._logs = logs | Assignment / annotation | Updates self._logs from logs. | Evaluated in FacesService.__init__; state changes may affect later calls. | self._logs |
| 32 | self._db: Optional[FaceDb] = None | Assignment / annotation | Updates self._db from None. | Evaluated in FacesService.__init__; state changes may affect later calls. | self._db |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in FacesService; effects depend on adjacent lines. | Enclosing construct |
| 35 | def db(self) -&gt; FaceDb: | Function definition | Binds db with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | db |
| 36 | if self._db is None: | Conditional | Checks self._db is None. | Only the matching branch executes in FacesService.db. | Branch body |
| 37 | self._db = FaceDb(self.db_path) | Assignment / annotation | Updates self._db from FaceDb(self.db_path). | Evaluated in FacesService.db; state changes may affect later calls. | self._db |
| 38 | return self._db | Return | Exits with self._db. | Control and any result return to the caller. | Caller |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in FacesService; effects depend on adjacent lines. | Enclosing construct |
| 41 | def _problem(exc: FaceDbError) -&gt; ApiProblem: | Function definition | Binds _problem with arguments exc: FaceDbError . | Defines the callable during module or class initialization; body runs on invocation. | _problem |
| 42 | code = ErrorCode.NOT_FOUND if exc.code == "not_found" else ErrorCode.INVALID_REQUEST | Assignment / annotation | Updates code from ErrorCode.NOT_FOUND if exc.code == 'not_found' else ErrorCode.INVALID_REQUEST. | Evaluated in FacesService._problem; state changes may affect later calls. | code |
| 43 | return ApiProblem(code, str(exc), details={"reason": exc.code}) | Return | Exits with ApiProblem(code, str(exc), details={'reason': exc.code}). | Control and any result return to the caller. | Caller |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in FacesService; effects depend on adjacent lines. | Enclosing construct |
| 46 | def _person(p: dict) -&gt; KnownPerson:  # type: ignore[type-arg] | Function definition | Binds _person with arguments p: dict . | Defines the callable during module or class initialization; body runs on invocation. | _person |
| 47 | return KnownPerson( | Return | Exits with KnownPerson(id=p['id'], name=p['name'], auto=p['auto'], created_at=_ms(p['created_at']) or 0.0, updated_at=_ms(p['updated_at']) or 0.0, last_see…. | Control and any result return to the caller. | Caller |
| 48 | id=p["id"], name=p["name"], auto=p["auto"], created_at=_ms(p["created_at"]) or 0.0, updated_at=_ms(p["updated_at"]) or 0.0, | Function or method call | Applies _ms to p['created_at']. | Runs when FacesService._person reaches the expression. | _ms |
| 49 | last_seen=_ms(p["last_seen"]), seen_count=p["seen_count"], | Function or method call | Applies _ms to p['last_seen']. | Runs when FacesService._person reaches the expression. | _ms |
| 50 | samples=[FaceSample(id=s["id"], source=s["source"], created_at=_ms(s["created_at"]) or 0.0, url=f"{PREFIX}/samples/{s['id']}/image") | Function or method call | Applies FaceSample to the configured arguments. | Runs when FacesService._person reaches the expression. | FaceSample |
| 51 | for s in p["samples"]], | Statement / continuation | Contributes for s in p["samples"]], to the surrounding expression, declaration or configuration. | Interpreted in FacesService._person; effects depend on adjacent lines. | Enclosing construct |
| 52 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | def _log(self, message: str, code: str, **details: object) -&gt; None: | Function definition | Binds _log with arguments self, message: str, code: str, **details: object . | Defines the callable during module or class initialization; body runs on invocation. | _log |
| 55 | self._logs.add(Severity.INFO, "perception", message, category="perception", code=code, details=details) | Function or method call | Applies self._logs.add to Severity.INFO, 'perception', message. | Runs when FacesService._log reaches the expression. | self._logs.add |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | # ---- reads ------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | def people(self) -&gt; KnownPeople: | Function definition | Binds people with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | people |
| 60 | people = [self._person(p) for p in self.db.people()] | Assignment / annotation | Updates people from [self._person(p) for p in self.db.people()]. | Evaluated in FacesService.people; state changes may affect later calls. | people |
| 61 | return KnownPeople(people=people, auto_save=self.db.auto_save(), total_samples=sum(len(p.samples) for p in people), | Return | Exits with KnownPeople(people=people, auto_save=self.db.auto_save(), total_samples=sum((len(p.samples) for p in people)), faces_dir=self.faces_dir, databas…. | Control and any result return to the caller. | Caller |
| 62 | faces_dir=self.faces_dir, database=self.db_path) | Statement / continuation | Contributes faces_dir=self.faces_dir, database=self.db_path) to the surrounding expression, declaration or configuration. | Interpreted in FacesService.people; effects depend on adjacent lines. | Enclosing construct |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def count(self) -&gt; int: | Function definition | Binds count with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | count |
| 65 | return self.db.count() | Return | Exits with self.db.count(). | Control and any result return to the caller. | Caller |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | def thumbnail(self, sample_id: int) -&gt; bytes: | Function definition | Binds thumbnail with arguments self, sample_id: int . | Defines the callable during module or class initialization; body runs on invocation. | thumbnail |
| 68 | data = self.db.thumbnail(sample_id) | Assignment / annotation | Updates data from self.db.thumbnail(sample_id). | Evaluated in FacesService.thumbnail; state changes may affect later calls. | data |
| 69 | if data is None: | Conditional | Checks data is None. | Only the matching branch executes in FacesService.thumbnail. | Branch body |
| 70 | raise ApiProblem(ErrorCode.NOT_FOUND, f"No face sample {sample_id}") | Exception | Raises ApiProblem(ErrorCode.NOT_FOUND, f'No face sample {sample_id}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 71 | return data | Return | Exits with data. | Control and any result return to the caller. | Caller |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | # ---- writes ------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | def rename(self, person_id: int, name: str) -&gt; KnownPerson: | Function definition | Binds rename with arguments self, person_id: int, name: str . | Defines the callable during module or class initialization; body runs on invocation. | rename |
| 76 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in FacesService.rename; effects depend on adjacent lines. | Enclosing construct |
| 77 | before = self.db.person(person_id)["name"] | Assignment / annotation | Updates before from self.db.person(person_id)['name']. | Evaluated in FacesService.rename; state changes may affect later calls. | before |
| 78 | person = self.db.rename(person_id, name) | Assignment / annotation | Updates person from self.db.rename(person_id, name). | Evaluated in FacesService.rename; state changes may affect later calls. | person |
| 79 | except FaceDbError as exc: | Statement / continuation | Contributes except FaceDbError as exc: to the surrounding expression, declaration or configuration. | Interpreted in FacesService.rename; effects depend on adjacent lines. | Enclosing construct |
| 80 | raise self._problem(exc) from exc | Exception | Raises self._problem(exc). | Unwinds until a compatible handler catches it. | Exception handlers |
| 81 | self._log(f"Face recognition: {before} renamed to {person['name']}", "face_rename", person_id=person_id) | Function or method call | Applies self._log to f'Face recognition: {before} renamed to {person['name']}', 'face_rename'. | Runs when FacesService.rename reaches the expression. | self._log |
| 82 | return self._person(person) | Return | Exits with self._person(person). | Control and any result return to the caller. | Caller |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | def merge(self, person_id: int, into: int) -&gt; KnownPerson: | Function definition | Binds merge with arguments self, person_id: int, into: int . | Defines the callable during module or class initialization; body runs on invocation. | merge |
| 85 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in FacesService.merge; effects depend on adjacent lines. | Enclosing construct |
| 86 | source = self.db.person(person_id)["name"] | Assignment / annotation | Updates source from self.db.person(person_id)['name']. | Evaluated in FacesService.merge; state changes may affect later calls. | source |
| 87 | person = self.db.merge(person_id, into) | Assignment / annotation | Updates person from self.db.merge(person_id, into). | Evaluated in FacesService.merge; state changes may affect later calls. | person |
| 88 | except FaceDbError as exc: | Statement / continuation | Contributes except FaceDbError as exc: to the surrounding expression, declaration or configuration. | Interpreted in FacesService.merge; effects depend on adjacent lines. | Enclosing construct |
| 89 | raise self._problem(exc) from exc | Exception | Raises self._problem(exc). | Unwinds until a compatible handler catches it. | Exception handlers |
| 90 | self._log(f"Face recognition: {source} merged into {person['name']}", "face_merge", person_id=person_id, into=into) | Function or method call | Applies self._log to f'Face recognition: {source} merged into {person['name']}', 'face_merge'. | Runs when FacesService.merge reaches the expression. | self._log |
| 91 | return self._person(person) | Return | Exits with self._person(person). | Control and any result return to the caller. | Caller |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | def delete_person(self, person_id: int) -&gt; KnownPeople: | Function definition | Binds delete_person with arguments self, person_id: int . | Defines the callable during module or class initialization; body runs on invocation. | delete_person |
| 94 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in FacesService.delete_person; effects depend on adjacent lines. | Enclosing construct |
| 95 | name = self.db.person(person_id)["name"] | Assignment / annotation | Updates name from self.db.person(person_id)['name']. | Evaluated in FacesService.delete_person; state changes may affect later calls. | name |
| 96 | self.db.delete_person(person_id) | Function or method call | Applies self.db.delete_person to person_id. | Runs when FacesService.delete_person reaches the expression. | self.db.delete_person |
| 97 | except FaceDbError as exc: | Statement / continuation | Contributes except FaceDbError as exc: to the surrounding expression, declaration or configuration. | Interpreted in FacesService.delete_person; effects depend on adjacent lines. | Enclosing construct |
| 98 | raise self._problem(exc) from exc | Exception | Raises self._problem(exc). | Unwinds until a compatible handler catches it. | Exception handlers |
| 99 | self._log(f"Face recognition: {name} deleted", "face_delete", person_id=person_id) | Function or method call | Applies self._log to f'Face recognition: {name} deleted', 'face_delete'. | Runs when FacesService.delete_person reaches the expression. | self._log |
| 100 | return self.people() | Return | Exits with self.people(). | Control and any result return to the caller. | Caller |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | def delete_sample(self, sample_id: int) -&gt; KnownPeople: | Function definition | Binds delete_sample with arguments self, sample_id: int . | Defines the callable during module or class initialization; body runs on invocation. | delete_sample |
| 103 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in FacesService.delete_sample; effects depend on adjacent lines. | Enclosing construct |
| 104 | self.db.delete_sample(sample_id) | Function or method call | Applies self.db.delete_sample to sample_id. | Runs when FacesService.delete_sample reaches the expression. | self.db.delete_sample |
| 105 | except FaceDbError as exc: | Statement / continuation | Contributes except FaceDbError as exc: to the surrounding expression, declaration or configuration. | Interpreted in FacesService.delete_sample; effects depend on adjacent lines. | Enclosing construct |
| 106 | raise self._problem(exc) from exc | Exception | Raises self._problem(exc). | Unwinds until a compatible handler catches it. | Exception handlers |
| 107 | return self.people() | Return | Exits with self.people(). | Control and any result return to the caller. | Caller |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | def set_auto_save(self, on: bool) -&gt; KnownPeople: | Function definition | Binds set_auto_save with arguments self, on: bool . | Defines the callable during module or class initialization; body runs on invocation. | set_auto_save |
| 110 | self.db.set_auto_save(on) | Function or method call | Applies self.db.set_auto_save to on. | Runs when FacesService.set_auto_save reaches the expression. | self.db.set_auto_save |
| 111 | self._log(f"Face recognition: saving unknown faces {'on' if on else 'off'}", "face_settings", auto_save=on) | Function or method call | Applies self._log to f'Face recognition: saving unknown faces {('on' if on else 'off')}', 'face_settings'. | Runs when FacesService.set_auto_save reaches the expression. | self._log |
| 112 | return self.people() | Return | Exits with self.people(). | Control and any result return to the caller. | Caller |

<a id="f-9069ac61d04c86"></a>

#### 10.347 Booster_T2/dashboard/backend/app/services/health_service.py

- Package and format — · python · dashboard Python service. 149 lines.
- Role Global health and status (Stage 11): ``HealthService``..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/health.py](part_035.md#f-52b789ed316865), [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/health.py](part_036.md#f-96006af9e9ff88), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/runtime.py](part_037.md#f-4448b6ac67adf6), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](part_040.md#f-283b9e3d572616), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](part_002.md#f-a4a34ea45a117d).
- Referenced by [Booster_T2/dashboard/backend/app/services/container.py](#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/app/services/safety_service.py](part_043.md#f-d24116d4f0fe2a).
- Definitions _capabilities L45, HealthService L65, __init__ L66, robot L70, robots L148, add L80.

**Original source with line numbers**

```python
    1  """Global health and status (Stage 11): ``HealthService``.
    2  
    3  Robot-neutral. Lifecycle and connection truth come from the runtime manager
    4  (Stage 10), robot evidence and issues from the robot's adapter
    5  (``runtime_evidence``), capability support from the adapter's map. Nothing
    6  here knows a robot, a transport or a topic, and nothing here loads, starts or
    7  connects a runtime.
    8  
    9  Rules (docs/stage11_global_health_status.md):
   10  
   11  * status   integration pending / unavailable robots say so; otherwise the
   12             connection state.
   13  * level    UNHEALTHY  runtime FAILED, connection ERROR, or an ERROR issue
   14             UNKNOWN    integration pending, unavailable, not RUNNING, OFFLINE, CONNECTING
   15             DEGRADED   STALE, DEGRADED, RECONNECTING, or a supported path unavailable
   16             HEALTHY    otherwise
   17    Warnings and informational issues are listed but do not change the level.
   18    Unsupported capabilities are never issues.
   19  """
   20  
   21  from __future__ import annotations
   22  
   23  import time
   24  from typing import Optional
   25  
   26  from app.models.health import CapabilityHealth, HealthLevel, RobotHealthSnapshot, RobotSummaryState
   27  from app.models.robots import CAPABILITY_KEYS
   28  from app.models.runtime import ConnectionState, RobotIssue, RuntimeState
   29  from app.models.status import Severity
   30  from app.robots.base import RobotAdapter
   31  from app.robots.paths import PATH_KEYS
   32  from app.robots.registry import RobotRegistry
   33  from app.services.runtime_manager import RobotRuntimeManager
   34  
   35  _SEVERITY_ORDER = {Severity.CRITICAL: 0, Severity.ERROR: 1, Severity.WARN: 2, Severity.INFO: 3, Severity.DEBUG: 4}
   36  _FAULT = {Severity.ERROR, Severity.CRITICAL}
   37  _UNKNOWN_LINKS = {ConnectionState.OFFLINE, ConnectionState.CONNECTING}
   38  _DEGRADED_LINKS = {ConnectionState.STALE, ConnectionState.DEGRADED, ConnectionState.RECONNECTING}
   39  _STATUS_BY_INTEGRATION = {
   40      "integration_pending": RobotSummaryState.INTEGRATION_PENDING,
   41      "unavailable": RobotSummaryState.UNAVAILABLE,
   42  }
   43  
   44  
   45  def _capabilities(adapter: RobotAdapter) -> list[CapabilityHealth]:
   46      entries = []
   47      for key in CAPABILITY_KEYS:
   48          support = adapter.capability_support(key)
   49          if key in PATH_KEYS:
   50              path = adapter.availability(key)  # type: ignore[arg-type]
   51              available: Optional[bool] = path.available
   52              detail = path.detail
   53          else:
   54              available = None
   55              detail = {
   56                  "supported": "Supported; no dashboard path yet",
   57                  "unsupported": "Not provided by this robot",
   58                  "integration_pending": "The robot has it; the dashboard does not integrate it yet",
   59                  "test_later": "Implemented; hardware test later",
   60              }[support]
   61          entries.append(CapabilityHealth(key=key, support=support, available=available, detail=detail))  # type: ignore[arg-type]
   62      return entries
   63  
   64  
   65  class HealthService:
   66      def __init__(self, registry: RobotRegistry, manager: RobotRuntimeManager) -> None:
   67          self._registry = registry
   68          self._manager = manager
   69  
   70      def robot(self, robot_id: str) -> RobotHealthSnapshot:
   71          """Health of one robot (``"active"`` allowed)."""
   72          runtime, evidence = self._manager.observe(robot_id)
   73          adapter = self._registry.adapter(runtime.robot_id)
   74          assert adapter is not None
   75          descriptor = adapter.descriptor
   76          now = time.time() * 1000.0
   77          capabilities = _capabilities(adapter)
   78          issues = list(evidence.issues)
   79  
   80          def add(code: str, severity: Severity, message: str, subsystem: str, retryable: bool = False) -> None:
   81              if not any(i.code == code for i in issues):
   82                  issues.append(RobotIssue(code=code, severity=severity, message=message, subsystem=subsystem,
   83                                           retryable=retryable, timestamp=now))
   84  
   85          state = runtime.runtime_state
   86          if state == RuntimeState.FAILED:
   87              add("RUNTIME_FAILED", Severity.ERROR, f"Runtime failed: {runtime.error or 'see the backend log'}", "runtime")
   88          elif runtime.error:
   89              add("RUNTIME_REFUSED", Severity.WARN, runtime.error, "runtime")
   90          # A runtime holding process resources (e.g. R1 DDS) that cannot be given
   91          # up. An attached runtime's wired paths are a backend property, not an issue.
   92          if runtime.runtime_loaded and not runtime.releasable and not runtime.adapter_attached:
   93              add("RUNTIME_NOT_RELEASABLE", Severity.INFO,
   94                  f"Runtime cannot be released in this process: {runtime.release_detail}", "runtime")
   95          telemetry = runtime.telemetry
   96          if telemetry is not None and telemetry.received and telemetry.stale:
   97              add("TELEMETRY_STALE", Severity.WARN,
   98                  f"Robot telemetry stale ({telemetry.age_ms} ms old, limit {telemetry.stale_after_ms} ms)",
   99                  "telemetry", retryable=True)
  100          if runtime.selected and not runtime.commands_enabled and descriptor.integration_state not in _STATUS_BY_INTEGRATION:
  101              add("COMMANDS_UNAVAILABLE", Severity.INFO, f"Commands unavailable: {runtime.command_block_reason}", "commands",
  102                  retryable=True)
  103          missing = [c.key for c in capabilities if c.support == "supported" and c.available is False]
  104          if missing and descriptor.integration_state not in _STATUS_BY_INTEGRATION:
  105              add("CAPABILITY_UNAVAILABLE", Severity.WARN, f"Supported but unavailable now: {', '.join(missing)}",
  106                  "capabilities", retryable=True)
  107          pending = [c.key for c in capabilities if c.support == "integration_pending"]
  108          if pending and descriptor.integration_state not in _STATUS_BY_INTEGRATION:
  109              add("CAPABILITY_INTEGRATION_PENDING", Severity.INFO, f"Not integrated in the dashboard yet: {', '.join(pending)}",
  110                  "capabilities")
  111          later = [c.key for c in capabilities if c.support == "test_later"]
  112          if later:
  113              add("CAPABILITY_TEST_LATER", Severity.INFO, f"Implemented, hardware test later: {', '.join(later)}",
  114                  "capabilities")
  115          issues.sort(key=lambda i: _SEVERITY_ORDER.get(i.severity, 9))
  116  
  117          status = _STATUS_BY_INTEGRATION.get(descriptor.integration_state) or RobotSummaryState(runtime.connection_state.value)
  118          connection = runtime.connection_state
  119          if state == RuntimeState.FAILED or connection == ConnectionState.ERROR or any(i.severity in _FAULT for i in issues):
  120              level = HealthLevel.UNHEALTHY
  121          elif (
  122              descriptor.integration_state in _STATUS_BY_INTEGRATION
  123              or state != RuntimeState.RUNNING
  124              or connection in _UNKNOWN_LINKS
  125          ):
  126              level = HealthLevel.UNKNOWN
  127          elif connection in _DEGRADED_LINKS or missing:
  128              level = HealthLevel.DEGRADED
  129          else:
  130              level = HealthLevel.HEALTHY
  131  
  132          return RobotHealthSnapshot(
  133              robot_id=runtime.robot_id,
  134              server_time=now,
  135              name=descriptor.name,
  136              integration_state=descriptor.integration_state,
  137              selectable=descriptor.selectable,
  138              selected=runtime.selected,
  139              status=status,
  140              level=level,
  141              detail=runtime.detail,
  142              runtime=runtime,
  143              capabilities=capabilities,
  144              issues=issues,
  145              extensions=evidence.extensions,
  146          )
  147  
  148      def robots(self) -> list[RobotHealthSnapshot]:
  149          return [self.robot(descriptor.id) for descriptor in self._registry.list()]
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Global health and status (Stage 11): ``HealthService``. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Robot-neutral. Lifecycle and connection truth come from the runtime manager | Statement / continuation | Contributes Robot-neutral. Lifecycle and connection truth come from the runtime manager to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | (Stage 10), robot evidence and issues from the robot's adapter | Statement / continuation | Contributes (Stage 10), robot evidence and issues from the robot's adapter to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | (``runtime_evidence``), capability support from the adapter's map. Nothing | Statement / continuation | Contributes (``runtime_evidence``), capability support from the adapter's map. Nothing to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | here knows a robot, a transport or a topic, and nothing here loads, starts or | Statement / continuation | Contributes here knows a robot, a transport or a topic, and nothing here loads, starts or to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | connects a runtime. | Statement / continuation | Contributes connects a runtime. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | Rules (docs/stage11_global_health_status.md): | Statement / continuation | Contributes Rules (docs/stage11_global_health_status.md): to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | * status   integration pending / unavailable robots say so; otherwise the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | connection state. | Statement / continuation | Contributes connection state. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | * level    UNHEALTHY  runtime FAILED, connection ERROR, or an ERROR issue | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | UNKNOWN    integration pending, unavailable, not RUNNING, OFFLINE, CONNECTING | Statement / continuation | Contributes UNKNOWN integration pending, unavailable, not RUNNING, OFFLINE, CONNECTING to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | DEGRADED   STALE, DEGRADED, RECONNECTING, or a supported path unavailable | Statement / continuation | Contributes DEGRADED STALE, DEGRADED, RECONNECTING, or a supported path unavailable to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | HEALTHY    otherwise | Statement / continuation | Contributes HEALTHY otherwise to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | Warnings and informational issues are listed but do not change the level. | Statement / continuation | Contributes Warnings and informational issues are listed but do not change the level. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | Unsupported capabilities are never issues. | Statement / continuation | Contributes Unsupported capabilities are never issues. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | from app.models.health import CapabilityHealth, HealthLevel, RobotHealthSnapshot, RobotSummaryState | Python import | from app.models.health import CapabilityHealth, HealthLevel, RobotHealthSnapshot, RobotSummaryState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.models.robots import CAPABILITY_KEYS | Python import | from app.models.robots import CAPABILITY_KEYS | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.models.runtime import ConnectionState, RobotIssue, RuntimeState | Python import | from app.models.runtime import ConnectionState, RobotIssue, RuntimeState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from app.models.status import Severity | Python import | from app.models.status import Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from app.robots.base import RobotAdapter | Python import | from app.robots.base import RobotAdapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from app.robots.paths import PATH_KEYS | Python import | from app.robots.paths import PATH_KEYS | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | from app.services.runtime_manager import RobotRuntimeManager | Python import | from app.services.runtime_manager import RobotRuntimeManager | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | _SEVERITY_ORDER = {Severity.CRITICAL: 0, Severity.ERROR: 1, Severity.WARN: 2, Severity.INFO: 3, Severity.DEBUG: 4} | Assignment / annotation | Updates _SEVERITY_ORDER from {Severity.CRITICAL: 0, Severity.ERROR: 1, Severity.WARN: 2, Severity.INFO: 3, Severity.DEBUG: 4}. | Evaluated in module / file scope; state changes may affect later calls. | _SEVERITY_ORDER |
| 36 | _FAULT = {Severity.ERROR, Severity.CRITICAL} | Assignment / annotation | Updates _FAULT from {Severity.ERROR, Severity.CRITICAL}. | Evaluated in module / file scope; state changes may affect later calls. | _FAULT |
| 37 | _UNKNOWN_LINKS = {ConnectionState.OFFLINE, ConnectionState.CONNECTING} | Assignment / annotation | Updates _UNKNOWN_LINKS from {ConnectionState.OFFLINE, ConnectionState.CONNECTING}. | Evaluated in module / file scope; state changes may affect later calls. | _UNKNOWN_LINKS |
| 38 | _DEGRADED_LINKS = {ConnectionState.STALE, ConnectionState.DEGRADED, ConnectionState.RECONNECTING} | Assignment / annotation | Updates _DEGRADED_LINKS from {ConnectionState.STALE, ConnectionState.DEGRADED, ConnectionState.RECONNECTING}. | Evaluated in module / file scope; state changes may affect later calls. | _DEGRADED_LINKS |
| 39 | _STATUS_BY_INTEGRATION = { | Assignment / annotation | Updates _STATUS_BY_INTEGRATION from {'integration_pending': RobotSummaryState.INTEGRATION_PENDING, 'unavailable': RobotSummaryState.UNAVAILABLE}. | Evaluated in module / file scope; state changes may affect later calls. | _STATUS_BY_INTEGRATION |
| 40 | "integration_pending": RobotSummaryState.INTEGRATION_PENDING, | Statement / continuation | Contributes "integration_pending": RobotSummaryState.INTEGRATION_PENDING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | "unavailable": RobotSummaryState.UNAVAILABLE, | Statement / continuation | Contributes "unavailable": RobotSummaryState.UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | def _capabilities(adapter: RobotAdapter) -&gt; list[CapabilityHealth]: | Function definition | Binds _capabilities with arguments adapter: RobotAdapter . | Defines the callable during module or class initialization; body runs on invocation. | _capabilities |
| 46 | entries = [] | Assignment / annotation | Updates entries from []. | Evaluated in _capabilities; state changes may affect later calls. | entries |
| 47 | for key in CAPABILITY_KEYS: | Iteration | Binds key for members of CAPABILITY_KEYS. | Repeats the enclosed operations in _capabilities. | Loop body |
| 48 | support = adapter.capability_support(key) | Assignment / annotation | Updates support from adapter.capability_support(key). | Evaluated in _capabilities; state changes may affect later calls. | support |
| 49 | if key in PATH_KEYS: | Conditional | Checks key in PATH_KEYS. | Only the matching branch executes in _capabilities. | Branch body |
| 50 | path = adapter.availability(key)  # type: ignore[arg-type] | Assignment / annotation | Updates path from adapter.availability(key). | Evaluated in _capabilities; state changes may affect later calls. | path |
| 51 | available: Optional[bool] = path.available | Assignment / annotation | Updates available from path.available. | Evaluated in _capabilities; state changes may affect later calls. | available |
| 52 | detail = path.detail | Assignment / annotation | Updates detail from path.detail. | Evaluated in _capabilities; state changes may affect later calls. | detail |
| 53 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in _capabilities; effects depend on adjacent lines. | Enclosing construct |
| 54 | available = None | Assignment / annotation | Updates available from None. | Evaluated in _capabilities; state changes may affect later calls. | available |
| 55 | detail = { | Assignment / annotation | Updates detail from {'supported': 'Supported; no dashboard path yet', 'unsupported': 'Not provided by this robot', 'integration_pending': 'The robot has it; the dashboard does not…. | Evaluated in _capabilities; state changes may affect later calls. | detail |
| 56 | "supported": "Supported; no dashboard path yet", | Statement / continuation | Contributes "supported": "Supported; no dashboard path yet", to the surrounding expression, declaration or configuration. | Interpreted in _capabilities; effects depend on adjacent lines. | Enclosing construct |
| 57 | "unsupported": "Not provided by this robot", | Statement / continuation | Contributes "unsupported": "Not provided by this robot", to the surrounding expression, declaration or configuration. | Interpreted in _capabilities; effects depend on adjacent lines. | Enclosing construct |
| 58 | "integration_pending": "The robot has it; the dashboard does not integrate it yet", | Statement / continuation | Contributes "integration_pending": "The robot has it; the dashboard does not integrate it yet", to the surrounding expression, declaration or configuration. | Interpreted in _capabilities; effects depend on adjacent lines. | Enclosing construct |
| 59 | "test_later": "Implemented; hardware test later", | Statement / continuation | Contributes "test_later": "Implemented; hardware test later", to the surrounding expression, declaration or configuration. | Interpreted in _capabilities; effects depend on adjacent lines. | Enclosing construct |
| 60 | }[support] | Statement / continuation | Contributes }[support] to the surrounding expression, declaration or configuration. | Interpreted in _capabilities; effects depend on adjacent lines. | Enclosing construct |
| 61 | entries.append(CapabilityHealth(key=key, support=support, available=available, detail=detail))  # type: ignore[arg-type] | Function or method call | Applies entries.append to CapabilityHealth(key=key, support=support, available=available, detail=detail). | Runs when _capabilities reaches the expression. | entries.append |
| 62 | return entries | Return | Exits with entries. | Control and any result return to the caller. | Caller |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | class HealthService: | Class definition | Binds HealthService with bases object. | Class body is evaluated when the definition is reached. | HealthService |
| 66 | def __init__(self, registry: RobotRegistry, manager: RobotRuntimeManager) -&gt; None: | Function definition | Binds __init__ with arguments self, registry: RobotRegistry, manager: RobotRuntimeManager . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 67 | self._registry = registry | Assignment / annotation | Updates self._registry from registry. | Evaluated in HealthService.__init__; state changes may affect later calls. | self._registry |
| 68 | self._manager = manager | Assignment / annotation | Updates self._manager from manager. | Evaluated in HealthService.__init__; state changes may affect later calls. | self._manager |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | def robot(self, robot_id: str) -&gt; RobotHealthSnapshot: | Function definition | Binds robot with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | robot |
| 71 | """Health of one robot (``"active"`` allowed).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 72 | runtime, evidence = self._manager.observe(robot_id) | Assignment / annotation | Updates (runtime, evidence) from self._manager.observe(robot_id). | Evaluated in HealthService.robot; state changes may affect later calls. | (runtime, evidence) |
| 73 | adapter = self._registry.adapter(runtime.robot_id) | Assignment / annotation | Updates adapter from self._registry.adapter(runtime.robot_id). | Evaluated in HealthService.robot; state changes may affect later calls. | adapter |
| 74 | assert adapter is not None | Assertion | Checks adapter is not None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 75 | descriptor = adapter.descriptor | Assignment / annotation | Updates descriptor from adapter.descriptor. | Evaluated in HealthService.robot; state changes may affect later calls. | descriptor |
| 76 | now = time.time() * 1000.0 | Assignment / annotation | Updates now from time.time() * 1000.0. | Evaluated in HealthService.robot; state changes may affect later calls. | now |
| 77 | capabilities = _capabilities(adapter) | Assignment / annotation | Updates capabilities from _capabilities(adapter). | Evaluated in HealthService.robot; state changes may affect later calls. | capabilities |
| 78 | issues = list(evidence.issues) | Assignment / annotation | Updates issues from list(evidence.issues). | Evaluated in HealthService.robot; state changes may affect later calls. | issues |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | def add(code: str, severity: Severity, message: str, subsystem: str, retryable: bool = False) -&gt; None: | Function definition | Binds add with arguments code: str, severity: Severity, message: str, subsystem: str, retryable: bool=False . | Defines the callable during module or class initialization; body runs on invocation. | add |
| 81 | if not any(i.code == code for i in issues): | Conditional | Checks not any((i.code == code for i in issues)). | Only the matching branch executes in HealthService.robot.add. | Branch body |
| 82 | issues.append(RobotIssue(code=code, severity=severity, message=message, subsystem=subsystem, | Function or method call | Applies issues.append to RobotIssue(code=code, severity=severity, message=message, subsystem=subsystem, retryable=retryable, timestamp=now). | Runs when HealthService.robot.add reaches the expression. | issues.append |
| 83 | retryable=retryable, timestamp=now)) | Statement / continuation | Contributes retryable=retryable, timestamp=now)) to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot.add; effects depend on adjacent lines. | Enclosing construct |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | state = runtime.runtime_state | Assignment / annotation | Updates state from runtime.runtime_state. | Evaluated in HealthService.robot; state changes may affect later calls. | state |
| 86 | if state == RuntimeState.FAILED: | Conditional | Checks state == RuntimeState.FAILED. | Only the matching branch executes in HealthService.robot. | Branch body |
| 87 | add("RUNTIME_FAILED", Severity.ERROR, f"Runtime failed: {runtime.error or 'see the backend log'}", "runtime") | Function or method call | Applies add to 'RUNTIME_FAILED', Severity.ERROR, f'Runtime failed: {runtime.error or 'see the backend log'}', 'runtime'. | Runs when HealthService.robot reaches the expression. | add |
| 88 | elif runtime.error: | Conditional | Checks runtime.error. | Only the matching branch executes in HealthService.robot. | Branch body |
| 89 | add("RUNTIME_REFUSED", Severity.WARN, runtime.error, "runtime") | Function or method call | Applies add to 'RUNTIME_REFUSED', Severity.WARN, runtime.error, 'runtime'. | Runs when HealthService.robot reaches the expression. | add |
| 90 | # A runtime holding process resources (e.g. R1 DDS) that cannot be given | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 91 | # up. An attached runtime's wired paths are a backend property, not an issue. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 92 | if runtime.runtime_loaded and not runtime.releasable and not runtime.adapter_attached: | Conditional | Checks runtime.runtime_loaded and (not runtime.releasable) and (not runtime.adapter_attached). | Only the matching branch executes in HealthService.robot. | Branch body |
| 93 | add("RUNTIME_NOT_RELEASABLE", Severity.INFO, | Function or method call | Applies add to 'RUNTIME_NOT_RELEASABLE', Severity.INFO, f'Runtime cannot be released in this process: {runtime.release_detail}', 'runtime'. | Runs when HealthService.robot reaches the expression. | add |
| 94 | f"Runtime cannot be released in this process: {runtime.release_detail}", "runtime") | Statement / continuation | Contributes f"Runtime cannot be released in this process: {runtime.release_detail}", "runtime") to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 95 | telemetry = runtime.telemetry | Assignment / annotation | Updates telemetry from runtime.telemetry. | Evaluated in HealthService.robot; state changes may affect later calls. | telemetry |
| 96 | if telemetry is not None and telemetry.received and telemetry.stale: | Conditional | Checks telemetry is not None and telemetry.received and telemetry.stale. | Only the matching branch executes in HealthService.robot. | Branch body |
| 97 | add("TELEMETRY_STALE", Severity.WARN, | Function or method call | Applies add to 'TELEMETRY_STALE', Severity.WARN, f'Robot telemetry stale ({telemetry.age_ms} ms old, limit {telemetry.stale_after_ms} ms)', 'telemetry'. | Runs when HealthService.robot reaches the expression. | add |
| 98 | f"Robot telemetry stale ({telemetry.age_ms} ms old, limit {telemetry.stale_after_ms} ms)", | Statement / continuation | Contributes f"Robot telemetry stale ({telemetry.age_ms} ms old, limit {telemetry.stale_after_ms} ms)", to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 99 | "telemetry", retryable=True) | Statement / continuation | Contributes "telemetry", retryable=True) to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 100 | if runtime.selected and not runtime.commands_enabled and descriptor.integration_state not in _STATUS_BY_INTEGRATION: | Conditional | Checks runtime.selected and (not runtime.commands_enabled) and (descriptor.integration_state not in _STATUS_BY_INTEGRATION). | Only the matching branch executes in HealthService.robot. | Branch body |
| 101 | add("COMMANDS_UNAVAILABLE", Severity.INFO, f"Commands unavailable: {runtime.command_block_reason}", "commands", | Function or method call | Applies add to 'COMMANDS_UNAVAILABLE', Severity.INFO, f'Commands unavailable: {runtime.command_block_reason}', 'commands'. | Runs when HealthService.robot reaches the expression. | add |
| 102 | retryable=True) | Statement / continuation | Contributes retryable=True) to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 103 | missing = [c.key for c in capabilities if c.support == "supported" and c.available is False] | Assignment / annotation | Updates missing from [c.key for c in capabilities if c.support == 'supported' and c.available is False]. | Evaluated in HealthService.robot; state changes may affect later calls. | missing |
| 104 | if missing and descriptor.integration_state not in _STATUS_BY_INTEGRATION: | Conditional | Checks missing and descriptor.integration_state not in _STATUS_BY_INTEGRATION. | Only the matching branch executes in HealthService.robot. | Branch body |
| 105 | add("CAPABILITY_UNAVAILABLE", Severity.WARN, f"Supported but unavailable now: {', '.join(missing)}", | Function or method call | Applies add to 'CAPABILITY_UNAVAILABLE', Severity.WARN, f'Supported but unavailable now: {', '.join(missing)}', 'capabilities'. | Runs when HealthService.robot reaches the expression. | add |
| 106 | "capabilities", retryable=True) | Statement / continuation | Contributes "capabilities", retryable=True) to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 107 | pending = [c.key for c in capabilities if c.support == "integration_pending"] | Assignment / annotation | Updates pending from [c.key for c in capabilities if c.support == 'integration_pending']. | Evaluated in HealthService.robot; state changes may affect later calls. | pending |
| 108 | if pending and descriptor.integration_state not in _STATUS_BY_INTEGRATION: | Conditional | Checks pending and descriptor.integration_state not in _STATUS_BY_INTEGRATION. | Only the matching branch executes in HealthService.robot. | Branch body |
| 109 | add("CAPABILITY_INTEGRATION_PENDING", Severity.INFO, f"Not integrated in the dashboard yet: {', '.join(pending)}", | Function or method call | Applies add to 'CAPABILITY_INTEGRATION_PENDING', Severity.INFO, f'Not integrated in the dashboard yet: {', '.join(pending)}', 'capabilities'. | Runs when HealthService.robot reaches the expression. | add |
| 110 | "capabilities") | Statement / continuation | Contributes "capabilities") to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 111 | later = [c.key for c in capabilities if c.support == "test_later"] | Assignment / annotation | Updates later from [c.key for c in capabilities if c.support == 'test_later']. | Evaluated in HealthService.robot; state changes may affect later calls. | later |
| 112 | if later: | Conditional | Checks later. | Only the matching branch executes in HealthService.robot. | Branch body |
| 113 | add("CAPABILITY_TEST_LATER", Severity.INFO, f"Implemented, hardware test later: {', '.join(later)}", | Function or method call | Applies add to 'CAPABILITY_TEST_LATER', Severity.INFO, f'Implemented, hardware test later: {', '.join(later)}', 'capabilities'. | Runs when HealthService.robot reaches the expression. | add |
| 114 | "capabilities") | Statement / continuation | Contributes "capabilities") to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 115 | issues.sort(key=lambda i: _SEVERITY_ORDER.get(i.severity, 9)) | Function or method call | Applies issues.sort to the configured arguments. | Runs when HealthService.robot reaches the expression. | issues.sort |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | status = _STATUS_BY_INTEGRATION.get(descriptor.integration_state) or RobotSummaryState(runtime.connection_state.value) | Assignment / annotation | Updates status from _STATUS_BY_INTEGRATION.get(descriptor.integration_state) or RobotSummaryState(runtime.connection_state.value). | Evaluated in HealthService.robot; state changes may affect later calls. | status |
| 118 | connection = runtime.connection_state | Assignment / annotation | Updates connection from runtime.connection_state. | Evaluated in HealthService.robot; state changes may affect later calls. | connection |
| 119 | if state == RuntimeState.FAILED or connection == ConnectionState.ERROR or any(i.severity in _FAULT for i in issues): | Conditional | Checks state == RuntimeState.FAILED or connection == ConnectionState.ERROR or any((i.severity in _FAULT for i in issues)). | Only the matching branch executes in HealthService.robot. | Branch body |
| 120 | level = HealthLevel.UNHEALTHY | Assignment / annotation | Updates level from HealthLevel.UNHEALTHY. | Evaluated in HealthService.robot; state changes may affect later calls. | level |
| 121 | elif ( | Conditional | Checks descriptor.integration_state in _STATUS_BY_INTEGRATION or state != RuntimeState.RUNNING or connection in _UNKNOWN_LINKS. | Only the matching branch executes in HealthService.robot. | Branch body |
| 122 | descriptor.integration_state in _STATUS_BY_INTEGRATION | Statement / continuation | Contributes descriptor.integration_state in _STATUS_BY_INTEGRATION to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 123 | or state != RuntimeState.RUNNING | Statement / continuation | Contributes or state != RuntimeState.RUNNING to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 124 | or connection in _UNKNOWN_LINKS | Statement / continuation | Contributes or connection in _UNKNOWN_LINKS to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 125 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 126 | level = HealthLevel.UNKNOWN | Assignment / annotation | Updates level from HealthLevel.UNKNOWN. | Evaluated in HealthService.robot; state changes may affect later calls. | level |
| 127 | elif connection in _DEGRADED_LINKS or missing: | Conditional | Checks connection in _DEGRADED_LINKS or missing. | Only the matching branch executes in HealthService.robot. | Branch body |
| 128 | level = HealthLevel.DEGRADED | Assignment / annotation | Updates level from HealthLevel.DEGRADED. | Evaluated in HealthService.robot; state changes may affect later calls. | level |
| 129 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 130 | level = HealthLevel.HEALTHY | Assignment / annotation | Updates level from HealthLevel.HEALTHY. | Evaluated in HealthService.robot; state changes may affect later calls. | level |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | return RobotHealthSnapshot( | Return | Exits with RobotHealthSnapshot(robot_id=runtime.robot_id, server_time=now, name=descriptor.name, integration_state=descriptor.integration_state, selectable…. | Control and any result return to the caller. | Caller |
| 133 | robot_id=runtime.robot_id, | Statement / continuation | Contributes robot_id=runtime.robot_id, to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 134 | server_time=now, | Statement / continuation | Contributes server_time=now, to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 135 | name=descriptor.name, | Statement / continuation | Contributes name=descriptor.name, to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 136 | integration_state=descriptor.integration_state, | Statement / continuation | Contributes integration_state=descriptor.integration_state, to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 137 | selectable=descriptor.selectable, | Statement / continuation | Contributes selectable=descriptor.selectable, to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 138 | selected=runtime.selected, | Statement / continuation | Contributes selected=runtime.selected, to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 139 | status=status, | Statement / continuation | Contributes status=status, to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 140 | level=level, | Statement / continuation | Contributes level=level, to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 141 | detail=runtime.detail, | Statement / continuation | Contributes detail=runtime.detail, to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 142 | runtime=runtime, | Statement / continuation | Contributes runtime=runtime, to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 143 | capabilities=capabilities, | Statement / continuation | Contributes capabilities=capabilities, to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 144 | issues=issues, | Statement / continuation | Contributes issues=issues, to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 145 | extensions=evidence.extensions, | Statement / continuation | Contributes extensions=evidence.extensions, to the surrounding expression, declaration or configuration. | Interpreted in HealthService.robot; effects depend on adjacent lines. | Enclosing construct |
| 146 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | def robots(self) -&gt; list[RobotHealthSnapshot]: | Function definition | Binds robots with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | robots |
| 149 | return [self.robot(descriptor.id) for descriptor in self._registry.list()] | Return | Exits with [self.robot(descriptor.id) for descriptor in self._registry.list()]. | Control and any result return to the caller. | Caller |

<a id="f-5f28f4e9287103"></a>

#### 10.348 Booster_T2/dashboard/backend/app/services/host_stats.py

- Package and format — · python · dashboard Python service. 146 lines.
- Role Load of the computer the dashboard runs on (Sensors page, Compute)..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/dashboard/backend/app/services/container.py](#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/app/services/sensor_service.py](part_043.md#f-f7dfd55466d734), [Booster_T2/dashboard/backend/tests/test_sensors_complete.py](part_049.md#f-35c243341a7fc0).
- Definitions HostReading L28, _cpu_ticks L47, _memory L58, _cpu_temperature L71, _gpu L86, HostStats L110, num L99, __init__ L111, reading L121, _sample L129.

**Original source with line numbers**

```python
    1  """Load of the computer the dashboard runs on (Sensors page, Compute).
    2  
    3  Robots do not publish their own CPU / GPU load to the dashboard, so the
    4  Compute group shows this workstation instead, labelled as such: CPU and
    5  memory from /proc (Linux), the GPU from ``nvidia-smi`` when present, and
    6  the perception worker's own CPU share (it is often the biggest user).
    7  Sampled at most every SAMPLE_S; a value the computer does not expose is
    8  None (WSL has no CPU temperature, for example).
    9  """
   10  
   11  from __future__ import annotations
   12  
   13  import os
   14  import shutil
   15  import socket
   16  import subprocess
   17  import threading
   18  import time
   19  from dataclasses import dataclass, field
   20  from pathlib import Path
   21  from typing import Callable, Optional
   22  
   23  SAMPLE_S = 2.0
   24  GPU_TIMEOUT_S = 3.0
   25  
   26  
   27  @dataclass
   28  class HostReading:
   29      host: str
   30      cpu_percent: Optional[float] = None
   31      cpu_cores: Optional[int] = None
   32      load_1m: Optional[float] = None
   33      memory_percent: Optional[float] = None
   34      memory_used_gb: Optional[float] = None
   35      memory_total_gb: Optional[float] = None
   36      cpu_temperature_c: Optional[float] = None
   37      gpu_name: Optional[str] = None
   38      gpu_percent: Optional[float] = None
   39      gpu_memory_percent: Optional[float] = None
   40      gpu_temperature_c: Optional[float] = None
   41      # Share of one CPU core used by the perception worker (100 = one core), None when it is not running.
   42      perception_cpu_percent: Optional[float] = None
   43      taken_at: float = field(default_factory=time.time)  # epoch seconds
   44      error: Optional[str] = None
   45  
   46  
   47  def _cpu_ticks(proc: Path) -> Optional[tuple[int, int]]:
   48      """(busy, total) jiffies of all CPUs from /proc/stat."""
   49      try:
   50          first = (proc / "stat").read_text().splitlines()[0].split()
   51      except (OSError, IndexError):
   52          return None
   53      values = [int(v) for v in first[1:9]]
   54      idle = values[3] + values[4]  # idle + iowait
   55      return sum(values) - idle, sum(values)
   56  
   57  
   58  def _memory(proc: Path) -> tuple[Optional[float], Optional[float], Optional[float]]:
   59      """(percent used, used GB, total GB) from /proc/meminfo."""
   60      try:
   61          info = {line.split(":")[0]: int(line.split()[1]) for line in (proc / "meminfo").read_text().splitlines() if ":" in line}
   62      except (OSError, ValueError, IndexError):
   63          return None, None, None
   64      total, available = info.get("MemTotal"), info.get("MemAvailable")
   65      if not total or available is None:
   66          return None, None, None
   67      used = total - available
   68      return round(100.0 * used / total, 1), round(used / 1048576, 1), round(total / 1048576, 1)
   69  
   70  
   71  def _cpu_temperature(sys_root: Path) -> Optional[float]:
   72      """The hottest CPU-like thermal zone (x86_pkg_temp, cpu, soc), None when the computer exposes none."""
   73      best: Optional[float] = None
   74      for zone in sorted((sys_root / "class" / "thermal").glob("thermal_zone*")):
   75          try:
   76              kind = (zone / "type").read_text().strip().lower()
   77              if not any(k in kind for k in ("cpu", "x86_pkg", "soc", "acpitz")):
   78                  continue
   79              celsius = int((zone / "temp").read_text().strip()) / 1000.0
   80          except (OSError, ValueError):
   81              continue
   82          best = celsius if best is None else max(best, celsius)
   83      return round(best, 1) if best is not None else None
   84  
   85  
   86  def _gpu(nvidia_smi: Optional[str]) -> tuple[Optional[str], Optional[float], Optional[float], Optional[float]]:
   87      """(name, utilization %, memory %, temperature °C) of the first NVIDIA GPU."""
   88      if not nvidia_smi:
   89          return None, None, None, None
   90      try:
   91          out = subprocess.run(
   92              [nvidia_smi, "--query-gpu=name,utilization.gpu,memory.used,memory.total,temperature.gpu", "--format=csv,noheader,nounits"],
   93              capture_output=True, text=True, timeout=GPU_TIMEOUT_S, check=True,
   94          ).stdout.splitlines()[0]
   95          name, util, used, total, temp = (part.strip() for part in out.split(","))
   96      except (OSError, subprocess.SubprocessError, ValueError, IndexError):
   97          return None, None, None, None
   98  
   99      def num(text: str) -> Optional[float]:
  100          try:
  101              return float(text)
  102          except ValueError:
  103              return None
  104  
  105      used_mb, total_mb = num(used), num(total)
  106      memory = round(100.0 * used_mb / total_mb, 1) if used_mb is not None and total_mb else None
  107      return name, num(util), memory, num(temp)
  108  
  109  
  110  class HostStats:
  111      def __init__(self, perception_cpu: Optional[Callable[[], Optional[float]]] = None, proc: str = "/proc", sys_root: str = "/sys",
  112                   nvidia_smi: Optional[str] = "auto") -> None:
  113          self._proc, self._sys = Path(proc), Path(sys_root)
  114          self._nvidia_smi = shutil.which("nvidia-smi") if nvidia_smi == "auto" else nvidia_smi
  115          self._perception_cpu = perception_cpu
  116          self._host = socket.gethostname()
  117          self._lock = threading.Lock()
  118          self._last: Optional[HostReading] = None
  119          self._ticks = _cpu_ticks(self._proc)
  120  
  121      def reading(self) -> HostReading:
  122          """The latest sample, refreshed when older than SAMPLE_S."""
  123          with self._lock:
  124              if self._last is not None and time.time() - self._last.taken_at < SAMPLE_S:
  125                  return self._last
  126              self._last = self._sample()
  127              return self._last
  128  
  129      def _sample(self) -> HostReading:
  130          r = HostReading(host=self._host, cpu_cores=os.cpu_count())
  131          ticks = _cpu_ticks(self._proc)
  132          if ticks is not None and self._ticks is not None and ticks[1] > self._ticks[1]:
  133              r.cpu_percent = round(100.0 * (ticks[0] - self._ticks[0]) / (ticks[1] - self._ticks[1]), 1)
  134          self._ticks = ticks
  135          try:
  136              r.load_1m = round(os.getloadavg()[0], 2)
  137          except OSError:
  138              pass
  139          r.memory_percent, r.memory_used_gb, r.memory_total_gb = _memory(self._proc)
  140          r.cpu_temperature_c = _cpu_temperature(self._sys)
  141          r.gpu_name, r.gpu_percent, r.gpu_memory_percent, r.gpu_temperature_c = _gpu(self._nvidia_smi)
  142          if self._perception_cpu is not None:
  143              r.perception_cpu_percent = self._perception_cpu()
  144          if r.cpu_percent is None and r.memory_percent is None:
  145              r.error = f"{self._proc} does not expose CPU / memory load on this computer"
  146          return r
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Load of the computer the dashboard runs on (Sensors page, Compute). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Robots do not publish their own CPU / GPU load to the dashboard, so the | Statement / continuation | Contributes Robots do not publish their own CPU / GPU load to the dashboard, so the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | Compute group shows this workstation instead, labelled as such: CPU and | Statement / continuation | Contributes Compute group shows this workstation instead, labelled as such: CPU and to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | memory from /proc (Linux), the GPU from ``nvidia-smi`` when present, and | Statement / continuation | Contributes memory from /proc (Linux), the GPU from ``nvidia-smi`` when present, and to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | the perception worker's own CPU share (it is often the biggest user). | Statement / continuation | Contributes the perception worker's own CPU share (it is often the biggest user). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | Sampled at most every SAMPLE_S; a value the computer does not expose is | Statement / continuation | Contributes Sampled at most every SAMPLE_S; a value the computer does not expose is to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | None (WSL has no CPU temperature, for example). | Statement / continuation | Contributes None (WSL has no CPU temperature, for example). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | import shutil | Python import | import shutil | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | import socket | Python import | import socket | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | import subprocess | Python import | import subprocess | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from dataclasses import dataclass, field | Python import | from dataclasses import dataclass, field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from typing import Callable, Optional | Python import | from typing import Callable, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | SAMPLE_S = 2.0 | Assignment / annotation | Updates SAMPLE_S from 2.0. | Evaluated in module / file scope; state changes may affect later calls. | SAMPLE_S |
| 24 | GPU_TIMEOUT_S = 3.0 | Assignment / annotation | Updates GPU_TIMEOUT_S from 3.0. | Evaluated in module / file scope; state changes may affect later calls. | GPU_TIMEOUT_S |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | @dataclass | Statement / continuation | Contributes @dataclass to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | class HostReading: | Class definition | Binds HostReading with bases object. | Class body is evaluated when the definition is reached. | HostReading |
| 29 | host: str | Assignment / annotation | Updates host from (annotation only). | Evaluated in HostReading; state changes may affect later calls. | host |
| 30 | cpu_percent: Optional[float] = None | Assignment / annotation | Updates cpu_percent from None. | Evaluated in HostReading; state changes may affect later calls. | cpu_percent |
| 31 | cpu_cores: Optional[int] = None | Assignment / annotation | Updates cpu_cores from None. | Evaluated in HostReading; state changes may affect later calls. | cpu_cores |
| 32 | load_1m: Optional[float] = None | Assignment / annotation | Updates load_1m from None. | Evaluated in HostReading; state changes may affect later calls. | load_1m |
| 33 | memory_percent: Optional[float] = None | Assignment / annotation | Updates memory_percent from None. | Evaluated in HostReading; state changes may affect later calls. | memory_percent |
| 34 | memory_used_gb: Optional[float] = None | Assignment / annotation | Updates memory_used_gb from None. | Evaluated in HostReading; state changes may affect later calls. | memory_used_gb |
| 35 | memory_total_gb: Optional[float] = None | Assignment / annotation | Updates memory_total_gb from None. | Evaluated in HostReading; state changes may affect later calls. | memory_total_gb |
| 36 | cpu_temperature_c: Optional[float] = None | Assignment / annotation | Updates cpu_temperature_c from None. | Evaluated in HostReading; state changes may affect later calls. | cpu_temperature_c |
| 37 | gpu_name: Optional[str] = None | Assignment / annotation | Updates gpu_name from None. | Evaluated in HostReading; state changes may affect later calls. | gpu_name |
| 38 | gpu_percent: Optional[float] = None | Assignment / annotation | Updates gpu_percent from None. | Evaluated in HostReading; state changes may affect later calls. | gpu_percent |
| 39 | gpu_memory_percent: Optional[float] = None | Assignment / annotation | Updates gpu_memory_percent from None. | Evaluated in HostReading; state changes may affect later calls. | gpu_memory_percent |
| 40 | gpu_temperature_c: Optional[float] = None | Assignment / annotation | Updates gpu_temperature_c from None. | Evaluated in HostReading; state changes may affect later calls. | gpu_temperature_c |
| 41 | # Share of one CPU core used by the perception worker (100 = one core), None when it is not running. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 42 | perception_cpu_percent: Optional[float] = None | Assignment / annotation | Updates perception_cpu_percent from None. | Evaluated in HostReading; state changes may affect later calls. | perception_cpu_percent |
| 43 | taken_at: float = field(default_factory=time.time)  # epoch seconds | Assignment / annotation | Updates taken_at from field(default_factory=time.time). | Evaluated in HostReading; state changes may affect later calls. | taken_at |
| 44 | error: Optional[str] = None | Assignment / annotation | Updates error from None. | Evaluated in HostReading; state changes may affect later calls. | error |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | def _cpu_ticks(proc: Path) -&gt; Optional[tuple[int, int]]: | Function definition | Binds _cpu_ticks with arguments proc: Path . | Defines the callable during module or class initialization; body runs on invocation. | _cpu_ticks |
| 48 | """(busy, total) jiffies of all CPUs from /proc/stat.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 49 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in _cpu_ticks; effects depend on adjacent lines. | Enclosing construct |
| 50 | first = (proc / "stat").read_text().splitlines()[0].split() | API call | Invokes (proc / 'stat').read_text with the resolved arguments. | (proc / 'stat').read_text. Runs in _cpu_ticks. | (proc / 'stat').read_text |
| 51 | except (OSError, IndexError): | Statement / continuation | Contributes except (OSError, IndexError): to the surrounding expression, declaration or configuration. | Interpreted in _cpu_ticks; effects depend on adjacent lines. | Enclosing construct |
| 52 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 53 | values = [int(v) for v in first[1:9]] | Assignment / annotation | Updates values from [int(v) for v in first[1:9]]. | Evaluated in _cpu_ticks; state changes may affect later calls. | values |
| 54 | idle = values[3] + values[4]  # idle + iowait | Assignment / annotation | Updates idle from values[3] + values[4]. | Evaluated in _cpu_ticks; state changes may affect later calls. | idle |
| 55 | return sum(values) - idle, sum(values) | Return | Exits with (sum(values) - idle, sum(values)). | Control and any result return to the caller. | Caller |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | def _memory(proc: Path) -&gt; tuple[Optional[float], Optional[float], Optional[float]]: | Function definition | Binds _memory with arguments proc: Path . | Defines the callable during module or class initialization; body runs on invocation. | _memory |
| 59 | """(percent used, used GB, total GB) from /proc/meminfo.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 60 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in _memory; effects depend on adjacent lines. | Enclosing construct |
| 61 | info = {line.split(":")[0]: int(line.split()[1]) for line in (proc / "meminfo").read_text().splitlines() if ":" in line} | API call | Invokes (proc / 'meminfo').read_text with the resolved arguments. | (proc / 'meminfo').read_text. Runs in _memory. | (proc / 'meminfo').read_text |
| 62 | except (OSError, ValueError, IndexError): | Statement / continuation | Contributes except (OSError, ValueError, IndexError): to the surrounding expression, declaration or configuration. | Interpreted in _memory; effects depend on adjacent lines. | Enclosing construct |
| 63 | return None, None, None | Return | Exits with (None, None, None). | Control and any result return to the caller. | Caller |
| 64 | total, available = info.get("MemTotal"), info.get("MemAvailable") | Assignment / annotation | Updates (total, available) from (info.get('MemTotal'), info.get('MemAvailable')). | Evaluated in _memory; state changes may affect later calls. | (total, available) |
| 65 | if not total or available is None: | Conditional | Checks not total or available is None. | Only the matching branch executes in _memory. | Branch body |
| 66 | return None, None, None | Return | Exits with (None, None, None). | Control and any result return to the caller. | Caller |
| 67 | used = total - available | Assignment / annotation | Updates used from total - available. | Evaluated in _memory; state changes may affect later calls. | used |
| 68 | return round(100.0 * used / total, 1), round(used / 1048576, 1), round(total / 1048576, 1) | Return | Exits with (round(100.0 * used / total, 1), round(used / 1048576, 1), round(total / 1048576, 1)). | Control and any result return to the caller. | Caller |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | def _cpu_temperature(sys_root: Path) -&gt; Optional[float]: | Function definition | Binds _cpu_temperature with arguments sys_root: Path . | Defines the callable during module or class initialization; body runs on invocation. | _cpu_temperature |
| 72 | """The hottest CPU-like thermal zone (x86_pkg_temp, cpu, soc), None when the computer exposes none.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 73 | best: Optional[float] = None | Assignment / annotation | Updates best from None. | Evaluated in _cpu_temperature; state changes may affect later calls. | best |
| 74 | for zone in sorted((sys_root / "class" / "thermal").glob("thermal_zone*")): | Iteration | Binds zone for members of sorted((sys_root / 'class' / 'thermal').glob('thermal_zone*')). | Repeats the enclosed operations in _cpu_temperature. | Loop body |
| 75 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in _cpu_temperature; effects depend on adjacent lines. | Enclosing construct |
| 76 | kind = (zone / "type").read_text().strip().lower() | API call | Invokes (zone / 'type').read_text with the resolved arguments. | (zone / 'type').read_text. Runs in _cpu_temperature. | (zone / 'type').read_text |
| 77 | if not any(k in kind for k in ("cpu", "x86_pkg", "soc", "acpitz")): | Conditional | Checks not any((k in kind for k in ('cpu', 'x86_pkg', 'soc', 'acpitz'))). | Only the matching branch executes in _cpu_temperature. | Branch body |
| 78 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in _cpu_temperature; effects depend on adjacent lines. | Enclosing construct |
| 79 | celsius = int((zone / "temp").read_text().strip()) / 1000.0 | API call | Invokes (zone / 'temp').read_text with the resolved arguments. | (zone / 'temp').read_text. Runs in _cpu_temperature. | (zone / 'temp').read_text |
| 80 | except (OSError, ValueError): | Statement / continuation | Contributes except (OSError, ValueError): to the surrounding expression, declaration or configuration. | Interpreted in _cpu_temperature; effects depend on adjacent lines. | Enclosing construct |
| 81 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in _cpu_temperature; effects depend on adjacent lines. | Enclosing construct |
| 82 | best = celsius if best is None else max(best, celsius) | Assignment / annotation | Updates best from celsius if best is None else max(best, celsius). | Evaluated in _cpu_temperature; state changes may affect later calls. | best |
| 83 | return round(best, 1) if best is not None else None | Return | Exits with round(best, 1) if best is not None else None. | Control and any result return to the caller. | Caller |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | def _gpu(nvidia_smi: Optional[str]) -&gt; tuple[Optional[str], Optional[float], Optional[float], Optional[float]]: | Function definition | Binds _gpu with arguments nvidia_smi: Optional[str] . | Defines the callable during module or class initialization; body runs on invocation. | _gpu |
| 87 | """(name, utilization %, memory %, temperature °C) of the first NVIDIA GPU.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 88 | if not nvidia_smi: | Conditional | Checks not nvidia_smi. | Only the matching branch executes in _gpu. | Branch body |
| 89 | return None, None, None, None | Return | Exits with (None, None, None, None). | Control and any result return to the caller. | Caller |
| 90 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in _gpu; effects depend on adjacent lines. | Enclosing construct |
| 91 | out = subprocess.run( | API call | Invokes subprocess.run with the resolved arguments. | [nvidia_smi, '--query-gpu=name,utilization.gpu,memory.used,memory.total,temperature.gpu', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=GPU_TIMEOU…. Runs in _gpu. | subprocess.run |
| 92 | [nvidia_smi, "--query-gpu=name,utilization.gpu,memory.used,memory.total,temperature.gpu", "--format=csv,noheader,nounits"], | Statement / continuation | Contributes [nvidia_smi, "--query-gpu=name,utilization.gpu,memory.used,memory.total,temperature.gpu", "--format=csv,noheader,nounits"], to the surrounding expression, declaration or configuration. | Interpreted in _gpu; effects depend on adjacent lines. | Enclosing construct |
| 93 | capture_output=True, text=True, timeout=GPU_TIMEOUT_S, check=True, | Statement / continuation | Contributes capture_output=True, text=True, timeout=GPU_TIMEOUT_S, check=True, to the surrounding expression, declaration or configuration. | Interpreted in _gpu; effects depend on adjacent lines. | Enclosing construct |
| 94 | ).stdout.splitlines()[0] | Statement / continuation | Contributes ).stdout.splitlines()[0] to the surrounding expression, declaration or configuration. | Interpreted in _gpu; effects depend on adjacent lines. | Enclosing construct |
| 95 | name, util, used, total, temp = (part.strip() for part in out.split(",")) | Assignment / annotation | Updates (name, util, used, total, temp) from (part.strip() for part in out.split(',')). | Evaluated in _gpu; state changes may affect later calls. | (name, util, used, total, temp) |
| 96 | except (OSError, subprocess.SubprocessError, ValueError, IndexError): | Statement / continuation | Contributes except (OSError, subprocess.SubprocessError, ValueError, IndexError): to the surrounding expression, declaration or configuration. | Interpreted in _gpu; effects depend on adjacent lines. | Enclosing construct |
| 97 | return None, None, None, None | Return | Exits with (None, None, None, None). | Control and any result return to the caller. | Caller |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | def num(text: str) -&gt; Optional[float]: | Function definition | Binds num with arguments text: str . | Defines the callable during module or class initialization; body runs on invocation. | num |
| 100 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in _gpu.num; effects depend on adjacent lines. | Enclosing construct |
| 101 | return float(text) | Return | Exits with float(text). | Control and any result return to the caller. | Caller |
| 102 | except ValueError: | Statement / continuation | Contributes except ValueError: to the surrounding expression, declaration or configuration. | Interpreted in _gpu.num; effects depend on adjacent lines. | Enclosing construct |
| 103 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | used_mb, total_mb = num(used), num(total) | Assignment / annotation | Updates (used_mb, total_mb) from (num(used), num(total)). | Evaluated in _gpu; state changes may affect later calls. | (used_mb, total_mb) |
| 106 | memory = round(100.0 * used_mb / total_mb, 1) if used_mb is not None and total_mb else None | Assignment / annotation | Updates memory from round(100.0 * used_mb / total_mb, 1) if used_mb is not None and total_mb else None. | Evaluated in _gpu; state changes may affect later calls. | memory |
| 107 | return name, num(util), memory, num(temp) | Return | Exits with (name, num(util), memory, num(temp)). | Control and any result return to the caller. | Caller |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | class HostStats: | Class definition | Binds HostStats with bases object. | Class body is evaluated when the definition is reached. | HostStats |
| 111 | def __init__(self, perception_cpu: Optional[Callable[[], Optional[float]]] = None, proc: str = "/proc", sys_root: str = "/sys", | Function definition | Binds __init__ with arguments self, perception_cpu: Optional[Callable[[], Optional[float]]]=None, proc: str='/proc', sys_root: str='/sys', nvidia_smi: Optional… . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 112 | nvidia_smi: Optional[str] = "auto") -&gt; None: | Statement / continuation | Contributes nvidia_smi: Optional[str] = "auto") -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in HostStats.__init__; effects depend on adjacent lines. | Enclosing construct |
| 113 | self._proc, self._sys = Path(proc), Path(sys_root) | Assignment / annotation | Updates (self._proc, self._sys) from (Path(proc), Path(sys_root)). | Evaluated in HostStats.__init__; state changes may affect later calls. | (self._proc, self._sys) |
| 114 | self._nvidia_smi = shutil.which("nvidia-smi") if nvidia_smi == "auto" else nvidia_smi | Assignment / annotation | Updates self._nvidia_smi from shutil.which('nvidia-smi') if nvidia_smi == 'auto' else nvidia_smi. | Evaluated in HostStats.__init__; state changes may affect later calls. | self._nvidia_smi |
| 115 | self._perception_cpu = perception_cpu | Assignment / annotation | Updates self._perception_cpu from perception_cpu. | Evaluated in HostStats.__init__; state changes may affect later calls. | self._perception_cpu |
| 116 | self._host = socket.gethostname() | Assignment / annotation | Updates self._host from socket.gethostname(). | Evaluated in HostStats.__init__; state changes may affect later calls. | self._host |
| 117 | self._lock = threading.Lock() | Assignment / annotation | Updates self._lock from threading.Lock(). | Evaluated in HostStats.__init__; state changes may affect later calls. | self._lock |
| 118 | self._last: Optional[HostReading] = None | Assignment / annotation | Updates self._last from None. | Evaluated in HostStats.__init__; state changes may affect later calls. | self._last |
| 119 | self._ticks = _cpu_ticks(self._proc) | Assignment / annotation | Updates self._ticks from _cpu_ticks(self._proc). | Evaluated in HostStats.__init__; state changes may affect later calls. | self._ticks |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | def reading(self) -&gt; HostReading: | Function definition | Binds reading with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | reading |
| 122 | """The latest sample, refreshed when older than SAMPLE_S.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 123 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 124 | if self._last is not None and time.time() - self._last.taken_at &lt; SAMPLE_S: | Conditional | Checks self._last is not None and time.time() - self._last.taken_at &lt; SAMPLE_S. | Only the matching branch executes in HostStats.reading. | Branch body |
| 125 | return self._last | Return | Exits with self._last. | Control and any result return to the caller. | Caller |
| 126 | self._last = self._sample() | Assignment / annotation | Updates self._last from self._sample(). | Evaluated in HostStats.reading; state changes may affect later calls. | self._last |
| 127 | return self._last | Return | Exits with self._last. | Control and any result return to the caller. | Caller |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | def _sample(self) -&gt; HostReading: | Function definition | Binds _sample with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _sample |
| 130 | r = HostReading(host=self._host, cpu_cores=os.cpu_count()) | Assignment / annotation | Updates r from HostReading(host=self._host, cpu_cores=os.cpu_count()). | Evaluated in HostStats._sample; state changes may affect later calls. | r |
| 131 | ticks = _cpu_ticks(self._proc) | Assignment / annotation | Updates ticks from _cpu_ticks(self._proc). | Evaluated in HostStats._sample; state changes may affect later calls. | ticks |
| 132 | if ticks is not None and self._ticks is not None and ticks[1] &gt; self._ticks[1]: | Conditional | Checks ticks is not None and self._ticks is not None and (ticks[1] &gt; self._ticks[1]). | Only the matching branch executes in HostStats._sample. | Branch body |
| 133 | r.cpu_percent = round(100.0 * (ticks[0] - self._ticks[0]) / (ticks[1] - self._ticks[1]), 1) | Assignment / annotation | Updates r.cpu_percent from round(100.0 * (ticks[0] - self._ticks[0]) / (ticks[1] - self._ticks[1]), 1). | Evaluated in HostStats._sample; state changes may affect later calls. | r.cpu_percent |
| 134 | self._ticks = ticks | Assignment / annotation | Updates self._ticks from ticks. | Evaluated in HostStats._sample; state changes may affect later calls. | self._ticks |
| 135 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in HostStats._sample; effects depend on adjacent lines. | Enclosing construct |
| 136 | r.load_1m = round(os.getloadavg()[0], 2) | Assignment / annotation | Updates r.load_1m from round(os.getloadavg()[0], 2). | Evaluated in HostStats._sample; state changes may affect later calls. | r.load_1m |
| 137 | except OSError: | Statement / continuation | Contributes except OSError: to the surrounding expression, declaration or configuration. | Interpreted in HostStats._sample; effects depend on adjacent lines. | Enclosing construct |
| 138 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 | r.memory_percent, r.memory_used_gb, r.memory_total_gb = _memory(self._proc) | Assignment / annotation | Updates (r.memory_percent, r.memory_used_gb, r.memory_total_gb) from _memory(self._proc). | Evaluated in HostStats._sample; state changes may affect later calls. | (r.memory_percent, r.memory_used_gb, r.memory_total_gb) |
| 140 | r.cpu_temperature_c = _cpu_temperature(self._sys) | Assignment / annotation | Updates r.cpu_temperature_c from _cpu_temperature(self._sys). | Evaluated in HostStats._sample; state changes may affect later calls. | r.cpu_temperature_c |
| 141 | r.gpu_name, r.gpu_percent, r.gpu_memory_percent, r.gpu_temperature_c = _gpu(self._nvidia_smi) | Assignment / annotation | Updates (r.gpu_name, r.gpu_percent, r.gpu_memory_percent, r.gpu_temperature_c) from _gpu(self._nvidia_smi). | Evaluated in HostStats._sample; state changes may affect later calls. | (r.gpu_name, r.gpu_percent, r.gpu_memory_percent, r.gpu_temperature_c) |
| 142 | if self._perception_cpu is not None: | Conditional | Checks self._perception_cpu is not None. | Only the matching branch executes in HostStats._sample. | Branch body |
| 143 | r.perception_cpu_percent = self._perception_cpu() | Assignment / annotation | Updates r.perception_cpu_percent from self._perception_cpu(). | Evaluated in HostStats._sample; state changes may affect later calls. | r.perception_cpu_percent |
| 144 | if r.cpu_percent is None and r.memory_percent is None: | Conditional | Checks r.cpu_percent is None and r.memory_percent is None. | Only the matching branch executes in HostStats._sample. | Branch body |
| 145 | r.error = f"{self._proc} does not expose CPU / memory load on this computer" | Assignment / annotation | Updates r.error from f'{self._proc} does not expose CPU / memory load on this computer'. | Evaluated in HostStats._sample; state changes may affect later calls. | r.error |
| 146 | return r | Return | Exits with r. | Control and any result return to the caller. | Caller |

<a id="f-afb0771dfa2198"></a>

#### 10.349 Booster_T2/dashboard/backend/app/services/log_service.py

- Package and format — · python · dashboard Python service. 171 lines.
- Role In-memory dashboard event and audit log (Stages 03, 30)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/api.py](part_036.md#f-6852b624744493), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/services/redaction.py](part_042.md#f-a1968bc3de98d2).
- Referenced by [Booster_T2/dashboard/backend/app/api/logs.py](part_035.md#f-b520422061b48a), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_service.py](part_038.md#f-7eab64a7f8a71c), [Booster_T2/dashboard/backend/app/robots/booster_t2/teleop_service.py](part_039.md#f-bc0c236ff9ecd0), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/services/container.py](#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/app/services/faces_service.py](#f-b0fda48646630d), [Booster_T2/dashboard/backend/app/services/manipulation_service.py](#f-239bf91edc95b3), [Booster_T2/dashboard/backend/app/services/mapping_runtime.py](part_042.md#f-2440b3d56f8622), [Booster_T2/dashboard/backend/app/services/navigation_service.py](part_042.md#f-9d557791aeca0c), [Booster_T2/dashboard/backend/app/services/perception_runtime.py](part_042.md#f-0460ab3b35e176), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/dashboard/backend/app/services/telemetry_hub.py](part_043.md#f-6c8306be2be8bc), [Booster_T2/dashboard/backend/tests/test_adapter_framework.py](part_044.md#f-f44f6f78f595d2), [Booster_T2/dashboard/backend/tests/test_api.py](part_045.md#f-c341c5e24800af), [Booster_T2/dashboard/backend/tests/test_command_target_guard.py](part_045.md#f-14d35e15cdc0cb), [Booster_T2/dashboard/backend/tests/test_dual_robot_mock.py](part_046.md#f-2204ad9ee78e70), [Booster_T2/dashboard/backend/tests/test_faces.py](part_046.md#f-ca7c0f7e2297ba), [Booster_T2/dashboard/backend/tests/test_logs.py](part_046.md#f-d25f2cec02585e), [Booster_T2/dashboard/backend/tests/test_mapping_runtime.py](part_047.md#f-2a3d1defa9b48d), [Booster_T2/dashboard/backend/tests/test_perception_runtime.py](part_047.md#f-324632eb29fb07), [Booster_T2/dashboard/backend/tests/test_runtime_manager.py](part_048.md#f-f899ae9bc4ab3b), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575), [Booster_T2/dashboard/backend/tests/test_unitree_motion_path.py](part_049.md#f-1fb4642e4e0ae4).
- Definitions _bounded_details L46, LogService L56, LogServiceHandler L152, __init__ L57, add L62, last_seq L103, query L107, __init__ L161, emit L165, keep L134.

**Original source with line numbers**

```python
    1  """In-memory dashboard event and audit log (Stages 03, 30).
    2  
    3  A bounded ring buffer (``capacity``, default 2000) of dashboard events: link
    4  changes, runtime transitions, forwarded and refused commands, AI tasks,
    5  replay imports, backend warnings. It is a view for operators, not the
    6  project's telemetry log: the C++ TelemetryLogger remains the record of truth,
    7  and nothing here is written to disk: **entries are lost on restart** and the
    8  oldest are dropped when the buffer is full. The frontend's "clear view" only
    9  hides entries locally.
   10  
   11  Stage 30: entries carry optional structure (robot, category, code,
   12  request / task / session ids, execution mode, source, details). The robot is
   13  set by the code that knows it, never from the active selection. Messages and
   14  details are redacted (``app.services.redaction``) before they are stored.
   15  Queries are bounded and ordered by ``seq`` ascending (``seq`` is unique and
   16  increasing, so equal timestamps never reorder).
   17  """
   18  
   19  from __future__ import annotations
   20  
   21  import json
   22  import logging
   23  import threading
   24  import time
   25  from collections import deque
   26  from typing import Any, Optional
   27  
   28  from app.models.api import LogEntry
   29  from app.models.status import Severity
   30  from app.services.redaction import redact, redact_text
   31  
   32  SEVERITY_ORDER = {
   33      Severity.DEBUG: 0,
   34      Severity.INFO: 1,
   35      Severity.WARN: 2,
   36      Severity.ERROR: 3,
   37      Severity.CRITICAL: 4,
   38  }
   39  MAX_QUERY = 2000
   40  MAX_MESSAGE = 2000
   41  MAX_DETAILS_BYTES = 4096
   42  # robot_id filter value for entries that belong to no robot.
   43  GLOBAL = "global"
   44  
   45  
   46  def _bounded_details(details: Optional[dict[str, Any]]) -> dict[str, Any]:
   47      if not details:
   48          return {}
   49      clean = redact(details)
   50      text = json.dumps(clean, default=str)
   51      if len(text) > MAX_DETAILS_BYTES:
   52          return {"truncated": True, "size": len(text)}
   53      return json.loads(text)
   54  
   55  
   56  class LogService:
   57      def __init__(self, capacity: int) -> None:
   58          self._lock = threading.Lock()
   59          self._entries: deque[LogEntry] = deque(maxlen=capacity)
   60          self._seq = 0
   61  
   62      def add(
   63          self,
   64          severity: Severity,
   65          subsystem: str,
   66          message: str,
   67          *,
   68          robot_id: Optional[str] = None,
   69          category: Optional[str] = None,
   70          code: Optional[str] = None,
   71          request_id: Optional[str] = None,
   72          task_id: Optional[str] = None,
   73          session_id: Optional[str] = None,
   74          execution_mode: Optional[str] = None,
   75          source: str = "dashboard",
   76          details: Optional[dict[str, Any]] = None,
   77      ) -> LogEntry:
   78          text = redact_text(message)
   79          if len(text) > MAX_MESSAGE:
   80              text = text[:MAX_MESSAGE] + " [truncated]"
   81          with self._lock:
   82              self._seq += 1
   83              entry = LogEntry(
   84                  seq=self._seq,
   85                  timestamp=time.time() * 1000.0,
   86                  severity=severity,
   87                  subsystem=subsystem,
   88                  message=text,
   89                  robot_id=robot_id,
   90                  category=category,
   91                  code=code,
   92                  request_id=request_id,
   93                  task_id=task_id,
   94                  session_id=session_id,
   95                  execution_mode=execution_mode,
   96                  source=source,
   97                  details=_bounded_details(details),
   98              )
   99              self._entries.append(entry)
  100              return entry
  101  
  102      @property
  103      def last_seq(self) -> int:
  104          with self._lock:
  105              return self._seq
  106  
  107      def query(
  108          self,
  109          limit: int = 200,
  110          min_severity: Severity = Severity.DEBUG,
  111          subsystem: Optional[str] = None,
  112          after_seq: int = 0,
  113          search: Optional[str] = None,
  114          *,
  115          robot_id: Optional[str] = None,
  116          category: Optional[str] = None,
  117          code: Optional[str] = None,
  118          request_id: Optional[str] = None,
  119          task_id: Optional[str] = None,
  120          session_id: Optional[str] = None,
  121          before_seq: Optional[int] = None,
  122      ) -> list[LogEntry]:
  123          """Matching entries, ``seq`` ascending; the newest ``limit`` of them (at most 2000).
  124  
  125          ``robot_id``: a robot id, or ``"global"`` for entries that belong to no robot.
  126          ``after_seq`` / ``before_seq`` page forward / backward.
  127          """
  128          limit = max(1, min(limit, MAX_QUERY))
  129          floor = SEVERITY_ORDER[min_severity]
  130          needle = search.lower() if search else None
  131          with self._lock:
  132              entries = list(self._entries)
  133  
  134          def keep(e: LogEntry) -> bool:
  135              return (
  136                  e.seq > after_seq
  137                  and (before_seq is None or e.seq < before_seq)
  138                  and SEVERITY_ORDER[e.severity] >= floor
  139                  and (subsystem is None or e.subsystem == subsystem)
  140                  and (robot_id is None or (e.robot_id is None if robot_id == GLOBAL else e.robot_id == robot_id))
  141                  and (category is None or e.category == category)
  142                  and (code is None or e.code == code)
  143                  and (request_id is None or e.request_id == request_id)
  144                  and (task_id is None or e.task_id == task_id)
  145                  and (session_id is None or e.session_id == session_id)
  146                  and (needle is None or needle in e.message.lower())
  147              )
  148  
  149          return [e for e in entries if keep(e)][-limit:]
  150  
  151  
  152  class LogServiceHandler(logging.Handler):
  153      """Mirrors backend Python warnings/errors into the dashboard log."""
  154  
  155      _LEVELS = {
  156          logging.WARNING: Severity.WARN,
  157          logging.ERROR: Severity.ERROR,
  158          logging.CRITICAL: Severity.CRITICAL,
  159      }
  160  
  161      def __init__(self, service: LogService) -> None:
  162          super().__init__(level=logging.WARNING)
  163          self._service = service
  164  
  165      def emit(self, record: logging.LogRecord) -> None:
  166          severity = self._LEVELS.get(record.levelno, Severity.WARN)
  167          try:
  168              # The message only: never the traceback (exc_info stays in the process log).
  169              self._service.add(severity, "backend", record.getMessage(), category="backend", code="backend_log")
  170          except Exception:  # noqa: BLE001 - logging must never raise
  171              self.handleError(record)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """In-memory dashboard event and audit log (Stages 03, 30). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | A bounded ring buffer (``capacity``, default 2000) of dashboard events: link | Statement / continuation | Contributes A bounded ring buffer (``capacity``, default 2000) of dashboard events: link to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | changes, runtime transitions, forwarded and refused commands, AI tasks, | Statement / continuation | Contributes changes, runtime transitions, forwarded and refused commands, AI tasks, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | replay imports, backend warnings. It is a view for operators, not the | Statement / continuation | Contributes replay imports, backend warnings. It is a view for operators, not the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | project's telemetry log: the C++ TelemetryLogger remains the record of truth, | Statement / continuation | Contributes project's telemetry log: the C++ TelemetryLogger remains the record of truth, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | and nothing here is written to disk: **entries are lost on restart** and the | Statement / continuation | Contributes and nothing here is written to disk: **entries are lost on restart** and the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | oldest are dropped when the buffer is full. The frontend's "clear view" only | Statement / continuation | Contributes oldest are dropped when the buffer is full. The frontend's "clear view" only to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | hides entries locally. | Statement / continuation | Contributes hides entries locally. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | Stage 30: entries carry optional structure (robot, category, code, | Statement / continuation | Contributes Stage 30: entries carry optional structure (robot, category, code, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | request / task / session ids, execution mode, source, details). The robot is | Statement / continuation | Contributes request / task / session ids, execution mode, source, details). The robot is to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | set by the code that knows it, never from the active selection. Messages and | Statement / continuation | Contributes set by the code that knows it, never from the active selection. Messages and to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | details are redacted (``app.services.redaction``) before they are stored. | Statement / continuation | Contributes details are redacted (``app.services.redaction``) before they are stored. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | Queries are bounded and ordered by ``seq`` ascending (``seq`` is unique and | Statement / continuation | Contributes Queries are bounded and ordered by ``seq`` ascending (``seq`` is unique and to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | increasing, so equal timestamps never reorder). | Statement / continuation | Contributes increasing, so equal timestamps never reorder). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | import logging | Python import | import logging | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from collections import deque | Python import | from collections import deque | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | from app.models.api import LogEntry | Python import | from app.models.api import LogEntry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from app.models.status import Severity | Python import | from app.models.status import Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from app.services.redaction import redact, redact_text | Python import | from app.services.redaction import redact, redact_text | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | SEVERITY_ORDER = { | Assignment / annotation | Updates SEVERITY_ORDER from {Severity.DEBUG: 0, Severity.INFO: 1, Severity.WARN: 2, Severity.ERROR: 3, Severity.CRITICAL: 4}. | Evaluated in module / file scope; state changes may affect later calls. | SEVERITY_ORDER |
| 33 | Severity.DEBUG: 0, | Statement / continuation | Contributes Severity.DEBUG: 0, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | Severity.INFO: 1, | Statement / continuation | Contributes Severity.INFO: 1, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | Severity.WARN: 2, | Statement / continuation | Contributes Severity.WARN: 2, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | Severity.ERROR: 3, | Statement / continuation | Contributes Severity.ERROR: 3, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | Severity.CRITICAL: 4, | Statement / continuation | Contributes Severity.CRITICAL: 4, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | MAX_QUERY = 2000 | Assignment / annotation | Updates MAX_QUERY from 2000. | Evaluated in module / file scope; state changes may affect later calls. | MAX_QUERY |
| 40 | MAX_MESSAGE = 2000 | Assignment / annotation | Updates MAX_MESSAGE from 2000. | Evaluated in module / file scope; state changes may affect later calls. | MAX_MESSAGE |
| 41 | MAX_DETAILS_BYTES = 4096 | Assignment / annotation | Updates MAX_DETAILS_BYTES from 4096. | Evaluated in module / file scope; state changes may affect later calls. | MAX_DETAILS_BYTES |
| 42 | # robot_id filter value for entries that belong to no robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | GLOBAL = "global" | Assignment / annotation | Updates GLOBAL from 'global'. | Evaluated in module / file scope; state changes may affect later calls. | GLOBAL |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | def _bounded_details(details: Optional[dict[str, Any]]) -&gt; dict[str, Any]: | Function definition | Binds _bounded_details with arguments details: Optional[dict[str, Any]] . | Defines the callable during module or class initialization; body runs on invocation. | _bounded_details |
| 47 | if not details: | Conditional | Checks not details. | Only the matching branch executes in _bounded_details. | Branch body |
| 48 | return {} | Return | Exits with {}. | Control and any result return to the caller. | Caller |
| 49 | clean = redact(details) | Assignment / annotation | Updates clean from redact(details). | Evaluated in _bounded_details; state changes may affect later calls. | clean |
| 50 | text = json.dumps(clean, default=str) | Assignment / annotation | Updates text from json.dumps(clean, default=str). | Evaluated in _bounded_details; state changes may affect later calls. | text |
| 51 | if len(text) &gt; MAX_DETAILS_BYTES: | Conditional | Checks len(text) &gt; MAX_DETAILS_BYTES. | Only the matching branch executes in _bounded_details. | Branch body |
| 52 | return {"truncated": True, "size": len(text)} | Return | Exits with {'truncated': True, 'size': len(text)}. | Control and any result return to the caller. | Caller |
| 53 | return json.loads(text) | Return | Exits with json.loads(text). | Control and any result return to the caller. | Caller |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | class LogService: | Class definition | Binds LogService with bases object. | Class body is evaluated when the definition is reached. | LogService |
| 57 | def __init__(self, capacity: int) -&gt; None: | Function definition | Binds __init__ with arguments self, capacity: int . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 58 | self._lock = threading.Lock() | Assignment / annotation | Updates self._lock from threading.Lock(). | Evaluated in LogService.__init__; state changes may affect later calls. | self._lock |
| 59 | self._entries: deque[LogEntry] = deque(maxlen=capacity) | Assignment / annotation | Updates self._entries from deque(maxlen=capacity). | Evaluated in LogService.__init__; state changes may affect later calls. | self._entries |
| 60 | self._seq = 0 | Assignment / annotation | Updates self._seq from 0. | Evaluated in LogService.__init__; state changes may affect later calls. | self._seq |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | def add( | Function definition | Binds add with arguments self, severity: Severity, subsystem: str, message: str, *, robot_id: Optional[str]=None, category: Optional[str]=None, code: Opti… . | Defines the callable during module or class initialization; body runs on invocation. | add |
| 63 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 64 | severity: Severity, | Statement / continuation | Contributes severity: Severity, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 65 | subsystem: str, | Statement / continuation | Contributes subsystem: str, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 66 | message: str, | Statement / continuation | Contributes message: str, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 67 | *, | Statement / continuation | Contributes *, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 68 | robot_id: Optional[str] = None, | Statement / continuation | Contributes robot_id: Optional[str] = None, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 69 | category: Optional[str] = None, | Statement / continuation | Contributes category: Optional[str] = None, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 70 | code: Optional[str] = None, | Statement / continuation | Contributes code: Optional[str] = None, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 71 | request_id: Optional[str] = None, | Statement / continuation | Contributes request_id: Optional[str] = None, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 72 | task_id: Optional[str] = None, | Statement / continuation | Contributes task_id: Optional[str] = None, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 73 | session_id: Optional[str] = None, | Statement / continuation | Contributes session_id: Optional[str] = None, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 74 | execution_mode: Optional[str] = None, | Statement / continuation | Contributes execution_mode: Optional[str] = None, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 75 | source: str = "dashboard", | Statement / continuation | Contributes source: str = "dashboard", to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 76 | details: Optional[dict[str, Any]] = None, | Statement / continuation | Contributes details: Optional[dict[str, Any]] = None, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 77 | ) -&gt; LogEntry: | Statement / continuation | Contributes ) -&gt; LogEntry: to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 78 | text = redact_text(message) | Assignment / annotation | Updates text from redact_text(message). | Evaluated in LogService.add; state changes may affect later calls. | text |
| 79 | if len(text) &gt; MAX_MESSAGE: | Conditional | Checks len(text) &gt; MAX_MESSAGE. | Only the matching branch executes in LogService.add. | Branch body |
| 80 | text = text[:MAX_MESSAGE] + " [truncated]" | Assignment / annotation | Updates text from text[:MAX_MESSAGE] + ' [truncated]'. | Evaluated in LogService.add; state changes may affect later calls. | text |
| 81 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 82 | self._seq += 1 | Assignment / annotation | Updates self._seq from 1. | Evaluated in LogService.add; state changes may affect later calls. | self._seq |
| 83 | entry = LogEntry( | Assignment / annotation | Updates entry from LogEntry(seq=self._seq, timestamp=time.time() * 1000.0, severity=severity, subsystem=subsystem, message=text, robot_id=robot_id, category=category, code=code, …. | Evaluated in LogService.add; state changes may affect later calls. | entry |
| 84 | seq=self._seq, | Statement / continuation | Contributes seq=self._seq, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 85 | timestamp=time.time() * 1000.0, | Function or method call | Applies time.time to the configured arguments. | Runs when LogService.add reaches the expression. | time.time |
| 86 | severity=severity, | Statement / continuation | Contributes severity=severity, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 87 | subsystem=subsystem, | Statement / continuation | Contributes subsystem=subsystem, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 88 | message=text, | Statement / continuation | Contributes message=text, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 89 | robot_id=robot_id, | Statement / continuation | Contributes robot_id=robot_id, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 90 | category=category, | Statement / continuation | Contributes category=category, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 91 | code=code, | Statement / continuation | Contributes code=code, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 92 | request_id=request_id, | Statement / continuation | Contributes request_id=request_id, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 93 | task_id=task_id, | Statement / continuation | Contributes task_id=task_id, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 94 | session_id=session_id, | Statement / continuation | Contributes session_id=session_id, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 95 | execution_mode=execution_mode, | Statement / continuation | Contributes execution_mode=execution_mode, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 96 | source=source, | Statement / continuation | Contributes source=source, to the surrounding expression, declaration or configuration. | Interpreted in LogService.add; effects depend on adjacent lines. | Enclosing construct |
| 97 | details=_bounded_details(details), | Function or method call | Applies _bounded_details to details. | Runs when LogService.add reaches the expression. | _bounded_details |
| 98 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 | self._entries.append(entry) | Function or method call | Applies self._entries.append to entry. | Runs when LogService.add reaches the expression. | self._entries.append |
| 100 | return entry | Return | Exits with entry. | Control and any result return to the caller. | Caller |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in LogService; effects depend on adjacent lines. | Enclosing construct |
| 103 | def last_seq(self) -&gt; int: | Function definition | Binds last_seq with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | last_seq |
| 104 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 105 | return self._seq | Return | Exits with self._seq. | Control and any result return to the caller. | Caller |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | def query( | Function definition | Binds query with arguments self, limit: int=200, min_severity: Severity=Severity.DEBUG, subsystem: Optional[str]=None, after_seq: int=0, search: Optional[st… . | Defines the callable during module or class initialization; body runs on invocation. | query |
| 108 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in LogService.query; effects depend on adjacent lines. | Enclosing construct |
| 109 | limit: int = 200, | Statement / continuation | Contributes limit: int = 200, to the surrounding expression, declaration or configuration. | Interpreted in LogService.query; effects depend on adjacent lines. | Enclosing construct |
| 110 | min_severity: Severity = Severity.DEBUG, | Statement / continuation | Contributes min_severity: Severity = Severity.DEBUG, to the surrounding expression, declaration or configuration. | Interpreted in LogService.query; effects depend on adjacent lines. | Enclosing construct |
| 111 | subsystem: Optional[str] = None, | Statement / continuation | Contributes subsystem: Optional[str] = None, to the surrounding expression, declaration or configuration. | Interpreted in LogService.query; effects depend on adjacent lines. | Enclosing construct |
| 112 | after_seq: int = 0, | Statement / continuation | Contributes after_seq: int = 0, to the surrounding expression, declaration or configuration. | Interpreted in LogService.query; effects depend on adjacent lines. | Enclosing construct |
| 113 | search: Optional[str] = None, | Statement / continuation | Contributes search: Optional[str] = None, to the surrounding expression, declaration or configuration. | Interpreted in LogService.query; effects depend on adjacent lines. | Enclosing construct |
| 114 | *, | Statement / continuation | Contributes *, to the surrounding expression, declaration or configuration. | Interpreted in LogService.query; effects depend on adjacent lines. | Enclosing construct |
| 115 | robot_id: Optional[str] = None, | Statement / continuation | Contributes robot_id: Optional[str] = None, to the surrounding expression, declaration or configuration. | Interpreted in LogService.query; effects depend on adjacent lines. | Enclosing construct |
| 116 | category: Optional[str] = None, | Statement / continuation | Contributes category: Optional[str] = None, to the surrounding expression, declaration or configuration. | Interpreted in LogService.query; effects depend on adjacent lines. | Enclosing construct |
| 117 | code: Optional[str] = None, | Statement / continuation | Contributes code: Optional[str] = None, to the surrounding expression, declaration or configuration. | Interpreted in LogService.query; effects depend on adjacent lines. | Enclosing construct |
| 118 | request_id: Optional[str] = None, | Statement / continuation | Contributes request_id: Optional[str] = None, to the surrounding expression, declaration or configuration. | Interpreted in LogService.query; effects depend on adjacent lines. | Enclosing construct |
| 119 | task_id: Optional[str] = None, | Statement / continuation | Contributes task_id: Optional[str] = None, to the surrounding expression, declaration or configuration. | Interpreted in LogService.query; effects depend on adjacent lines. | Enclosing construct |
| 120 | session_id: Optional[str] = None, | Statement / continuation | Contributes session_id: Optional[str] = None, to the surrounding expression, declaration or configuration. | Interpreted in LogService.query; effects depend on adjacent lines. | Enclosing construct |
| 121 | before_seq: Optional[int] = None, | Statement / continuation | Contributes before_seq: Optional[int] = None, to the surrounding expression, declaration or configuration. | Interpreted in LogService.query; effects depend on adjacent lines. | Enclosing construct |
| 122 | ) -&gt; list[LogEntry]: | Statement / continuation | Contributes ) -&gt; list[LogEntry]: to the surrounding expression, declaration or configuration. | Interpreted in LogService.query; effects depend on adjacent lines. | Enclosing construct |
| 123 | """Matching entries, ``seq`` ascending; the newest ``limit`` of them (at most 2000). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | ``robot_id``: a robot id, or ``"global"`` for entries that belong to no robot. | Statement / continuation | Contributes ``robot_id``: a robot id, or ``"global"`` for entries that belong to no robot. to the surrounding expression, declaration or configuration. | Interpreted in LogService.query; effects depend on adjacent lines. | Enclosing construct |
| 126 | ``after_seq`` / ``before_seq`` page forward / backward. | Statement / continuation | Contributes ``after_seq`` / ``before_seq`` page forward / backward. to the surrounding expression, declaration or configuration. | Interpreted in LogService.query; effects depend on adjacent lines. | Enclosing construct |
| 127 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in LogService.query; effects depend on adjacent lines. | Enclosing construct |
| 128 | limit = max(1, min(limit, MAX_QUERY)) | Assignment / annotation | Updates limit from max(1, min(limit, MAX_QUERY)). | Evaluated in LogService.query; state changes may affect later calls. | limit |
| 129 | floor = SEVERITY_ORDER[min_severity] | Assignment / annotation | Updates floor from SEVERITY_ORDER[min_severity]. | Evaluated in LogService.query; state changes may affect later calls. | floor |
| 130 | needle = search.lower() if search else None | Assignment / annotation | Updates needle from search.lower() if search else None. | Evaluated in LogService.query; state changes may affect later calls. | needle |
| 131 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 132 | entries = list(self._entries) | Assignment / annotation | Updates entries from list(self._entries). | Evaluated in LogService.query; state changes may affect later calls. | entries |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | def keep(e: LogEntry) -&gt; bool: | Function definition | Binds keep with arguments e: LogEntry . | Defines the callable during module or class initialization; body runs on invocation. | keep |
| 135 | return ( | Return | Exits with e.seq &gt; after_seq and (before_seq is None or e.seq &lt; before_seq) and (SEVERITY_ORDER[e.severity] &gt;= floor) and (subsystem is None or e.subsystem…. | Control and any result return to the caller. | Caller |
| 136 | e.seq &gt; after_seq | Statement / continuation | Contributes e.seq &gt; after_seq to the surrounding expression, declaration or configuration. | Interpreted in LogService.query.keep; effects depend on adjacent lines. | Enclosing construct |
| 137 | and (before_seq is None or e.seq &lt; before_seq) | Statement / continuation | Contributes and (before_seq is None or e.seq &lt; before_seq) to the surrounding expression, declaration or configuration. | Interpreted in LogService.query.keep; effects depend on adjacent lines. | Enclosing construct |
| 138 | and SEVERITY_ORDER[e.severity] &gt;= floor | Statement / continuation | Contributes and SEVERITY_ORDER[e.severity] &gt;= floor to the surrounding expression, declaration or configuration. | Interpreted in LogService.query.keep; effects depend on adjacent lines. | Enclosing construct |
| 139 | and (subsystem is None or e.subsystem == subsystem) | Statement / continuation | Contributes and (subsystem is None or e.subsystem == subsystem) to the surrounding expression, declaration or configuration. | Interpreted in LogService.query.keep; effects depend on adjacent lines. | Enclosing construct |
| 140 | and (robot_id is None or (e.robot_id is None if robot_id == GLOBAL else e.robot_id == robot_id)) | Statement / continuation | Contributes and (robot_id is None or (e.robot_id is None if robot_id == GLOBAL else e.robot_id == robot_id)) to the surrounding expression, declaration or configuration. | Interpreted in LogService.query.keep; effects depend on adjacent lines. | Enclosing construct |
| 141 | and (category is None or e.category == category) | Statement / continuation | Contributes and (category is None or e.category == category) to the surrounding expression, declaration or configuration. | Interpreted in LogService.query.keep; effects depend on adjacent lines. | Enclosing construct |
| 142 | and (code is None or e.code == code) | Statement / continuation | Contributes and (code is None or e.code == code) to the surrounding expression, declaration or configuration. | Interpreted in LogService.query.keep; effects depend on adjacent lines. | Enclosing construct |
| 143 | and (request_id is None or e.request_id == request_id) | Statement / continuation | Contributes and (request_id is None or e.request_id == request_id) to the surrounding expression, declaration or configuration. | Interpreted in LogService.query.keep; effects depend on adjacent lines. | Enclosing construct |
| 144 | and (task_id is None or e.task_id == task_id) | Statement / continuation | Contributes and (task_id is None or e.task_id == task_id) to the surrounding expression, declaration or configuration. | Interpreted in LogService.query.keep; effects depend on adjacent lines. | Enclosing construct |
| 145 | and (session_id is None or e.session_id == session_id) | Statement / continuation | Contributes and (session_id is None or e.session_id == session_id) to the surrounding expression, declaration or configuration. | Interpreted in LogService.query.keep; effects depend on adjacent lines. | Enclosing construct |
| 146 | and (needle is None or needle in e.message.lower()) | Function or method call | Applies e.message.lower to the configured arguments. | Runs when LogService.query.keep reaches the expression. | e.message.lower |
| 147 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | return [e for e in entries if keep(e)][-limit:] | Return | Exits with [e for e in entries if keep(e)][-limit:]. | Control and any result return to the caller. | Caller |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | class LogServiceHandler(logging.Handler): | Class definition | Binds LogServiceHandler with bases logging.Handler. | Class body is evaluated when the definition is reached. | LogServiceHandler |
| 153 | """Mirrors backend Python warnings/errors into the dashboard log.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | _LEVELS = { | Assignment / annotation | Updates _LEVELS from {logging.WARNING: Severity.WARN, logging.ERROR: Severity.ERROR, logging.CRITICAL: Severity.CRITICAL}. | Evaluated in LogServiceHandler; state changes may affect later calls. | _LEVELS |
| 156 | logging.WARNING: Severity.WARN, | Statement / continuation | Contributes logging.WARNING: Severity.WARN, to the surrounding expression, declaration or configuration. | Interpreted in LogServiceHandler; effects depend on adjacent lines. | Enclosing construct |
| 157 | logging.ERROR: Severity.ERROR, | Statement / continuation | Contributes logging.ERROR: Severity.ERROR, to the surrounding expression, declaration or configuration. | Interpreted in LogServiceHandler; effects depend on adjacent lines. | Enclosing construct |
| 158 | logging.CRITICAL: Severity.CRITICAL, | Statement / continuation | Contributes logging.CRITICAL: Severity.CRITICAL, to the surrounding expression, declaration or configuration. | Interpreted in LogServiceHandler; effects depend on adjacent lines. | Enclosing construct |
| 159 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | def __init__(self, service: LogService) -&gt; None: | Function definition | Binds __init__ with arguments self, service: LogService . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 162 | super().__init__(level=logging.WARNING) | Function or method call | Applies super().__init__ to the configured arguments. | Runs when LogServiceHandler.__init__ reaches the expression. | super().__init__ |
| 163 | self._service = service | Assignment / annotation | Updates self._service from service. | Evaluated in LogServiceHandler.__init__; state changes may affect later calls. | self._service |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | def emit(self, record: logging.LogRecord) -&gt; None: | Function definition | Binds emit with arguments self, record: logging.LogRecord . | Defines the callable during module or class initialization; body runs on invocation. | emit |
| 166 | severity = self._LEVELS.get(record.levelno, Severity.WARN) | Assignment / annotation | Updates severity from self._LEVELS.get(record.levelno, Severity.WARN). | Evaluated in LogServiceHandler.emit; state changes may affect later calls. | severity |
| 167 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in LogServiceHandler.emit; effects depend on adjacent lines. | Enclosing construct |
| 168 | # The message only: never the traceback (exc_info stays in the process log). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 169 | self._service.add(severity, "backend", record.getMessage(), category="backend", code="backend_log") | Function or method call | Applies self._service.add to severity, 'backend', record.getMessage(). | Runs when LogServiceHandler.emit reaches the expression. | self._service.add |
| 170 | except Exception:  # noqa: BLE001 - logging must never raise | Statement / continuation | Contributes except Exception: # noqa: BLE001 - logging must never raise to the surrounding expression, declaration or configuration. | Interpreted in LogServiceHandler.emit; effects depend on adjacent lines. | Enclosing construct |
| 171 | self.handleError(record) | Function or method call | Applies self.handleError to record. | Runs when LogServiceHandler.emit reaches the expression. | self.handleError |

<a id="f-239bf91edc95b3"></a>

#### 10.350 Booster_T2/dashboard/backend/app/services/manipulation_service.py

- Package and format — · python · dashboard Python service. 104 lines.
- Role Robot-neutral manipulation (Stage 27): state and high-level requests, robot-scoped..
- Entry Python import / console entry point if registered.
- References [Booster_T2/assets/booster_assets/src/booster_assets/motions.py](part_035.md#f-d4ef62dd9e85c9), [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/manipulation.py](part_036.md#f-acaae012c00999), [Booster_T2/dashboard/backend/app/models/motions.py](part_036.md#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/manipulation.py](part_038.md#f-24a7eb9c303fa0), [Booster_T2/dashboard/backend/app/robots/manipulation.py](part_039.md#f-c29e30fc7763a8), [Booster_T2/dashboard/backend/app/robots/unitree_r1/manipulation.py](part_040.md#f-de85983446ee93), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/services/errors.py](#f-55742bf496bd1c), [Booster_T2/dashboard/backend/app/services/log_service.py](#f-afb0771dfa2198), [Booster_T2/dashboard/backend/app/services/motion_requests.py](part_042.md#f-09e0493dae1dcc), [Booster_T2/dashboard/backend/app/services/perception_service.py](part_042.md#f-1c413fc1cf3b54), [Booster_T2/dashboard/backend/app/services/robot_scope.py](part_042.md#f-d3f2db56d45a43).
- Referenced by [Booster_T2/dashboard/backend/app/services/container.py](#f-5bbb15d6c65fbe).
- Definitions ManipulationService L34, __init__ L35, _log L41, snapshot L46, request L54, _request L66, _last_request L90, _same_robot L97.

**Original source with line numbers**

```python
    1  """Robot-neutral manipulation (Stage 27): state and high-level requests, robot-scoped.
    2  
    3      GET  /api/robots/{robot_id}/manipulation            RobotAdapter.manipulation_snapshot()  ("active" allowed)
    4      POST /api/robots/{robot_id}/manipulation/request    explicit robot only
    5  
    6  A request goes, in order: an explicit robot (``active`` → 400) → the robot's
    7  manipulation capability (no request path: 501 / 503) → the action must be
    8  in that robot's manipulation catalog (404; nothing else reaches a robot) →
    9  the mode must be one the action offers (409; ``physical`` is left to the
   10  Stage 22 policy) → the common motion service (request identity) → the
   11  robot's motion path, which runs the Stage 21 command guard, the Stage 22
   12  physical execution policy and the robot's own validation. No second guard,
   13  no arm controller, IK, trajectory or joint command lives here.
   14  
   15  Object targets come from the robot's perception outputs through the common
   16  ``PerceptionService`` (Stage 25 model only).
   17  """
   18  
   19  from __future__ import annotations
   20  
   21  from typing import Any, Optional
   22  
   23  from app.models.common import ErrorCode
   24  from app.models.manipulation import ManipulationRequest, ManipulationSnapshot
   25  from app.models.motions import MotionMode, MotionRequestBody, MotionRequestRecord
   26  from app.models.status import Severity
   27  from app.services.errors import ApiProblem
   28  from app.services.log_service import LogService
   29  from app.services.motion_requests import MotionRequests
   30  from app.services.perception_service import PerceptionService
   31  from app.services.robot_scope import RobotScope
   32  
   33  
   34  class ManipulationService:
   35      def __init__(self, scope: RobotScope, motions: MotionRequests, perception: PerceptionService, logs: Optional[LogService] = None) -> None:
   36          self._scope = scope
   37          self._motions = motions
   38          self._perception = perception
   39          self._logs = logs
   40  
   41      def _log(self, severity: Severity, rid: str, message: str, code: str, body: ManipulationRequest, **details: Any) -> None:
   42          if self._logs is not None:
   43              self._logs.add(severity, "manipulation", message, robot_id=rid, category="manipulation", code=code,
   44                             request_id=body.request_id, execution_mode=body.mode.value, details={"action_id": body.action_id, **details})
   45  
   46      def snapshot(self, robot_id: str) -> ManipulationSnapshot:
   47          adapter = self._scope.resolve(robot_id, allow_active=True)
   48          rid = adapter.robot_id
   49          snap = adapter.manipulation_snapshot(self._perception.snapshot(rid))
   50          self._same_robot(rid, snap.robot_id, adapter.descriptor.name)
   51          last = self._last_request(rid, snap)
   52          return snap.model_copy(update={"last_request": last}) if last is not None else snap
   53  
   54      def request(self, robot_id: str, body: ManipulationRequest) -> MotionRequestRecord:
   55          try:
   56              record = self._request(robot_id, body)
   57          except ApiProblem as exc:
   58              if exc.robot_id:
   59                  self._log(Severity.WARN, exc.robot_id, f"Manipulation request refused: {exc.message}", "command_refused", body,
   60                            reason=(exc.details or {}).get("reason"))
   61              raise
   62          self._log(Severity.INFO, record.robot_id, f"Manipulation {record.label} ({record.mode.value}): {record.state.value}",
   63                    "command_forwarded", body.model_copy(update={"request_id": record.request_id}), state=record.state.value)
   64          return record
   65  
   66      def _request(self, robot_id: str, body: ManipulationRequest) -> MotionRequestRecord:
   67          adapter = self._scope.resolve(robot_id)  # commands name their robot
   68          rid = adapter.robot_id
   69          snap = adapter.manipulation_snapshot()
   70          self._same_robot(rid, snap.robot_id, adapter.descriptor.name)
   71          if not snap.commands.supported:
   72              code = ErrorCode.CAPABILITY_UNAVAILABLE if snap.capability == "unavailable" else ErrorCode.CAPABILITY_UNSUPPORTED
   73              raise ApiProblem(code, f"Manipulation requests are not available for {rid}: {snap.commands.detail}", robot_id=rid,
   74                               details={"capability": "manipulation", "state": snap.capability})
   75          action = next((a for a in snap.actions if a.id == body.action_id), None)
   76          if action is None:
   77              raise ApiProblem(ErrorCode.NOT_FOUND, f"'{body.action_id}' is not in the manipulation catalog of {rid}", robot_id=rid,
   78                               details={"action_id": body.action_id, "reason": "not_in_manipulation_catalog"})
   79          if body.mode != MotionMode.PHYSICAL and body.mode not in action.modes:
   80              raise ApiProblem(
   81                  ErrorCode.COMMAND_DISABLED,
   82                  f"{action.label} on {rid} cannot be requested as {body.mode.value}: {action.mode_detail or action.availability_detail}",
   83                  robot_id=rid,
   84                  details={"reason": "mode_not_offered", "mode": body.mode.value, "offered": [m.value for m in action.modes]},
   85              )
   86          record = self._motions.request(rid, action.id, MotionRequestBody(mode=body.mode, closure=body.closure, request_id=body.request_id))
   87          self._same_robot(rid, record.robot_id, adapter.descriptor.name)
   88          return record
   89  
   90      def _last_request(self, rid: str, snap: ManipulationSnapshot) -> Optional[MotionRequestRecord]:
   91          ids = {a.id for a in snap.actions}
   92          if not ids:
   93              return None
   94          return next((r for r in self._motions.log(rid, 50) if r.action_id in ids and r.robot_id == rid), None)
   95  
   96      @staticmethod
   97      def _same_robot(expected: str, reported: str, name: str) -> None:
   98          if reported != expected:
   99              raise ApiProblem(
  100                  ErrorCode.CAPABILITY_UNAVAILABLE,
  101                  f"The manipulation path of {name} reported {reported}; refused",
  102                  robot_id=expected,
  103                  details={"capability": "manipulation", "served": reported},
  104              )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot-neutral manipulation (Stage 27): state and high-level requests, robot-scoped. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | GET  /api/robots/{robot_id}/manipulation            RobotAdapter.manipulation_snapshot()  ("active" allowed) | Statement / continuation | Contributes GET /api/robots/{robot_id}/manipulation RobotAdapter.manipulation_snapshot() ("active" allowed) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | POST /api/robots/{robot_id}/manipulation/request    explicit robot only | Statement / continuation | Contributes POST /api/robots/{robot_id}/manipulation/request explicit robot only to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | A request goes, in order: an explicit robot (``active`` → 400) → the robot's | Statement / continuation | Contributes A request goes, in order: an explicit robot (``active`` → 400) → the robot's to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | manipulation capability (no request path: 501 / 503) → the action must be | Statement / continuation | Contributes manipulation capability (no request path: 501 / 503) → the action must be to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | in that robot's manipulation catalog (404; nothing else reaches a robot) → | Statement / continuation | Contributes in that robot's manipulation catalog (404; nothing else reaches a robot) → to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | the mode must be one the action offers (409; ``physical`` is left to the | Statement / continuation | Contributes the mode must be one the action offers (409; ``physical`` is left to the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | Stage 22 policy) → the common motion service (request identity) → the | Statement / continuation | Contributes Stage 22 policy) → the common motion service (request identity) → the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | robot's motion path, which runs the Stage 21 command guard, the Stage 22 | Statement / continuation | Contributes robot's motion path, which runs the Stage 21 command guard, the Stage 22 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | physical execution policy and the robot's own validation. No second guard, | Statement / continuation | Contributes physical execution policy and the robot's own validation. No second guard, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | no arm controller, IK, trajectory or joint command lives here. | Statement / continuation | Contributes no arm controller, IK, trajectory or joint command lives here. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | Object targets come from the robot's perception outputs through the common | Statement / continuation | Contributes Object targets come from the robot's perception outputs through the common to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | ``PerceptionService`` (Stage 25 model only). | Statement / continuation | Contributes ``PerceptionService`` (Stage 25 model only). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | from app.models.common import ErrorCode | Python import | from app.models.common import ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from app.models.manipulation import ManipulationRequest, ManipulationSnapshot | Python import | from app.models.manipulation import ManipulationRequest, ManipulationSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from app.models.motions import MotionMode, MotionRequestBody, MotionRequestRecord | Python import | from app.models.motions import MotionMode, MotionRequestBody, MotionRequestRecord | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.models.status import Severity | Python import | from app.models.status import Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from app.services.motion_requests import MotionRequests | Python import | from app.services.motion_requests import MotionRequests | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from app.services.perception_service import PerceptionService | Python import | from app.services.perception_service import PerceptionService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from app.services.robot_scope import RobotScope | Python import | from app.services.robot_scope import RobotScope | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | class ManipulationService: | Class definition | Binds ManipulationService with bases object. | Class body is evaluated when the definition is reached. | ManipulationService |
| 35 | def __init__(self, scope: RobotScope, motions: MotionRequests, perception: PerceptionService, logs: Optional[LogService] = None) -&gt; None: | Function definition | Binds __init__ with arguments self, scope: RobotScope, motions: MotionRequests, perception: PerceptionService, logs: Optional[LogService]=None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 36 | self._scope = scope | Assignment / annotation | Updates self._scope from scope. | Evaluated in ManipulationService.__init__; state changes may affect later calls. | self._scope |
| 37 | self._motions = motions | Assignment / annotation | Updates self._motions from motions. | Evaluated in ManipulationService.__init__; state changes may affect later calls. | self._motions |
| 38 | self._perception = perception | Assignment / annotation | Updates self._perception from perception. | Evaluated in ManipulationService.__init__; state changes may affect later calls. | self._perception |
| 39 | self._logs = logs | Assignment / annotation | Updates self._logs from logs. | Evaluated in ManipulationService.__init__; state changes may affect later calls. | self._logs |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | def _log(self, severity: Severity, rid: str, message: str, code: str, body: ManipulationRequest, **details: Any) -&gt; None: | Function definition | Binds _log with arguments self, severity: Severity, rid: str, message: str, code: str, body: ManipulationRequest, **details: Any . | Defines the callable during module or class initialization; body runs on invocation. | _log |
| 42 | if self._logs is not None: | Conditional | Checks self._logs is not None. | Only the matching branch executes in ManipulationService._log. | Branch body |
| 43 | self._logs.add(severity, "manipulation", message, robot_id=rid, category="manipulation", code=code, | Function or method call | Applies self._logs.add to severity, 'manipulation', message. | Runs when ManipulationService._log reaches the expression. | self._logs.add |
| 44 | request_id=body.request_id, execution_mode=body.mode.value, details={"action_id": body.action_id, **details}) | Statement / continuation | Contributes request_id=body.request_id, execution_mode=body.mode.value, details={"action_id": body.action_id, **details}) to the surrounding expression, declaration or configuration. | Interpreted in ManipulationService._log; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | def snapshot(self, robot_id: str) -&gt; ManipulationSnapshot: | Function definition | Binds snapshot with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | snapshot |
| 47 | adapter = self._scope.resolve(robot_id, allow_active=True) | Assignment / annotation | Updates adapter from self._scope.resolve(robot_id, allow_active=True). | Evaluated in ManipulationService.snapshot; state changes may affect later calls. | adapter |
| 48 | rid = adapter.robot_id | Assignment / annotation | Updates rid from adapter.robot_id. | Evaluated in ManipulationService.snapshot; state changes may affect later calls. | rid |
| 49 | snap = adapter.manipulation_snapshot(self._perception.snapshot(rid)) | Assignment / annotation | Updates snap from adapter.manipulation_snapshot(self._perception.snapshot(rid)). | Evaluated in ManipulationService.snapshot; state changes may affect later calls. | snap |
| 50 | self._same_robot(rid, snap.robot_id, adapter.descriptor.name) | Function or method call | Applies self._same_robot to rid, snap.robot_id, adapter.descriptor.name. | Runs when ManipulationService.snapshot reaches the expression. | self._same_robot |
| 51 | last = self._last_request(rid, snap) | Assignment / annotation | Updates last from self._last_request(rid, snap). | Evaluated in ManipulationService.snapshot; state changes may affect later calls. | last |
| 52 | return snap.model_copy(update={"last_request": last}) if last is not None else snap | Return | Exits with snap.model_copy(update={'last_request': last}) if last is not None else snap. | Control and any result return to the caller. | Caller |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | def request(self, robot_id: str, body: ManipulationRequest) -&gt; MotionRequestRecord: | Function definition | Binds request with arguments self, robot_id: str, body: ManipulationRequest . | Defines the callable during module or class initialization; body runs on invocation. | request |
| 55 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in ManipulationService.request; effects depend on adjacent lines. | Enclosing construct |
| 56 | record = self._request(robot_id, body) | Assignment / annotation | Updates record from self._request(robot_id, body). | Evaluated in ManipulationService.request; state changes may affect later calls. | record |
| 57 | except ApiProblem as exc: | Statement / continuation | Contributes except ApiProblem as exc: to the surrounding expression, declaration or configuration. | Interpreted in ManipulationService.request; effects depend on adjacent lines. | Enclosing construct |
| 58 | if exc.robot_id: | Conditional | Checks exc.robot_id. | Only the matching branch executes in ManipulationService.request. | Branch body |
| 59 | self._log(Severity.WARN, exc.robot_id, f"Manipulation request refused: {exc.message}", "command_refused", body, | Function or method call | Applies self._log to Severity.WARN, exc.robot_id, f'Manipulation request refused: {exc.message}', 'command_refused', body. | Runs when ManipulationService.request reaches the expression. | self._log |
| 60 | reason=(exc.details or {}).get("reason")) | Function or method call | Applies (exc.details or {}).get to 'reason'. | Runs when ManipulationService.request reaches the expression. | (exc.details or {}).get |
| 61 | raise | Exception | Raises the current failure. | Unwinds until a compatible handler catches it. | Exception handlers |
| 62 | self._log(Severity.INFO, record.robot_id, f"Manipulation {record.label} ({record.mode.value}): {record.state.value}", | Function or method call | Applies self._log to Severity.INFO, record.robot_id, f'Manipulation {record.label} ({record.mode.value}): {record.state.value}', 'command_forwarded', body.model_copy…. | Runs when ManipulationService.request reaches the expression. | self._log |
| 63 | "command_forwarded", body.model_copy(update={"request_id": record.request_id}), state=record.state.value) | Function or method call | Applies body.model_copy to the configured arguments. | Runs when ManipulationService.request reaches the expression. | body.model_copy |
| 64 | return record | Return | Exits with record. | Control and any result return to the caller. | Caller |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | def _request(self, robot_id: str, body: ManipulationRequest) -&gt; MotionRequestRecord: | Function definition | Binds _request with arguments self, robot_id: str, body: ManipulationRequest . | Defines the callable during module or class initialization; body runs on invocation. | _request |
| 67 | adapter = self._scope.resolve(robot_id)  # commands name their robot | Assignment / annotation | Updates adapter from self._scope.resolve(robot_id). | Evaluated in ManipulationService._request; state changes may affect later calls. | adapter |
| 68 | rid = adapter.robot_id | Assignment / annotation | Updates rid from adapter.robot_id. | Evaluated in ManipulationService._request; state changes may affect later calls. | rid |
| 69 | snap = adapter.manipulation_snapshot() | Assignment / annotation | Updates snap from adapter.manipulation_snapshot(). | Evaluated in ManipulationService._request; state changes may affect later calls. | snap |
| 70 | self._same_robot(rid, snap.robot_id, adapter.descriptor.name) | Function or method call | Applies self._same_robot to rid, snap.robot_id, adapter.descriptor.name. | Runs when ManipulationService._request reaches the expression. | self._same_robot |
| 71 | if not snap.commands.supported: | Conditional | Checks not snap.commands.supported. | Only the matching branch executes in ManipulationService._request. | Branch body |
| 72 | code = ErrorCode.CAPABILITY_UNAVAILABLE if snap.capability == "unavailable" else ErrorCode.CAPABILITY_UNSUPPORTED | Assignment / annotation | Updates code from ErrorCode.CAPABILITY_UNAVAILABLE if snap.capability == 'unavailable' else ErrorCode.CAPABILITY_UNSUPPORTED. | Evaluated in ManipulationService._request; state changes may affect later calls. | code |
| 73 | raise ApiProblem(code, f"Manipulation requests are not available for {rid}: {snap.commands.detail}", robot_id=rid, | Exception | Raises ApiProblem(code, f'Manipulation requests are not available for {rid}: {snap.commands.detail}', robot_id=rid, details={'capability': 'manipulatio…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 74 | details={"capability": "manipulation", "state": snap.capability}) | Statement / continuation | Contributes details={"capability": "manipulation", "state": snap.capability}) to the surrounding expression, declaration or configuration. | Interpreted in ManipulationService._request; effects depend on adjacent lines. | Enclosing construct |
| 75 | action = next((a for a in snap.actions if a.id == body.action_id), None) | Assignment / annotation | Updates action from next((a for a in snap.actions if a.id == body.action_id), None). | Evaluated in ManipulationService._request; state changes may affect later calls. | action |
| 76 | if action is None: | Conditional | Checks action is None. | Only the matching branch executes in ManipulationService._request. | Branch body |
| 77 | raise ApiProblem(ErrorCode.NOT_FOUND, f"'{body.action_id}' is not in the manipulation catalog of {rid}", robot_id=rid, | Exception | Raises ApiProblem(ErrorCode.NOT_FOUND, f"'{body.action_id}' is not in the manipulation catalog of {rid}", robot_id=rid, details={'action_id': body.acti…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 78 | details={"action_id": body.action_id, "reason": "not_in_manipulation_catalog"}) | Statement / continuation | Contributes details={"action_id": body.action_id, "reason": "not_in_manipulation_catalog"}) to the surrounding expression, declaration or configuration. | Interpreted in ManipulationService._request; effects depend on adjacent lines. | Enclosing construct |
| 79 | if body.mode != MotionMode.PHYSICAL and body.mode not in action.modes: | Conditional | Checks body.mode != MotionMode.PHYSICAL and body.mode not in action.modes. | Only the matching branch executes in ManipulationService._request. | Branch body |
| 80 | raise ApiProblem( | Exception | Raises ApiProblem(ErrorCode.COMMAND_DISABLED, f'{action.label} on {rid} cannot be requested as {body.mode.value}: {action.mode_detail or action.availab…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 81 | ErrorCode.COMMAND_DISABLED, | Statement / continuation | Contributes ErrorCode.COMMAND_DISABLED, to the surrounding expression, declaration or configuration. | Interpreted in ManipulationService._request; effects depend on adjacent lines. | Enclosing construct |
| 82 | f"{action.label} on {rid} cannot be requested as {body.mode.value}: {action.mode_detail or action.availability_detail}", | Statement / continuation | Contributes f"{action.label} on {rid} cannot be requested as {body.mode.value}: {action.mode_detail or action.availability_detail}", to the surrounding expression, declaration or configuration. | Interpreted in ManipulationService._request; effects depend on adjacent lines. | Enclosing construct |
| 83 | robot_id=rid, | Statement / continuation | Contributes robot_id=rid, to the surrounding expression, declaration or configuration. | Interpreted in ManipulationService._request; effects depend on adjacent lines. | Enclosing construct |
| 84 | details={"reason": "mode_not_offered", "mode": body.mode.value, "offered": [m.value for m in action.modes]}, | Statement / continuation | Contributes details={"reason": "mode_not_offered", "mode": body.mode.value, "offered": [m.value for m in action.modes]}, to the surrounding expression, declaration or configuration. | Interpreted in ManipulationService._request; effects depend on adjacent lines. | Enclosing construct |
| 85 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 | record = self._motions.request(rid, action.id, MotionRequestBody(mode=body.mode, closure=body.closure, request_id=body.request_id)) | Assignment / annotation | Updates record from self._motions.request(rid, action.id, MotionRequestBody(mode=body.mode, closure=body.closure, request_id=body.request_id)). | Evaluated in ManipulationService._request; state changes may affect later calls. | record |
| 87 | self._same_robot(rid, record.robot_id, adapter.descriptor.name) | Function or method call | Applies self._same_robot to rid, record.robot_id, adapter.descriptor.name. | Runs when ManipulationService._request reaches the expression. | self._same_robot |
| 88 | return record | Return | Exits with record. | Control and any result return to the caller. | Caller |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | def _last_request(self, rid: str, snap: ManipulationSnapshot) -&gt; Optional[MotionRequestRecord]: | Function definition | Binds _last_request with arguments self, rid: str, snap: ManipulationSnapshot . | Defines the callable during module or class initialization; body runs on invocation. | _last_request |
| 91 | ids = {a.id for a in snap.actions} | Assignment / annotation | Updates ids from {a.id for a in snap.actions}. | Evaluated in ManipulationService._last_request; state changes may affect later calls. | ids |
| 92 | if not ids: | Conditional | Checks not ids. | Only the matching branch executes in ManipulationService._last_request. | Branch body |
| 93 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 94 | return next((r for r in self._motions.log(rid, 50) if r.action_id in ids and r.robot_id == rid), None) | Return | Exits with next((r for r in self._motions.log(rid, 50) if r.action_id in ids and r.robot_id == rid), None). | Control and any result return to the caller. | Caller |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in ManipulationService; effects depend on adjacent lines. | Enclosing construct |
| 97 | def _same_robot(expected: str, reported: str, name: str) -&gt; None: | Function definition | Binds _same_robot with arguments expected: str, reported: str, name: str . | Defines the callable during module or class initialization; body runs on invocation. | _same_robot |
| 98 | if reported != expected: | Conditional | Checks reported != expected. | Only the matching branch executes in ManipulationService._same_robot. | Branch body |
| 99 | raise ApiProblem( | Exception | Raises ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, f'The manipulation path of {name} reported {reported}; refused', robot_id=expected, details={'capab…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 100 | ErrorCode.CAPABILITY_UNAVAILABLE, | Statement / continuation | Contributes ErrorCode.CAPABILITY_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in ManipulationService._same_robot; effects depend on adjacent lines. | Enclosing construct |
| 101 | f"The manipulation path of {name} reported {reported}; refused", | Statement / continuation | Contributes f"The manipulation path of {name} reported {reported}; refused", to the surrounding expression, declaration or configuration. | Interpreted in ManipulationService._same_robot; effects depend on adjacent lines. | Enclosing construct |
| 102 | robot_id=expected, | Statement / continuation | Contributes robot_id=expected, to the surrounding expression, declaration or configuration. | Interpreted in ManipulationService._same_robot; effects depend on adjacent lines. | Enclosing construct |
| 103 | details={"capability": "manipulation", "served": reported}, | Statement / continuation | Contributes details={"capability": "manipulation", "served": reported}, to the surrounding expression, declaration or configuration. | Interpreted in ManipulationService._same_robot; effects depend on adjacent lines. | Enclosing construct |
| 104 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

