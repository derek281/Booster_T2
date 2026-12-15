# Source atlas · Part 43

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_042.md) · [Next part](part_044.md)

<a id="f-4e82d6f0912cdd"></a>

#### 10.361 Booster_T2/dashboard/backend/app/services/runtime_manager.py

- Package and format — · python · dashboard Python service. 484 lines.
- Role Robot runtime and connection lifecycle (Stage 10): ``RobotRuntimeManager``..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/runtime.py](part_037.md#f-4448b6ac67adf6), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](part_040.md#f-283b9e3d572616), [Booster_T2/dashboard/backend/app/services/command_policy.py](part_041.md#f-57b5b05689db41), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/dashboard/backend/app/services/physical_policy.py](part_042.md#f-a83ed31c73b38e), [Booster_T2/dashboard/backend/app/services/robot_scope.py](part_042.md#f-d3f2db56d45a43), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](part_002.md#f-a4a34ea45a117d).
- Referenced by [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/app/services/health_service.py](part_041.md#f-9069ac61d04c86), [Booster_T2/dashboard/backend/app/services/safety_service.py](#f-d24116d4f0fe2a), [Booster_T2/dashboard/backend/tests/test_command_policy.py](part_045.md#f-452104616232c8), [Booster_T2/dashboard/backend/tests/test_dual_robot_mock.py](part_046.md#f-2204ad9ee78e70), [Booster_T2/dashboard/backend/tests/test_runtime_manager.py](part_048.md#f-f899ae9bc4ab3b), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575).
- Definitions RuntimeOwnershipConflict L68, _Record L73, RobotRuntimeManager L83, __init__ L84, owner_robot_id L113, hosted_robot_ids L118, _co_hostable L123, state L131, _adapter L134, _transition L137, _refuse L150, load L158, start L202, start_all L230, stop_all L235, stop L240, release L266, active L289, select L293, _lifecycle_block L340, command_block L362, observe L372, snapshot L451, _permission L455, _command_problem L467.

**Original source with line numbers**

```python
    1  """Robot runtime and connection lifecycle (Stage 10): ``RobotRuntimeManager``.
    2  
    3  The one owner of runtime lifecycle state in a backend process:
    4  
    5      Browser -> common API -> RobotRuntimeManager -> RobotRegistry -> RobotAdapter
    6              -> robot runtime lifecycle (Booster feed / R1 state reception)
    7  
    8  It coordinates adapter resolution, runtime loading, start and stop, robot
    9  switching, lifecycle errors and snapshots. It is not a command authority: it
   10  implements no command, and it only *refuses* commands (through the existing
   11  command guard, ``command_block``) while a robot is in no state to take one.
   12  
   13  Policy (docs/stage10_runtime_connection_manager.md):
   14  
   15  * One runtime per process. The first robot whose runtime is loaded owns the
   16    process runtime slot (``owner_robot_id``); loading another robot is refused
   17    until the owner is released. Every other robot is metadata-only here.
   18    Dual-robot mock mode is the one exception: while the owner is a mock feed,
   19    another robot's *simulated* runtime (``RobotAdapter.simulated_runtime``: no
   20    transport, no vendor stack, nothing process-global) may be co-hosted
   21    (``hosted_robot_ids``). A real runtime is never co-hosted.
   22  * Selection does not move runtime ownership. Switching the active robot
   23    changes the operator's focus and the command target (Stage 05 guard), sends
   24    nothing to either robot, and never loads or stops a runtime.
   25  * A runtime that cannot be stopped in-process (``RuntimeNotReleasable``, e.g.
   26    the R1's process-global DDS) keeps running and says so; nothing pretends it
   27    was released.
   28  * The active robot itself stays in the registry (single source); the
   29    manager delegates ``active()`` to it.
   30  """
   31  
   32  from __future__ import annotations
   33  
   34  import logging
   35  import threading
   36  import time
   37  from dataclasses import dataclass, replace
   38  from typing import Any, Optional
   39  
   40  from app.config.settings import Settings
   41  from app.models.common import ErrorCode
   42  from app.models.robots import RobotDescriptor
   43  from app.models.runtime import CommandPermission, ConnectionState, RobotRuntimeSnapshot, RuntimeEvidence, RuntimeState
   44  from app.models.status import DataSource, Severity
   45  from app.robots.base import RobotAdapter
   46  from app.robots.paths import (
   47      PATH_KEYS,
   48      AdapterAttachError,
   49      AdapterContext,
   50      RobotPaths,
   51      RuntimeNotReleasable,
   52      RuntimeUnavailable,
   53  )
   54  from app.robots.registry import RobotRegistry
   55  from app.services.command_policy import CommandConditions, CommandKind, CommandReason, command_path_connection, command_refusal
   56  from app.services.errors import ApiProblem
   57  from app.services.physical_policy import PRODUCTION_POLICY, PhysicalExecutionPolicy, PhysicalExecutionService
   58  from app.services.log_service import LogService
   59  from app.services.robot_scope import RobotScope
   60  
   61  logger = logging.getLogger(__name__)
   62  
   63  # Lifecycle states in which a runtime object exists in this process.
   64  _LOADED_STATES = frozenset({RuntimeState.LOADED, RuntimeState.STARTING, RuntimeState.RUNNING, RuntimeState.STOPPING})
   65  # Connection states in which only STOP is accepted (Stage 01 section 11).
   66  
   67  
   68  class RuntimeOwnershipConflict(RuntimeUnavailable):
   69      """Another robot owns this process's runtime slot (one runtime per process)."""
   70  
   71  
   72  @dataclass(frozen=True)
   73  class _Record:
   74      state: RuntimeState = RuntimeState.UNLOADED
   75      # Unix epoch ms of the last transition; None = never transitioned.
   76      last_transition: Optional[float] = None
   77      # Operator-facing reason of the last failure or refusal (never a traceback).
   78      error: Optional[str] = None
   79      # Standing fact about the runtime, e.g. "held until process exit".
   80      note: Optional[str] = None
   81  
   82  
   83  class RobotRuntimeManager:
   84      def __init__(
   85          self,
   86          registry: RobotRegistry,
   87          settings: Settings,
   88          logs: LogService,
   89          physical_policy: PhysicalExecutionPolicy = PRODUCTION_POLICY,
   90      ) -> None:
   91          self._registry = registry
   92          self._scope = RobotScope(registry)
   93          self._settings = settings
   94          self._logs = logs
   95          self._lock = threading.RLock()
   96          # Serializes loads: at most one construction per runtime, one owner.
   97          self._load_lock = threading.Lock()
   98          self._records: dict[str, _Record] = {d.id: _Record() for d in registry.list()}
   99          self._owner: Optional[str] = None
  100          # Simulated runtimes co-hosted beside a mock-feed owner (dual-robot mock mode).
  101          self._hosted: set[str] = set()
  102          # (from robot, to robot) while the active robot changes.
  103          self._switching: Optional[tuple[str, str]] = None
  104          # Stage 22: the physical execution gate, judged with this manager's command guard.
  105          self.physical = PhysicalExecutionService(registry, self, physical_policy)
  106          # Stage 19: every adapter gets the command guard (this manager) once, runtime or not.
  107          for adapter in registry.adapters():
  108              adapter.bind(AdapterContext(settings=settings, logs=logs, active=self, physical=self.physical))
  109  
  110      # ---- ownership -------------------------------------------------------
  111  
  112      @property
  113      def owner_robot_id(self) -> Optional[str]:
  114          """Robot whose runtime this process owns, None before any load."""
  115          return self._owner
  116  
  117      @property
  118      def hosted_robot_ids(self) -> tuple[str, ...]:
  119          """Every robot whose runtime is loaded in this process: the owner first, then co-hosted simulations."""
  120          with self._lock:
  121              return tuple(([self._owner] if self._owner else []) + sorted(self._hosted))
  122  
  123      def _co_hostable(self, adapter: RobotAdapter) -> bool:
  124          """A simulated runtime beside a mock-feed owner (both hold no process resources)."""
  125          if self._owner is None:
  126              return False
  127          owner_telemetry = self._adapter(self._owner).paths.telemetry
  128          return (owner_telemetry is not None and owner_telemetry.source == DataSource.MOCK
  129                  and adapter.simulated_runtime(self._settings))
  130  
  131      def state(self, robot_id: str) -> RuntimeState:
  132          return self._records[robot_id].state
  133  
  134      def _adapter(self, robot_id: str) -> RobotAdapter:
  135          return self._scope.resolve(robot_id)
  136  
  137      def _transition(
  138          self, robot_id: str, state: RuntimeState, *, error: Optional[str] = None, note: Optional[str] = None
  139      ) -> None:
  140          with self._lock:
  141              old = self._records[robot_id]
  142              self._records[robot_id] = _Record(
  143                  state=state, last_transition=time.time() * 1000.0, error=error, note=note if note is not None else old.note
  144              )
  145          severity = Severity.ERROR if state == RuntimeState.FAILED else Severity.WARN if error else Severity.INFO
  146          reason = f" ({error})" if error else ""
  147          self._logs.add(severity, "runtime", f"{robot_id} runtime: {old.state.value} -> {state.value}{reason}", robot_id=robot_id,
  148                         category="runtime", code="runtime_transition", details={"from": old.state.value, "to": state.value})
  149  
  150      def _refuse(self, robot_id: str, error: str) -> None:
  151          """Record a refusal without a state change."""
  152          with self._lock:
  153              self._records[robot_id] = replace(self._records[robot_id], error=error)
  154          self._logs.add(Severity.WARN, "runtime", f"{robot_id} runtime: {error}", robot_id=robot_id, category="runtime", code="runtime_refused")
  155  
  156      # ---- lifecycle -------------------------------------------------------
  157  
  158      def load(self, robot_id: str, feed: Any = None) -> RobotPaths:
  159          """Build ``robot_id``'s runtime in this process (once) and return its paths.
  160  
  161          Raises ``RuntimeOwnershipConflict`` while another robot owns the slot,
  162          ``RuntimeUnavailable`` / ``AdapterAttachError`` when the robot cannot
  163          be hosted here (state UNAVAILABLE), anything else on failure (FAILED).
  164          """
  165          adapter = self._adapter(robot_id)
  166          with self._load_lock:
  167              with self._lock:
  168                  record = self._records[robot_id]
  169                  if (self._owner == robot_id or robot_id in self._hosted) and record.state in _LOADED_STATES:
  170                      return adapter.paths
  171                  co_hosted = self._owner is not None and self._owner != robot_id
  172                  if co_hosted and not self._co_hostable(adapter):
  173                      message = (
  174                          f"refused: this backend process owns the {self._owner} runtime "
  175                          "(one robot runtime per process)"
  176                      )
  177                      self._refuse(robot_id, message)
  178                      raise RuntimeOwnershipConflict(message)
  179                  if not co_hosted:
  180                      self._owner = robot_id
  181              self._transition(robot_id, RuntimeState.LOADING)
  182              context = AdapterContext(settings=self._settings, logs=self._logs, active=self, feed=feed, physical=self.physical)
  183              try:
  184                  paths = adapter.load_runtime(context)
  185              except (RuntimeUnavailable, AdapterAttachError) as exc:
  186                  if not co_hosted:
  187                      self._owner = None
  188                  self._transition(robot_id, RuntimeState.UNAVAILABLE, error=str(exc))
  189                  raise
  190              except Exception as exc:
  191                  if not co_hosted:
  192                      self._owner = None
  193                  logger.exception("Loading the %s runtime failed", robot_id)
  194                  self._transition(robot_id, RuntimeState.FAILED, error=f"load failed ({type(exc).__name__}); see the backend log")
  195                  raise
  196              if co_hosted:
  197                  with self._lock:
  198                      self._hosted.add(robot_id)
  199              self._transition(robot_id, RuntimeState.LOADED)
  200              return paths
  201  
  202      async def start(self, robot_id: Optional[str] = None) -> RuntimeState:
  203          """Start the loaded runtime's transport / state reception. Never raises.
  204  
  205          A refusal (``RuntimeUnavailable``, e.g. DDS not owned) leaves it LOADED
  206          with the reason; any other exception marks it FAILED.
  207          """
  208          robot_id = robot_id or self._owner
  209          if robot_id is None:
  210              return RuntimeState.UNLOADED
  211          state = self.state(robot_id)
  212          if state != RuntimeState.LOADED:
  213              return state
  214          handle = self._adapter(robot_id).paths.runtime
  215          if handle is None:
  216              self._refuse(robot_id, "start refused: the runtime has nothing to start")
  217              return state
  218          self._transition(robot_id, RuntimeState.STARTING)
  219          try:
  220              await handle.start()
  221          except RuntimeUnavailable as exc:
  222              self._transition(robot_id, RuntimeState.LOADED, error=f"start refused: {exc}")
  223          except Exception as exc:  # noqa: BLE001 - recorded as FAILED, reported by health
  224              logger.exception("Starting the %s runtime failed", robot_id)
  225              self._transition(robot_id, RuntimeState.FAILED, error=f"start failed ({type(exc).__name__}); see the backend log")
  226          else:
  227              self._transition(robot_id, RuntimeState.RUNNING)
  228          return self.state(robot_id)
  229  
  230      async def start_all(self) -> None:
  231          """Start every loaded runtime: the owner, then co-hosted simulations. Never raises."""
  232          for robot_id in self.hosted_robot_ids:
  233              await self.start(robot_id)
  234  
  235      async def stop_all(self) -> None:
  236          """Stop co-hosted simulations, then the owner. Never raises."""
  237          for robot_id in reversed(self.hosted_robot_ids):
  238              await self.stop(robot_id)
  239  
  240      async def stop(self, robot_id: Optional[str] = None) -> RuntimeState:
  241          """Stop the runtime's transport. Never raises.
  242  
  243          ``RuntimeNotReleasable``: it keeps running until the process exits,
  244          and the snapshot says so.
  245          """
  246          robot_id = robot_id or self._owner
  247          if robot_id is None:
  248              return RuntimeState.UNLOADED
  249          state = self.state(robot_id)
  250          if state != RuntimeState.RUNNING:
  251              return state
  252          handle = self._adapter(robot_id).paths.runtime
  253          self._transition(robot_id, RuntimeState.STOPPING)
  254          try:
  255              if handle is not None:
  256                  await handle.stop()
  257          except RuntimeNotReleasable as exc:
  258              self._transition(robot_id, RuntimeState.RUNNING, note=f"Held until process exit: {exc}")
  259          except Exception as exc:  # noqa: BLE001
  260              logger.exception("Stopping the %s runtime failed", robot_id)
  261              self._transition(robot_id, RuntimeState.FAILED, error=f"stop failed ({type(exc).__name__}); see the backend log")
  262          else:
  263              self._transition(robot_id, RuntimeState.LOADED)
  264          return self.state(robot_id)
  265  
  266      async def release(self, robot_id: str) -> None:
  267          """Stop and unload ``robot_id``'s runtime and free the process slot.
  268  
  269          Raises ``RuntimeNotReleasable`` (state unchanged) when the runtime
  270          cannot be given up inside this process.
  271          """
  272          if self.state(robot_id) == RuntimeState.RUNNING:
  273              await self.stop(robot_id)
  274          if self.state(robot_id) == RuntimeState.RUNNING:
  275              raise RuntimeNotReleasable(self._records[robot_id].note or "runtime cannot be stopped in this process")
  276          try:
  277              self._adapter(robot_id).release_runtime()
  278          except RuntimeNotReleasable as exc:
  279              self._refuse(robot_id, f"release refused: {exc}")
  280              raise
  281          with self._lock:
  282              if self._owner == robot_id:
  283                  self._owner = None
  284              self._hosted.discard(robot_id)
  285          self._transition(robot_id, RuntimeState.UNLOADED, note="")
  286  
  287      # ---- active robot ------------------------------------------------------
  288  
  289      def active(self) -> RobotDescriptor:
  290          """The registry's active robot (the registry stays the single source)."""
  291          return self._registry.active()
  292  
  293      def select(self, robot_id: str) -> RobotDescriptor:
  294          """Change the active robot (Stage 10 switching policy).
  295  
  296          404 / 409 / 503 as before for unknown or unusable robots; the previous
  297          active robot stays on any error. While switching, every command is
  298          refused (``command_block``). Nothing is sent to either robot and no
  299          runtime is loaded, started or stopped.
  300          """
  301          adapter = self._adapter(robot_id)
  302          descriptor = adapter.descriptor
  303          problem = RobotScope.integration_problem(descriptor)
  304          if problem is not None:
  305              raise problem
  306          with self._lock:
  307              current = self._registry.active().id
  308              if current == descriptor.id:
  309                  return descriptor
  310              if self._switching is not None:
  311                  raise ApiProblem(
  312                      ErrorCode.RUNTIME_UNAVAILABLE,
  313                      f"Another robot switch is in progress ({self._switching[0]} -> {self._switching[1]})",
  314                      robot_id=descriptor.id,
  315                      details={"reason": "switching"},
  316                  )
  317              self._switching = (current, descriptor.id)
  318          try:
  319              selected = self._registry.select(descriptor.id)
  320          except Exception as exc:
  321              self._refuse(descriptor.id, f"selection failed: {exc}")
  322              if isinstance(exc, ApiProblem):
  323                  raise
  324              raise ApiProblem(
  325                  ErrorCode.ROBOT_UNAVAILABLE, f"Could not select {descriptor.name}: {exc}", robot_id=descriptor.id
  326              ) from exc
  327          finally:
  328              with self._lock:
  329                  self._switching = None
  330          self._logs.add(
  331              Severity.INFO, "runtime",
  332              f"Active robot: {current} -> {selected.id} (runtime owner: {self._owner or 'none'}; no runtime moved)",
  333              # Global: the operator's selection, not an event of either robot.
  334              category="runtime", code="active_robot_changed", details={"from": current, "to": selected.id},
  335          )
  336          return selected
  337  
  338      # ---- command isolation during transitions -----------------------------
  339  
  340      def _lifecycle_block(
  341          self, robot_id: str, command: str, kind: CommandKind = CommandKind.MOVEMENT, evidence: Optional[RuntimeEvidence] = None
  342      ) -> Optional[ApiProblem]:
  343          """The command policy (``command_policy``) applied to this robot's own state."""
  344          with self._lock:
  345              switching = self._switching
  346              state = self._records[robot_id].state
  347          if kind != CommandKind.SOFTWARE and switching is None and state == RuntimeState.RUNNING:
  348              evidence = evidence or self._adapter(robot_id).runtime_evidence()
  349              link = command_path_connection(evidence.hops, evidence.connection)
  350          else:
  351              link = ConnectionState.OFFLINE  # not consulted: switching, software, or no running runtime
  352          refusal = command_refusal(robot_id, command, kind, CommandConditions(state, link, switching))
  353          if refusal is None:
  354              return None
  355          return ApiProblem(
  356              ErrorCode.RUNTIME_UNAVAILABLE,
  357              refusal.message,
  358              robot_id=robot_id,
  359              details={"reason": refusal.reason.value, **refusal.details},
  360          )
  361  
  362      def command_block(self, robot_id: str, command: str, kind: CommandKind = CommandKind.MOVEMENT) -> Optional[ApiProblem]:
  363          """Why a command of ``kind`` for ``robot_id`` must be refused now (lifecycle), or None.
  364  
  365          Called by the existing command guard after its target check; the
  366          manager implements no command and never retargets one.
  367          """
  368          return self._lifecycle_block(robot_id, command, kind)
  369  
  370      # ---- snapshots -------------------------------------------------------
  371  
  372      def observe(self, robot_id: str) -> tuple[RobotRuntimeSnapshot, RuntimeEvidence]:
  373          """Runtime snapshot plus the adapter evidence it was built from.
  374  
  375          Never loads, starts or connects anything (``"active"`` allowed).
  376          """
  377          adapter = self._scope.resolve(robot_id, allow_active=True)
  378          rid = adapter.robot_id
  379          with self._lock:
  380              record = self._records[rid]
  381              owner = self._owner
  382              co_hosted = rid in self._hosted
  383          facts = adapter.runtime_status()
  384          evidence = adapter.runtime_evidence()
  385  
  386          state = record.state
  387          if state == RuntimeState.UNLOADED:
  388              if facts.loaded:
  389                  state = RuntimeState.LOADED  # built outside the manager (gated adapter call)
  390              elif facts.unavailable_reason:
  391                  state = RuntimeState.UNAVAILABLE
  392  
  393          if state == RuntimeState.RUNNING:
  394              connection, hops, telemetry = evidence.connection, evidence.hops, evidence.telemetry
  395          else:
  396              connection = {
  397                  RuntimeState.LOADING: ConnectionState.CONNECTING,
  398                  RuntimeState.STARTING: ConnectionState.CONNECTING,
  399                  RuntimeState.FAILED: ConnectionState.ERROR,
  400              }.get(state, ConnectionState.OFFLINE)
  401              hops = [
  402                  h if h.state == connection else h.model_copy(update={"state": connection, "detail": f"Runtime {state.value.lower()}"})
  403                  for h in evidence.hops
  404              ]
  405              telemetry = None
  406  
  407          selected = self._registry.active().id == rid
  408          permissions = [
  409              self._permission(kind, self._command_problem(adapter, selected, evidence, kind)) for kind in CommandKind
  410          ]
  411          block = self._command_problem(adapter, selected, evidence, CommandKind.MOVEMENT)
  412          if state == RuntimeState.RUNNING:
  413              detail = evidence.detail
  414          elif state == RuntimeState.UNAVAILABLE:
  415              detail = facts.unavailable_reason or record.error or "Runtime unavailable"
  416          elif owner is not None and owner != rid and not facts.loaded:
  417              detail = f"Metadata only: this backend process owns the {owner} runtime (one robot runtime per process)"
  418          else:
  419              detail = facts.detail
  420          if record.note:
  421              detail = f"{detail}. {record.note}"
  422  
  423          snapshot = RobotRuntimeSnapshot(
  424              robot_id=rid,
  425              server_time=time.time() * 1000.0,
  426              selected=selected,
  427              runtime_owner=owner == rid or co_hosted,
  428              adapter_attached=facts.attached,
  429              runtime_state=state,
  430              runtime_loaded=facts.loaded,
  431              transport_initialized=evidence.transport_initialized,
  432              state_reception_started=evidence.state_reception_started,
  433              connection_state=connection,
  434              hops=hops,
  435              telemetry=telemetry,
  436              commands_enabled=block is None,
  437              command_block_code=block.code if block else None,
  438              command_block_reason=block.message if block else None,
  439              command_permissions=permissions,
  440              physical_commands_enabled=facts.physical_commands_enabled,
  441              data_source=adapter.data_source,
  442              execution_mode=adapter.execution_mode,
  443              releasable=facts.releasable,
  444              release_detail=facts.release_detail,
  445              detail=detail,
  446              last_transition=record.last_transition,
  447              error=record.error,
  448          )
  449          return snapshot, evidence
  450  
  451      def snapshot(self, robot_id: str) -> RobotRuntimeSnapshot:
  452          return self.observe(robot_id)[0]
  453  
  454      @staticmethod
  455      def _permission(kind: CommandKind, problem: Optional[ApiProblem]) -> CommandPermission:
  456          if problem is None:
  457              return CommandPermission(kind=kind.value, allowed=True)
  458          reason = (problem.details or {}).get("reason")
  459          if reason is None:
  460              reason = {
  461                  ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH: CommandReason.COMMANDS_DISABLED.value,
  462                  ErrorCode.CAPABILITY_UNAVAILABLE: CommandReason.CAPABILITY_UNAVAILABLE.value,
  463                  ErrorCode.CAPABILITY_UNSUPPORTED: CommandReason.CAPABILITY_UNAVAILABLE.value,
  464              }.get(problem.code, CommandReason.COMMANDS_DISABLED.value)
  465          return CommandPermission(kind=kind.value, allowed=False, code=problem.code, reason=reason, message=problem.message)
  466  
  467      def _command_problem(
  468          self, adapter: RobotAdapter, selected: bool, evidence: RuntimeEvidence, kind: CommandKind = CommandKind.MOVEMENT
  469      ) -> Optional[ApiProblem]:
  470          """Why a command of ``kind`` for this robot would be refused now, or None."""
  471          problem = RobotScope.integration_problem(adapter.descriptor)
  472          if problem is not None:
  473              return problem
  474          commands = [adapter.availability(key) for key in PATH_KEYS if key != "telemetry"]
  475          if not any(p.available for p in commands):
  476              first = commands[0]
  477              return ApiProblem(first.error_code or ErrorCode.CAPABILITY_UNAVAILABLE, first.detail, robot_id=adapter.robot_id)
  478          if not selected:
  479              return ApiProblem(
  480                  ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH,
  481                  f"{adapter.descriptor.name} is not the active robot; its commands are refused",
  482                  robot_id=adapter.robot_id,
  483              )
  484          return self._lifecycle_block(adapter.robot_id, f"{kind.value} command", kind, evidence)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot runtime and connection lifecycle (Stage 10): ``RobotRuntimeManager``. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The one owner of runtime lifecycle state in a backend process: | Statement / continuation | Contributes The one owner of runtime lifecycle state in a backend process: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | Browser -&gt; common API -&gt; RobotRuntimeManager -&gt; RobotRegistry -&gt; RobotAdapter | Statement / continuation | Contributes Browser -&gt; common API -&gt; RobotRuntimeManager -&gt; RobotRegistry -&gt; RobotAdapter to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | -&gt; robot runtime lifecycle (Booster feed / R1 state reception) | Statement / continuation | Contributes -&gt; robot runtime lifecycle (Booster feed / R1 state reception) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | It coordinates adapter resolution, runtime loading, start and stop, robot | Statement / continuation | Contributes It coordinates adapter resolution, runtime loading, start and stop, robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | switching, lifecycle errors and snapshots. It is not a command authority: it | Statement / continuation | Contributes switching, lifecycle errors and snapshots. It is not a command authority: it to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | implements no command, and it only *refuses* commands (through the existing | Statement / continuation | Contributes implements no command, and it only *refuses* commands (through the existing to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | command guard, ``command_block``) while a robot is in no state to take one. | Statement / continuation | Contributes command guard, ``command_block``) while a robot is in no state to take one. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | Policy (docs/stage10_runtime_connection_manager.md): | Statement / continuation | Contributes Policy (docs/stage10_runtime_connection_manager.md): to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | * One runtime per process. The first robot whose runtime is loaded owns the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 | process runtime slot (``owner_robot_id``); loading another robot is refused | Statement / continuation | Contributes process runtime slot (``owner_robot_id``); loading another robot is refused to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | until the owner is released. Every other robot is metadata-only here. | Statement / continuation | Contributes until the owner is released. Every other robot is metadata-only here. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | Dual-robot mock mode is the one exception: while the owner is a mock feed, | Statement / continuation | Contributes Dual-robot mock mode is the one exception: while the owner is a mock feed, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | another robot's *simulated* runtime (``RobotAdapter.simulated_runtime``: no | Statement / continuation | Contributes another robot's *simulated* runtime (``RobotAdapter.simulated_runtime``: no to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | transport, no vendor stack, nothing process-global) may be co-hosted | Statement / continuation | Contributes transport, no vendor stack, nothing process-global) may be co-hosted to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | (``hosted_robot_ids``). A real runtime is never co-hosted. | Statement / continuation | Contributes (``hosted_robot_ids``). A real runtime is never co-hosted. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | * Selection does not move runtime ownership. Switching the active robot | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 23 | changes the operator's focus and the command target (Stage 05 guard), sends | Statement / continuation | Contributes changes the operator's focus and the command target (Stage 05 guard), sends to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | nothing to either robot, and never loads or stops a runtime. | Statement / continuation | Contributes nothing to either robot, and never loads or stops a runtime. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | * A runtime that cannot be stopped in-process (``RuntimeNotReleasable``, e.g. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | the R1's process-global DDS) keeps running and says so; nothing pretends it | Statement / continuation | Contributes the R1's process-global DDS) keeps running and says so; nothing pretends it to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | was released. | Statement / continuation | Contributes was released. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | * The active robot itself stays in the registry (single source); the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | manager delegates ``active()`` to it. | Statement / continuation | Contributes manager delegates ``active()`` to it. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | import logging | Python import | import logging | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 36 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 37 | from dataclasses import dataclass, replace | Python import | from dataclasses import dataclass, replace | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 38 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 41 | from app.models.common import ErrorCode | Python import | from app.models.common import ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 42 | from app.models.robots import RobotDescriptor | Python import | from app.models.robots import RobotDescriptor | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 43 | from app.models.runtime import CommandPermission, ConnectionState, RobotRuntimeSnapshot, RuntimeEvidence, RuntimeState | Python import | from app.models.runtime import CommandPermission, ConnectionState, RobotRuntimeSnapshot, RuntimeEvidence, RuntimeState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 44 | from app.models.status import DataSource, Severity | Python import | from app.models.status import DataSource, Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 45 | from app.robots.base import RobotAdapter | Python import | from app.robots.base import RobotAdapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 46 | from app.robots.paths import ( | Python import | from app.robots.paths import PATH_KEYS, AdapterAttachError, AdapterContext, RobotPaths, RuntimeNotReleasable, RuntimeUnavailable | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 47 | PATH_KEYS, | Statement / continuation | Contributes PATH_KEYS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | AdapterAttachError, | Statement / continuation | Contributes AdapterAttachError, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | AdapterContext, | Statement / continuation | Contributes AdapterContext, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | RobotPaths, | Statement / continuation | Contributes RobotPaths, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | RuntimeNotReleasable, | Statement / continuation | Contributes RuntimeNotReleasable, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | RuntimeUnavailable, | Statement / continuation | Contributes RuntimeUnavailable, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 55 | from app.services.command_policy import CommandConditions, CommandKind, CommandReason, command_path_connection, command_refusal | Python import | from app.services.command_policy import CommandConditions, CommandKind, CommandReason, command_path_connection, command_refusal | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 56 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 57 | from app.services.physical_policy import PRODUCTION_POLICY, PhysicalExecutionPolicy, PhysicalExecutionService | Python import | from app.services.physical_policy import PRODUCTION_POLICY, PhysicalExecutionPolicy, PhysicalExecutionService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 58 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 59 | from app.services.robot_scope import RobotScope | Python import | from app.services.robot_scope import RobotScope | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | logger = logging.getLogger(__name__) | Assignment / annotation | Updates logger from logging.getLogger(__name__). | Evaluated in module / file scope; state changes may affect later calls. | logger |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | # Lifecycle states in which a runtime object exists in this process. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 64 | _LOADED_STATES = frozenset({RuntimeState.LOADED, RuntimeState.STARTING, RuntimeState.RUNNING, RuntimeState.STOPPING}) | Assignment / annotation | Updates _LOADED_STATES from frozenset({RuntimeState.LOADED, RuntimeState.STARTING, RuntimeState.RUNNING, RuntimeState.STOPPING}). | Evaluated in module / file scope; state changes may affect later calls. | _LOADED_STATES |
| 65 | # Connection states in which only STOP is accepted (Stage 01 section 11). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | class RuntimeOwnershipConflict(RuntimeUnavailable): | Class definition | Binds RuntimeOwnershipConflict with bases RuntimeUnavailable. | Class body is evaluated when the definition is reached. | RuntimeOwnershipConflict |
| 69 | """Another robot owns this process's runtime slot (one runtime per process).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 73 | class _Record: | Class definition | Binds _Record with bases object. | Class body is evaluated when the definition is reached. | _Record |
| 74 | state: RuntimeState = RuntimeState.UNLOADED | Assignment / annotation | Updates state from RuntimeState.UNLOADED. | Evaluated in _Record; state changes may affect later calls. | state |
| 75 | # Unix epoch ms of the last transition; None = never transitioned. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | last_transition: Optional[float] = None | Assignment / annotation | Updates last_transition from None. | Evaluated in _Record; state changes may affect later calls. | last_transition |
| 77 | # Operator-facing reason of the last failure or refusal (never a traceback). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 78 | error: Optional[str] = None | Assignment / annotation | Updates error from None. | Evaluated in _Record; state changes may affect later calls. | error |
| 79 | # Standing fact about the runtime, e.g. "held until process exit". | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 80 | note: Optional[str] = None | Assignment / annotation | Updates note from None. | Evaluated in _Record; state changes may affect later calls. | note |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | class RobotRuntimeManager: | Class definition | Binds RobotRuntimeManager with bases object. | Class body is evaluated when the definition is reached. | RobotRuntimeManager |
| 84 | def __init__( | Function definition | Binds __init__ with arguments self, registry: RobotRegistry, settings: Settings, logs: LogService, physical_policy: PhysicalExecutionPolicy=PRODUCTION_POLICY . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 85 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 86 | registry: RobotRegistry, | Statement / continuation | Contributes registry: RobotRegistry, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 87 | settings: Settings, | Statement / continuation | Contributes settings: Settings, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 88 | logs: LogService, | Statement / continuation | Contributes logs: LogService, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 89 | physical_policy: PhysicalExecutionPolicy = PRODUCTION_POLICY, | Statement / continuation | Contributes physical_policy: PhysicalExecutionPolicy = PRODUCTION_POLICY, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 90 | ) -&gt; None: | Statement / continuation | Contributes ) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 91 | self._registry = registry | Assignment / annotation | Updates self._registry from registry. | Evaluated in RobotRuntimeManager.__init__; state changes may affect later calls. | self._registry |
| 92 | self._scope = RobotScope(registry) | Assignment / annotation | Updates self._scope from RobotScope(registry). | Evaluated in RobotRuntimeManager.__init__; state changes may affect later calls. | self._scope |
| 93 | self._settings = settings | Assignment / annotation | Updates self._settings from settings. | Evaluated in RobotRuntimeManager.__init__; state changes may affect later calls. | self._settings |
| 94 | self._logs = logs | Assignment / annotation | Updates self._logs from logs. | Evaluated in RobotRuntimeManager.__init__; state changes may affect later calls. | self._logs |
| 95 | self._lock = threading.RLock() | Assignment / annotation | Updates self._lock from threading.RLock(). | Evaluated in RobotRuntimeManager.__init__; state changes may affect later calls. | self._lock |
| 96 | # Serializes loads: at most one construction per runtime, one owner. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 97 | self._load_lock = threading.Lock() | Assignment / annotation | Updates self._load_lock from threading.Lock(). | Evaluated in RobotRuntimeManager.__init__; state changes may affect later calls. | self._load_lock |
| 98 | self._records: dict[str, _Record] = {d.id: _Record() for d in registry.list()} | Assignment / annotation | Updates self._records from {d.id: _Record() for d in registry.list()}. | Evaluated in RobotRuntimeManager.__init__; state changes may affect later calls. | self._records |
| 99 | self._owner: Optional[str] = None | Assignment / annotation | Updates self._owner from None. | Evaluated in RobotRuntimeManager.__init__; state changes may affect later calls. | self._owner |
| 100 | # Simulated runtimes co-hosted beside a mock-feed owner (dual-robot mock mode). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 101 | self._hosted: set[str] = set() | Assignment / annotation | Updates self._hosted from set(). | Evaluated in RobotRuntimeManager.__init__; state changes may affect later calls. | self._hosted |
| 102 | # (from robot, to robot) while the active robot changes. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 103 | self._switching: Optional[tuple[str, str]] = None | Assignment / annotation | Updates self._switching from None. | Evaluated in RobotRuntimeManager.__init__; state changes may affect later calls. | self._switching |
| 104 | # Stage 22: the physical execution gate, judged with this manager's command guard. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 105 | self.physical = PhysicalExecutionService(registry, self, physical_policy) | Assignment / annotation | Updates self.physical from PhysicalExecutionService(registry, self, physical_policy). | Evaluated in RobotRuntimeManager.__init__; state changes may affect later calls. | self.physical |
| 106 | # Stage 19: every adapter gets the command guard (this manager) once, runtime or not. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 107 | for adapter in registry.adapters(): | Iteration | Binds adapter for members of registry.adapters(). | Repeats the enclosed operations in RobotRuntimeManager.__init__. | Loop body |
| 108 | adapter.bind(AdapterContext(settings=settings, logs=logs, active=self, physical=self.physical)) | Function or method call | Applies adapter.bind to AdapterContext(settings=settings, logs=logs, active=self, physical=self.physical). | Runs when RobotRuntimeManager.__init__ reaches the expression. | adapter.bind |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | # ---- ownership ------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager; effects depend on adjacent lines. | Enclosing construct |
| 113 | def owner_robot_id(self) -&gt; Optional[str]: | Function definition | Binds owner_robot_id with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | owner_robot_id |
| 114 | """Robot whose runtime this process owns, None before any load.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 115 | return self._owner | Return | Exits with self._owner. | Control and any result return to the caller. | Caller |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager; effects depend on adjacent lines. | Enclosing construct |
| 118 | def hosted_robot_ids(self) -&gt; tuple[str, ...]: | Function definition | Binds hosted_robot_ids with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | hosted_robot_ids |
| 119 | """Every robot whose runtime is loaded in this process: the owner first, then co-hosted simulations.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 120 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 121 | return tuple(([self._owner] if self._owner else []) + sorted(self._hosted)) | Return | Exits with tuple(([self._owner] if self._owner else []) + sorted(self._hosted)). | Control and any result return to the caller. | Caller |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | def _co_hostable(self, adapter: RobotAdapter) -&gt; bool: | Function definition | Binds _co_hostable with arguments self, adapter: RobotAdapter . | Defines the callable during module or class initialization; body runs on invocation. | _co_hostable |
| 124 | """A simulated runtime beside a mock-feed owner (both hold no process resources).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 125 | if self._owner is None: | Conditional | Checks self._owner is None. | Only the matching branch executes in RobotRuntimeManager._co_hostable. | Branch body |
| 126 | return False | Return | Exits with False. | Control and any result return to the caller. | Caller |
| 127 | owner_telemetry = self._adapter(self._owner).paths.telemetry | Assignment / annotation | Updates owner_telemetry from self._adapter(self._owner).paths.telemetry. | Evaluated in RobotRuntimeManager._co_hostable; state changes may affect later calls. | owner_telemetry |
| 128 | return (owner_telemetry is not None and owner_telemetry.source == DataSource.MOCK | Return | Exits with owner_telemetry is not None and owner_telemetry.source == DataSource.MOCK and adapter.simulated_runtime(self._settings). | Control and any result return to the caller. | Caller |
| 129 | and adapter.simulated_runtime(self._settings)) | Function or method call | Applies adapter.simulated_runtime to self._settings. | Runs when RobotRuntimeManager._co_hostable reaches the expression. | adapter.simulated_runtime |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | def state(self, robot_id: str) -&gt; RuntimeState: | Function definition | Binds state with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | state |
| 132 | return self._records[robot_id].state | Return | Exits with self._records[robot_id].state. | Control and any result return to the caller. | Caller |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | def _adapter(self, robot_id: str) -&gt; RobotAdapter: | Function definition | Binds _adapter with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | _adapter |
| 135 | return self._scope.resolve(robot_id) | Return | Exits with self._scope.resolve(robot_id). | Control and any result return to the caller. | Caller |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | def _transition( | Function definition | Binds _transition with arguments self, robot_id: str, state: RuntimeState, *, error: Optional[str]=None, note: Optional[str]=None . | Defines the callable during module or class initialization; body runs on invocation. | _transition |
| 138 | self, robot_id: str, state: RuntimeState, *, error: Optional[str] = None, note: Optional[str] = None | Statement / continuation | Contributes self, robot_id: str, state: RuntimeState, *, error: Optional[str] = None, note: Optional[str] = None to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager._transition; effects depend on adjacent lines. | Enclosing construct |
| 139 | ) -&gt; None: | Statement / continuation | Contributes ) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager._transition; effects depend on adjacent lines. | Enclosing construct |
| 140 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 141 | old = self._records[robot_id] | Assignment / annotation | Updates old from self._records[robot_id]. | Evaluated in RobotRuntimeManager._transition; state changes may affect later calls. | old |
| 142 | self._records[robot_id] = _Record( | Assignment / annotation | Updates self._records[robot_id] from _Record(state=state, last_transition=time.time() * 1000.0, error=error, note=note if note is not None else old.note). | Evaluated in RobotRuntimeManager._transition; state changes may affect later calls. | self._records[robot_id] |
| 143 | state=state, last_transition=time.time() * 1000.0, error=error, note=note if note is not None else old.note | Function or method call | Applies time.time to the configured arguments. | Runs when RobotRuntimeManager._transition reaches the expression. | time.time |
| 144 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 145 | severity = Severity.ERROR if state == RuntimeState.FAILED else Severity.WARN if error else Severity.INFO | Assignment / annotation | Updates severity from Severity.ERROR if state == RuntimeState.FAILED else Severity.WARN if error else Severity.INFO. | Evaluated in RobotRuntimeManager._transition; state changes may affect later calls. | severity |
| 146 | reason = f" ({error})" if error else "" | Assignment / annotation | Updates reason from f' ({error})' if error else ''. | Evaluated in RobotRuntimeManager._transition; state changes may affect later calls. | reason |
| 147 | self._logs.add(severity, "runtime", f"{robot_id} runtime: {old.state.value} -&gt; {state.value}{reason}", robot_id=robot_id, | Function or method call | Applies self._logs.add to severity, 'runtime', f'{robot_id} runtime: {old.state.value} -&gt; {state.value}{reason}'. | Runs when RobotRuntimeManager._transition reaches the expression. | self._logs.add |
| 148 | category="runtime", code="runtime_transition", details={"from": old.state.value, "to": state.value}) | Statement / continuation | Contributes category="runtime", code="runtime_transition", details={"from": old.state.value, "to": state.value}) to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager._transition; effects depend on adjacent lines. | Enclosing construct |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | def _refuse(self, robot_id: str, error: str) -&gt; None: | Function definition | Binds _refuse with arguments self, robot_id: str, error: str . | Defines the callable during module or class initialization; body runs on invocation. | _refuse |
| 151 | """Record a refusal without a state change.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 152 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 153 | self._records[robot_id] = replace(self._records[robot_id], error=error) | Assignment / annotation | Updates self._records[robot_id] from replace(self._records[robot_id], error=error). | Evaluated in RobotRuntimeManager._refuse; state changes may affect later calls. | self._records[robot_id] |
| 154 | self._logs.add(Severity.WARN, "runtime", f"{robot_id} runtime: {error}", robot_id=robot_id, category="runtime", code="runtime_refused") | Function or method call | Applies self._logs.add to Severity.WARN, 'runtime', f'{robot_id} runtime: {error}'. | Runs when RobotRuntimeManager._refuse reaches the expression. | self._logs.add |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | # ---- lifecycle ------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | def load(self, robot_id: str, feed: Any = None) -&gt; RobotPaths: | Function definition | Binds load with arguments self, robot_id: str, feed: Any=None . | Defines the callable during module or class initialization; body runs on invocation. | load |
| 159 | """Build ``robot_id``'s runtime in this process (once) and return its paths. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | Raises ``RuntimeOwnershipConflict`` while another robot owns the slot, | Statement / continuation | Contributes Raises ``RuntimeOwnershipConflict`` while another robot owns the slot, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.load; effects depend on adjacent lines. | Enclosing construct |
| 162 | ``RuntimeUnavailable`` / ``AdapterAttachError`` when the robot cannot | Statement / continuation | Contributes ``RuntimeUnavailable`` / ``AdapterAttachError`` when the robot cannot to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.load; effects depend on adjacent lines. | Enclosing construct |
| 163 | be hosted here (state UNAVAILABLE), anything else on failure (FAILED). | Statement / continuation | Contributes be hosted here (state UNAVAILABLE), anything else on failure (FAILED). to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.load; effects depend on adjacent lines. | Enclosing construct |
| 164 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.load; effects depend on adjacent lines. | Enclosing construct |
| 165 | adapter = self._adapter(robot_id) | Assignment / annotation | Updates adapter from self._adapter(robot_id). | Evaluated in RobotRuntimeManager.load; state changes may affect later calls. | adapter |
| 166 | with self._load_lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 167 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 168 | record = self._records[robot_id] | Assignment / annotation | Updates record from self._records[robot_id]. | Evaluated in RobotRuntimeManager.load; state changes may affect later calls. | record |
| 169 | if (self._owner == robot_id or robot_id in self._hosted) and record.state in _LOADED_STATES: | Conditional | Checks (self._owner == robot_id or robot_id in self._hosted) and record.state in _LOADED_STATES. | Only the matching branch executes in RobotRuntimeManager.load. | Branch body |
| 170 | return adapter.paths | Return | Exits with adapter.paths. | Control and any result return to the caller. | Caller |
| 171 | co_hosted = self._owner is not None and self._owner != robot_id | Assignment / annotation | Updates co_hosted from self._owner is not None and self._owner != robot_id. | Evaluated in RobotRuntimeManager.load; state changes may affect later calls. | co_hosted |
| 172 | if co_hosted and not self._co_hostable(adapter): | Conditional | Checks co_hosted and (not self._co_hostable(adapter)). | Only the matching branch executes in RobotRuntimeManager.load. | Branch body |
| 173 | message = ( | Assignment / annotation | Updates message from f'refused: this backend process owns the {self._owner} runtime (one robot runtime per process)'. | Evaluated in RobotRuntimeManager.load; state changes may affect later calls. | message |
| 174 | f"refused: this backend process owns the {self._owner} runtime " | Statement / continuation | Contributes f"refused: this backend process owns the {self._owner} runtime " to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.load; effects depend on adjacent lines. | Enclosing construct |
| 175 | "(one robot runtime per process)" | Statement / continuation | Contributes "(one robot runtime per process)" to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.load; effects depend on adjacent lines. | Enclosing construct |
| 176 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 177 | self._refuse(robot_id, message) | Function or method call | Applies self._refuse to robot_id, message. | Runs when RobotRuntimeManager.load reaches the expression. | self._refuse |
| 178 | raise RuntimeOwnershipConflict(message) | Exception | Raises RuntimeOwnershipConflict(message). | Unwinds until a compatible handler catches it. | Exception handlers |
| 179 | if not co_hosted: | Conditional | Checks not co_hosted. | Only the matching branch executes in RobotRuntimeManager.load. | Branch body |
| 180 | self._owner = robot_id | Assignment / annotation | Updates self._owner from robot_id. | Evaluated in RobotRuntimeManager.load; state changes may affect later calls. | self._owner |
| 181 | self._transition(robot_id, RuntimeState.LOADING) | Function or method call | Applies self._transition to robot_id, RuntimeState.LOADING. | Runs when RobotRuntimeManager.load reaches the expression. | self._transition |
| 182 | context = AdapterContext(settings=self._settings, logs=self._logs, active=self, feed=feed, physical=self.physical) | Assignment / annotation | Updates context from AdapterContext(settings=self._settings, logs=self._logs, active=self, feed=feed, physical=self.physical). | Evaluated in RobotRuntimeManager.load; state changes may affect later calls. | context |
| 183 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.load; effects depend on adjacent lines. | Enclosing construct |
| 184 | paths = adapter.load_runtime(context) | Assignment / annotation | Updates paths from adapter.load_runtime(context). | Evaluated in RobotRuntimeManager.load; state changes may affect later calls. | paths |
| 185 | except (RuntimeUnavailable, AdapterAttachError) as exc: | Statement / continuation | Contributes except (RuntimeUnavailable, AdapterAttachError) as exc: to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.load; effects depend on adjacent lines. | Enclosing construct |
| 186 | if not co_hosted: | Conditional | Checks not co_hosted. | Only the matching branch executes in RobotRuntimeManager.load. | Branch body |
| 187 | self._owner = None | Assignment / annotation | Updates self._owner from None. | Evaluated in RobotRuntimeManager.load; state changes may affect later calls. | self._owner |
| 188 | self._transition(robot_id, RuntimeState.UNAVAILABLE, error=str(exc)) | Function or method call | Applies self._transition to robot_id, RuntimeState.UNAVAILABLE. | Runs when RobotRuntimeManager.load reaches the expression. | self._transition |
| 189 | raise | Exception | Raises the current failure. | Unwinds until a compatible handler catches it. | Exception handlers |
| 190 | except Exception as exc: | Statement / continuation | Contributes except Exception as exc: to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.load; effects depend on adjacent lines. | Enclosing construct |
| 191 | if not co_hosted: | Conditional | Checks not co_hosted. | Only the matching branch executes in RobotRuntimeManager.load. | Branch body |
| 192 | self._owner = None | Assignment / annotation | Updates self._owner from None. | Evaluated in RobotRuntimeManager.load; state changes may affect later calls. | self._owner |
| 193 | logger.exception("Loading the %s runtime failed", robot_id) | Function or method call | Applies logger.exception to 'Loading the %s runtime failed', robot_id. | Runs when RobotRuntimeManager.load reaches the expression. | logger.exception |
| 194 | self._transition(robot_id, RuntimeState.FAILED, error=f"load failed ({type(exc).__name__}); see the backend log") | Function or method call | Applies self._transition to robot_id, RuntimeState.FAILED. | Runs when RobotRuntimeManager.load reaches the expression. | self._transition |
| 195 | raise | Exception | Raises the current failure. | Unwinds until a compatible handler catches it. | Exception handlers |
| 196 | if co_hosted: | Conditional | Checks co_hosted. | Only the matching branch executes in RobotRuntimeManager.load. | Branch body |
| 197 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 198 | self._hosted.add(robot_id) | Function or method call | Applies self._hosted.add to robot_id. | Runs when RobotRuntimeManager.load reaches the expression. | self._hosted.add |
| 199 | self._transition(robot_id, RuntimeState.LOADED) | Function or method call | Applies self._transition to robot_id, RuntimeState.LOADED. | Runs when RobotRuntimeManager.load reaches the expression. | self._transition |
| 200 | return paths | Return | Exits with paths. | Control and any result return to the caller. | Caller |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | async def start(self, robot_id: Optional[str] = None) -&gt; RuntimeState: | Asynchronous function | Binds start with arguments self, robot_id: Optional[str]=None . | Body runs when called; await points may yield to the event loop. | start |
| 203 | """Start the loaded runtime's transport / state reception. Never raises. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | A refusal (``RuntimeUnavailable``, e.g. DDS not owned) leaves it LOADED | Statement / continuation | Contributes A refusal (``RuntimeUnavailable``, e.g. DDS not owned) leaves it LOADED to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.start; effects depend on adjacent lines. | Enclosing construct |
| 206 | with the reason; any other exception marks it FAILED. | Statement / continuation | Contributes with the reason; any other exception marks it FAILED. to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.start; effects depend on adjacent lines. | Enclosing construct |
| 207 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.start; effects depend on adjacent lines. | Enclosing construct |
| 208 | robot_id = robot_id or self._owner | Assignment / annotation | Updates robot_id from robot_id or self._owner. | Evaluated in RobotRuntimeManager.start; state changes may affect later calls. | robot_id |
| 209 | if robot_id is None: | Conditional | Checks robot_id is None. | Only the matching branch executes in RobotRuntimeManager.start. | Branch body |
| 210 | return RuntimeState.UNLOADED | Return | Exits with RuntimeState.UNLOADED. | Control and any result return to the caller. | Caller |
| 211 | state = self.state(robot_id) | Assignment / annotation | Updates state from self.state(robot_id). | Evaluated in RobotRuntimeManager.start; state changes may affect later calls. | state |
| 212 | if state != RuntimeState.LOADED: | Conditional | Checks state != RuntimeState.LOADED. | Only the matching branch executes in RobotRuntimeManager.start. | Branch body |
| 213 | return state | Return | Exits with state. | Control and any result return to the caller. | Caller |
| 214 | handle = self._adapter(robot_id).paths.runtime | Assignment / annotation | Updates handle from self._adapter(robot_id).paths.runtime. | Evaluated in RobotRuntimeManager.start; state changes may affect later calls. | handle |
| 215 | if handle is None: | Conditional | Checks handle is None. | Only the matching branch executes in RobotRuntimeManager.start. | Branch body |
| 216 | self._refuse(robot_id, "start refused: the runtime has nothing to start") | Function or method call | Applies self._refuse to robot_id, 'start refused: the runtime has nothing to start'. | Runs when RobotRuntimeManager.start reaches the expression. | self._refuse |
| 217 | return state | Return | Exits with state. | Control and any result return to the caller. | Caller |
| 218 | self._transition(robot_id, RuntimeState.STARTING) | Function or method call | Applies self._transition to robot_id, RuntimeState.STARTING. | Runs when RobotRuntimeManager.start reaches the expression. | self._transition |
| 219 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.start; effects depend on adjacent lines. | Enclosing construct |
| 220 | await handle.start() | Function or method call | Applies handle.start to the configured arguments. | Runs when RobotRuntimeManager.start reaches the expression. | handle.start |
| 221 | except RuntimeUnavailable as exc: | Statement / continuation | Contributes except RuntimeUnavailable as exc: to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.start; effects depend on adjacent lines. | Enclosing construct |
| 222 | self._transition(robot_id, RuntimeState.LOADED, error=f"start refused: {exc}") | Function or method call | Applies self._transition to robot_id, RuntimeState.LOADED. | Runs when RobotRuntimeManager.start reaches the expression. | self._transition |
| 223 | except Exception as exc:  # noqa: BLE001 - recorded as FAILED, reported by health | Statement / continuation | Contributes except Exception as exc: # noqa: BLE001 - recorded as FAILED, reported by health to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.start; effects depend on adjacent lines. | Enclosing construct |
| 224 | logger.exception("Starting the %s runtime failed", robot_id) | Function or method call | Applies logger.exception to 'Starting the %s runtime failed', robot_id. | Runs when RobotRuntimeManager.start reaches the expression. | logger.exception |
| 225 | self._transition(robot_id, RuntimeState.FAILED, error=f"start failed ({type(exc).__name__}); see the backend log") | Function or method call | Applies self._transition to robot_id, RuntimeState.FAILED. | Runs when RobotRuntimeManager.start reaches the expression. | self._transition |
| 226 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.start; effects depend on adjacent lines. | Enclosing construct |
| 227 | self._transition(robot_id, RuntimeState.RUNNING) | Function or method call | Applies self._transition to robot_id, RuntimeState.RUNNING. | Runs when RobotRuntimeManager.start reaches the expression. | self._transition |
| 228 | return self.state(robot_id) | Return | Exits with self.state(robot_id). | Control and any result return to the caller. | Caller |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | async def start_all(self) -&gt; None: | Asynchronous function | Binds start_all with arguments self . | Body runs when called; await points may yield to the event loop. | start_all |
| 231 | """Start every loaded runtime: the owner, then co-hosted simulations. Never raises.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 232 | for robot_id in self.hosted_robot_ids: | Iteration | Binds robot_id for members of self.hosted_robot_ids. | Repeats the enclosed operations in RobotRuntimeManager.start_all. | Loop body |
| 233 | await self.start(robot_id) | Function or method call | Applies self.start to robot_id. | Runs when RobotRuntimeManager.start_all reaches the expression. | self.start |
| 234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 235 | async def stop_all(self) -&gt; None: | Asynchronous function | Binds stop_all with arguments self . | Body runs when called; await points may yield to the event loop. | stop_all |
| 236 | """Stop co-hosted simulations, then the owner. Never raises.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 237 | for robot_id in reversed(self.hosted_robot_ids): | Iteration | Binds robot_id for members of reversed(self.hosted_robot_ids). | Repeats the enclosed operations in RobotRuntimeManager.stop_all. | Loop body |
| 238 | await self.stop(robot_id) | Function or method call | Applies self.stop to robot_id. | Runs when RobotRuntimeManager.stop_all reaches the expression. | self.stop |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | async def stop(self, robot_id: Optional[str] = None) -&gt; RuntimeState: | Asynchronous function | Binds stop with arguments self, robot_id: Optional[str]=None . | Body runs when called; await points may yield to the event loop. | stop |
| 241 | """Stop the runtime's transport. Never raises. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | ``RuntimeNotReleasable``: it keeps running until the process exits, | Statement / continuation | Contributes ``RuntimeNotReleasable``: it keeps running until the process exits, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.stop; effects depend on adjacent lines. | Enclosing construct |
| 244 | and the snapshot says so. | Statement / continuation | Contributes and the snapshot says so. to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.stop; effects depend on adjacent lines. | Enclosing construct |
| 245 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.stop; effects depend on adjacent lines. | Enclosing construct |
| 246 | robot_id = robot_id or self._owner | Assignment / annotation | Updates robot_id from robot_id or self._owner. | Evaluated in RobotRuntimeManager.stop; state changes may affect later calls. | robot_id |
| 247 | if robot_id is None: | Conditional | Checks robot_id is None. | Only the matching branch executes in RobotRuntimeManager.stop. | Branch body |
| 248 | return RuntimeState.UNLOADED | Return | Exits with RuntimeState.UNLOADED. | Control and any result return to the caller. | Caller |
| 249 | state = self.state(robot_id) | Assignment / annotation | Updates state from self.state(robot_id). | Evaluated in RobotRuntimeManager.stop; state changes may affect later calls. | state |
| 250 | if state != RuntimeState.RUNNING: | Conditional | Checks state != RuntimeState.RUNNING. | Only the matching branch executes in RobotRuntimeManager.stop. | Branch body |
| 251 | return state | Return | Exits with state. | Control and any result return to the caller. | Caller |
| 252 | handle = self._adapter(robot_id).paths.runtime | Assignment / annotation | Updates handle from self._adapter(robot_id).paths.runtime. | Evaluated in RobotRuntimeManager.stop; state changes may affect later calls. | handle |
| 253 | self._transition(robot_id, RuntimeState.STOPPING) | Function or method call | Applies self._transition to robot_id, RuntimeState.STOPPING. | Runs when RobotRuntimeManager.stop reaches the expression. | self._transition |
| 254 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.stop; effects depend on adjacent lines. | Enclosing construct |
| 255 | if handle is not None: | Conditional | Checks handle is not None. | Only the matching branch executes in RobotRuntimeManager.stop. | Branch body |
| 256 | await handle.stop() | Function or method call | Applies handle.stop to the configured arguments. | Runs when RobotRuntimeManager.stop reaches the expression. | handle.stop |
| 257 | except RuntimeNotReleasable as exc: | Statement / continuation | Contributes except RuntimeNotReleasable as exc: to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.stop; effects depend on adjacent lines. | Enclosing construct |
| 258 | self._transition(robot_id, RuntimeState.RUNNING, note=f"Held until process exit: {exc}") | Function or method call | Applies self._transition to robot_id, RuntimeState.RUNNING. | Runs when RobotRuntimeManager.stop reaches the expression. | self._transition |
| 259 | except Exception as exc:  # noqa: BLE001 | Statement / continuation | Contributes except Exception as exc: # noqa: BLE001 to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.stop; effects depend on adjacent lines. | Enclosing construct |
| 260 | logger.exception("Stopping the %s runtime failed", robot_id) | Function or method call | Applies logger.exception to 'Stopping the %s runtime failed', robot_id. | Runs when RobotRuntimeManager.stop reaches the expression. | logger.exception |
| 261 | self._transition(robot_id, RuntimeState.FAILED, error=f"stop failed ({type(exc).__name__}); see the backend log") | Function or method call | Applies self._transition to robot_id, RuntimeState.FAILED. | Runs when RobotRuntimeManager.stop reaches the expression. | self._transition |
| 262 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.stop; effects depend on adjacent lines. | Enclosing construct |
| 263 | self._transition(robot_id, RuntimeState.LOADED) | Function or method call | Applies self._transition to robot_id, RuntimeState.LOADED. | Runs when RobotRuntimeManager.stop reaches the expression. | self._transition |
| 264 | return self.state(robot_id) | Return | Exits with self.state(robot_id). | Control and any result return to the caller. | Caller |
| 265 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 266 | async def release(self, robot_id: str) -&gt; None: | Asynchronous function | Binds release with arguments self, robot_id: str . | Body runs when called; await points may yield to the event loop. | release |
| 267 | """Stop and unload ``robot_id``'s runtime and free the process slot. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | Raises ``RuntimeNotReleasable`` (state unchanged) when the runtime | Statement / continuation | Contributes Raises ``RuntimeNotReleasable`` (state unchanged) when the runtime to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.release; effects depend on adjacent lines. | Enclosing construct |
| 270 | cannot be given up inside this process. | Statement / continuation | Contributes cannot be given up inside this process. to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.release; effects depend on adjacent lines. | Enclosing construct |
| 271 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.release; effects depend on adjacent lines. | Enclosing construct |
| 272 | if self.state(robot_id) == RuntimeState.RUNNING: | Conditional | Checks self.state(robot_id) == RuntimeState.RUNNING. | Only the matching branch executes in RobotRuntimeManager.release. | Branch body |
| 273 | await self.stop(robot_id) | Function or method call | Applies self.stop to robot_id. | Runs when RobotRuntimeManager.release reaches the expression. | self.stop |
| 274 | if self.state(robot_id) == RuntimeState.RUNNING: | Conditional | Checks self.state(robot_id) == RuntimeState.RUNNING. | Only the matching branch executes in RobotRuntimeManager.release. | Branch body |
| 275 | raise RuntimeNotReleasable(self._records[robot_id].note or "runtime cannot be stopped in this process") | Exception | Raises RuntimeNotReleasable(self._records[robot_id].note or 'runtime cannot be stopped in this process'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 276 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.release; effects depend on adjacent lines. | Enclosing construct |
| 277 | self._adapter(robot_id).release_runtime() | Function or method call | Applies self._adapter(robot_id).release_runtime to the configured arguments. | Runs when RobotRuntimeManager.release reaches the expression. | self._adapter(robot_id).release_runtime |
| 278 | except RuntimeNotReleasable as exc: | Statement / continuation | Contributes except RuntimeNotReleasable as exc: to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.release; effects depend on adjacent lines. | Enclosing construct |
| 279 | self._refuse(robot_id, f"release refused: {exc}") | Function or method call | Applies self._refuse to robot_id, f'release refused: {exc}'. | Runs when RobotRuntimeManager.release reaches the expression. | self._refuse |
| 280 | raise | Exception | Raises the current failure. | Unwinds until a compatible handler catches it. | Exception handlers |
| 281 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 282 | if self._owner == robot_id: | Conditional | Checks self._owner == robot_id. | Only the matching branch executes in RobotRuntimeManager.release. | Branch body |
| 283 | self._owner = None | Assignment / annotation | Updates self._owner from None. | Evaluated in RobotRuntimeManager.release; state changes may affect later calls. | self._owner |
| 284 | self._hosted.discard(robot_id) | Function or method call | Applies self._hosted.discard to robot_id. | Runs when RobotRuntimeManager.release reaches the expression. | self._hosted.discard |
| 285 | self._transition(robot_id, RuntimeState.UNLOADED, note="") | Function or method call | Applies self._transition to robot_id, RuntimeState.UNLOADED. | Runs when RobotRuntimeManager.release reaches the expression. | self._transition |
| 286 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 287 | # ---- active robot ------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 288 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 289 | def active(self) -&gt; RobotDescriptor: | Function definition | Binds active with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | active |
| 290 | """The registry's active robot (the registry stays the single source).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 291 | return self._registry.active() | Return | Exits with self._registry.active(). | Control and any result return to the caller. | Caller |
| 292 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 293 | def select(self, robot_id: str) -&gt; RobotDescriptor: | Function definition | Binds select with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | select |
| 294 | """Change the active robot (Stage 10 switching policy). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 295 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 296 | 404 / 409 / 503 as before for unknown or unusable robots; the previous | Statement / continuation | Contributes 404 / 409 / 503 as before for unknown or unusable robots; the previous to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.select; effects depend on adjacent lines. | Enclosing construct |
| 297 | active robot stays on any error. While switching, every command is | Statement / continuation | Contributes active robot stays on any error. While switching, every command is to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.select; effects depend on adjacent lines. | Enclosing construct |
| 298 | refused (``command_block``). Nothing is sent to either robot and no | Statement / continuation | Contributes refused (``command_block``). Nothing is sent to either robot and no to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.select; effects depend on adjacent lines. | Enclosing construct |
| 299 | runtime is loaded, started or stopped. | Statement / continuation | Contributes runtime is loaded, started or stopped. to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.select; effects depend on adjacent lines. | Enclosing construct |
| 300 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.select; effects depend on adjacent lines. | Enclosing construct |
| 301 | adapter = self._adapter(robot_id) | Assignment / annotation | Updates adapter from self._adapter(robot_id). | Evaluated in RobotRuntimeManager.select; state changes may affect later calls. | adapter |
| 302 | descriptor = adapter.descriptor | Assignment / annotation | Updates descriptor from adapter.descriptor. | Evaluated in RobotRuntimeManager.select; state changes may affect later calls. | descriptor |
| 303 | problem = RobotScope.integration_problem(descriptor) | Assignment / annotation | Updates problem from RobotScope.integration_problem(descriptor). | Evaluated in RobotRuntimeManager.select; state changes may affect later calls. | problem |
| 304 | if problem is not None: | Conditional | Checks problem is not None. | Only the matching branch executes in RobotRuntimeManager.select. | Branch body |
| 305 | raise problem | Exception | Raises problem. | Unwinds until a compatible handler catches it. | Exception handlers |
| 306 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 307 | current = self._registry.active().id | Assignment / annotation | Updates current from self._registry.active().id. | Evaluated in RobotRuntimeManager.select; state changes may affect later calls. | current |
| 308 | if current == descriptor.id: | Conditional | Checks current == descriptor.id. | Only the matching branch executes in RobotRuntimeManager.select. | Branch body |
| 309 | return descriptor | Return | Exits with descriptor. | Control and any result return to the caller. | Caller |
| 310 | if self._switching is not None: | Conditional | Checks self._switching is not None. | Only the matching branch executes in RobotRuntimeManager.select. | Branch body |
| 311 | raise ApiProblem( | Exception | Raises ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, f'Another robot switch is in progress ({self._switching[0]} -&gt; {self._switching[1]})', robot_id=descri…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 312 | ErrorCode.RUNTIME_UNAVAILABLE, | Statement / continuation | Contributes ErrorCode.RUNTIME_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.select; effects depend on adjacent lines. | Enclosing construct |
| 313 | f"Another robot switch is in progress ({self._switching[0]} -&gt; {self._switching[1]})", | Statement / continuation | Contributes f"Another robot switch is in progress ({self._switching[0]} -&gt; {self._switching[1]})", to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.select; effects depend on adjacent lines. | Enclosing construct |
| 314 | robot_id=descriptor.id, | Statement / continuation | Contributes robot_id=descriptor.id, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.select; effects depend on adjacent lines. | Enclosing construct |
| 315 | details={"reason": "switching"}, | Statement / continuation | Contributes details={"reason": "switching"}, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.select; effects depend on adjacent lines. | Enclosing construct |
| 316 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 317 | self._switching = (current, descriptor.id) | Assignment / annotation | Updates self._switching from (current, descriptor.id). | Evaluated in RobotRuntimeManager.select; state changes may affect later calls. | self._switching |
| 318 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.select; effects depend on adjacent lines. | Enclosing construct |
| 319 | selected = self._registry.select(descriptor.id) | Assignment / annotation | Updates selected from self._registry.select(descriptor.id). | Evaluated in RobotRuntimeManager.select; state changes may affect later calls. | selected |
| 320 | except Exception as exc: | Statement / continuation | Contributes except Exception as exc: to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.select; effects depend on adjacent lines. | Enclosing construct |
| 321 | self._refuse(descriptor.id, f"selection failed: {exc}") | Function or method call | Applies self._refuse to descriptor.id, f'selection failed: {exc}'. | Runs when RobotRuntimeManager.select reaches the expression. | self._refuse |
| 322 | if isinstance(exc, ApiProblem): | Conditional | Checks isinstance(exc, ApiProblem). | Only the matching branch executes in RobotRuntimeManager.select. | Branch body |
| 323 | raise | Exception | Raises the current failure. | Unwinds until a compatible handler catches it. | Exception handlers |
| 324 | raise ApiProblem( | Exception | Raises ApiProblem(ErrorCode.ROBOT_UNAVAILABLE, f'Could not select {descriptor.name}: {exc}', robot_id=descriptor.id). | Unwinds until a compatible handler catches it. | Exception handlers |
| 325 | ErrorCode.ROBOT_UNAVAILABLE, f"Could not select {descriptor.name}: {exc}", robot_id=descriptor.id | Statement / continuation | Contributes ErrorCode.ROBOT_UNAVAILABLE, f"Could not select {descriptor.name}: {exc}", robot_id=descriptor.id to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.select; effects depend on adjacent lines. | Enclosing construct |
| 326 | ) from exc | Statement / continuation | Contributes ) from exc to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.select; effects depend on adjacent lines. | Enclosing construct |
| 327 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.select; effects depend on adjacent lines. | Enclosing construct |
| 328 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 329 | self._switching = None | Assignment / annotation | Updates self._switching from None. | Evaluated in RobotRuntimeManager.select; state changes may affect later calls. | self._switching |
| 330 | self._logs.add( | Function or method call | Applies self._logs.add to Severity.INFO, 'runtime', f'Active robot: {current} -&gt; {selected.id} (runtime owner: {self._owner or 'none'}; no runtime moved)'. | Runs when RobotRuntimeManager.select reaches the expression. | self._logs.add |
| 331 | Severity.INFO, "runtime", | Statement / continuation | Contributes Severity.INFO, "runtime", to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.select; effects depend on adjacent lines. | Enclosing construct |
| 332 | f"Active robot: {current} -&gt; {selected.id} (runtime owner: {self._owner or 'none'}; no runtime moved)", | Statement / continuation | Contributes f"Active robot: {current} -&gt; {selected.id} (runtime owner: {self._owner or 'none'}; no runtime moved)", to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.select; effects depend on adjacent lines. | Enclosing construct |
| 333 | # Global: the operator's selection, not an event of either robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 334 | category="runtime", code="active_robot_changed", details={"from": current, "to": selected.id}, | Statement / continuation | Contributes category="runtime", code="active_robot_changed", details={"from": current, "to": selected.id}, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.select; effects depend on adjacent lines. | Enclosing construct |
| 335 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 336 | return selected | Return | Exits with selected. | Control and any result return to the caller. | Caller |
| 337 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 338 | # ---- command isolation during transitions ----------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 339 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 340 | def _lifecycle_block( | Function definition | Binds _lifecycle_block with arguments self, robot_id: str, command: str, kind: CommandKind=CommandKind.MOVEMENT, evidence: Optional[RuntimeEvidence]=None . | Defines the callable during module or class initialization; body runs on invocation. | _lifecycle_block |
| 341 | self, robot_id: str, command: str, kind: CommandKind = CommandKind.MOVEMENT, evidence: Optional[RuntimeEvidence] = None | Statement / continuation | Contributes self, robot_id: str, command: str, kind: CommandKind = CommandKind.MOVEMENT, evidence: Optional[RuntimeEvidence] = None to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager._lifecycle_block; effects depend on adjacent lines. | Enclosing construct |
| 342 | ) -&gt; Optional[ApiProblem]: | Statement / continuation | Contributes ) -&gt; Optional[ApiProblem]: to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager._lifecycle_block; effects depend on adjacent lines. | Enclosing construct |
| 343 | """The command policy (``command_policy``) applied to this robot's own state.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 344 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 345 | switching = self._switching | Assignment / annotation | Updates switching from self._switching. | Evaluated in RobotRuntimeManager._lifecycle_block; state changes may affect later calls. | switching |
| 346 | state = self._records[robot_id].state | Assignment / annotation | Updates state from self._records[robot_id].state. | Evaluated in RobotRuntimeManager._lifecycle_block; state changes may affect later calls. | state |
| 347 | if kind != CommandKind.SOFTWARE and switching is None and state == RuntimeState.RUNNING: | Conditional | Checks kind != CommandKind.SOFTWARE and switching is None and (state == RuntimeState.RUNNING). | Only the matching branch executes in RobotRuntimeManager._lifecycle_block. | Branch body |
| 348 | evidence = evidence or self._adapter(robot_id).runtime_evidence() | Assignment / annotation | Updates evidence from evidence or self._adapter(robot_id).runtime_evidence(). | Evaluated in RobotRuntimeManager._lifecycle_block; state changes may affect later calls. | evidence |
| 349 | link = command_path_connection(evidence.hops, evidence.connection) | Assignment / annotation | Updates link from command_path_connection(evidence.hops, evidence.connection). | Evaluated in RobotRuntimeManager._lifecycle_block; state changes may affect later calls. | link |
| 350 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager._lifecycle_block; effects depend on adjacent lines. | Enclosing construct |
| 351 | link = ConnectionState.OFFLINE  # not consulted: switching, software, or no running runtime | Assignment / annotation | Updates link from ConnectionState.OFFLINE. | Evaluated in RobotRuntimeManager._lifecycle_block; state changes may affect later calls. | link |
| 352 | refusal = command_refusal(robot_id, command, kind, CommandConditions(state, link, switching)) | Assignment / annotation | Updates refusal from command_refusal(robot_id, command, kind, CommandConditions(state, link, switching)). | Evaluated in RobotRuntimeManager._lifecycle_block; state changes may affect later calls. | refusal |
| 353 | if refusal is None: | Conditional | Checks refusal is None. | Only the matching branch executes in RobotRuntimeManager._lifecycle_block. | Branch body |
| 354 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 355 | return ApiProblem( | Return | Exits with ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, refusal.message, robot_id=robot_id, details={'reason': refusal.reason.value, **refusal.details}). | Control and any result return to the caller. | Caller |
| 356 | ErrorCode.RUNTIME_UNAVAILABLE, | Statement / continuation | Contributes ErrorCode.RUNTIME_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager._lifecycle_block; effects depend on adjacent lines. | Enclosing construct |
| 357 | refusal.message, | Statement / continuation | Contributes refusal.message, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager._lifecycle_block; effects depend on adjacent lines. | Enclosing construct |
| 358 | robot_id=robot_id, | Statement / continuation | Contributes robot_id=robot_id, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager._lifecycle_block; effects depend on adjacent lines. | Enclosing construct |
| 359 | details={"reason": refusal.reason.value, **refusal.details}, | Statement / continuation | Contributes details={"reason": refusal.reason.value, **refusal.details}, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager._lifecycle_block; effects depend on adjacent lines. | Enclosing construct |
| 360 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 361 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 362 | def command_block(self, robot_id: str, command: str, kind: CommandKind = CommandKind.MOVEMENT) -&gt; Optional[ApiProblem]: | Function definition | Binds command_block with arguments self, robot_id: str, command: str, kind: CommandKind=CommandKind.MOVEMENT . | Defines the callable during module or class initialization; body runs on invocation. | command_block |
| 363 | """Why a command of ``kind`` for ``robot_id`` must be refused now (lifecycle), or None. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 364 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 365 | Called by the existing command guard after its target check; the | Statement / continuation | Contributes Called by the existing command guard after its target check; the to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.command_block; effects depend on adjacent lines. | Enclosing construct |
| 366 | manager implements no command and never retargets one. | Statement / continuation | Contributes manager implements no command and never retargets one. to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.command_block; effects depend on adjacent lines. | Enclosing construct |
| 367 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.command_block; effects depend on adjacent lines. | Enclosing construct |
| 368 | return self._lifecycle_block(robot_id, command, kind) | Return | Exits with self._lifecycle_block(robot_id, command, kind). | Control and any result return to the caller. | Caller |
| 369 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 370 | # ---- snapshots ------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 371 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 372 | def observe(self, robot_id: str) -&gt; tuple[RobotRuntimeSnapshot, RuntimeEvidence]: | Function definition | Binds observe with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | observe |
| 373 | """Runtime snapshot plus the adapter evidence it was built from. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 374 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 375 | Never loads, starts or connects anything (``"active"`` allowed). | Statement / continuation | Contributes Never loads, starts or connects anything (``"active"`` allowed). to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 376 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 377 | adapter = self._scope.resolve(robot_id, allow_active=True) | Assignment / annotation | Updates adapter from self._scope.resolve(robot_id, allow_active=True). | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | adapter |
| 378 | rid = adapter.robot_id | Assignment / annotation | Updates rid from adapter.robot_id. | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | rid |
| 379 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 380 | record = self._records[rid] | Assignment / annotation | Updates record from self._records[rid]. | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | record |
| 381 | owner = self._owner | Assignment / annotation | Updates owner from self._owner. | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | owner |
| 382 | co_hosted = rid in self._hosted | Assignment / annotation | Updates co_hosted from rid in self._hosted. | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | co_hosted |
| 383 | facts = adapter.runtime_status() | Assignment / annotation | Updates facts from adapter.runtime_status(). | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | facts |
| 384 | evidence = adapter.runtime_evidence() | Assignment / annotation | Updates evidence from adapter.runtime_evidence(). | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | evidence |
| 385 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 386 | state = record.state | Assignment / annotation | Updates state from record.state. | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | state |
| 387 | if state == RuntimeState.UNLOADED: | Conditional | Checks state == RuntimeState.UNLOADED. | Only the matching branch executes in RobotRuntimeManager.observe. | Branch body |
| 388 | if facts.loaded: | Conditional | Checks facts.loaded. | Only the matching branch executes in RobotRuntimeManager.observe. | Branch body |
| 389 | state = RuntimeState.LOADED  # built outside the manager (gated adapter call) | Assignment / annotation | Updates state from RuntimeState.LOADED. | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | state |
| 390 | elif facts.unavailable_reason: | Conditional | Checks facts.unavailable_reason. | Only the matching branch executes in RobotRuntimeManager.observe. | Branch body |
| 391 | state = RuntimeState.UNAVAILABLE | Assignment / annotation | Updates state from RuntimeState.UNAVAILABLE. | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | state |
| 392 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 393 | if state == RuntimeState.RUNNING: | Conditional | Checks state == RuntimeState.RUNNING. | Only the matching branch executes in RobotRuntimeManager.observe. | Branch body |
| 394 | connection, hops, telemetry = evidence.connection, evidence.hops, evidence.telemetry | Assignment / annotation | Updates (connection, hops, telemetry) from (evidence.connection, evidence.hops, evidence.telemetry). | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | (connection, hops, telemetry) |
| 395 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 396 | connection = { | Assignment / annotation | Updates connection from {RuntimeState.LOADING: ConnectionState.CONNECTING, RuntimeState.STARTING: ConnectionState.CONNECTING, RuntimeState.FAILED: ConnectionState.ERROR}.get(state, Co…. | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | connection |
| 397 | RuntimeState.LOADING: ConnectionState.CONNECTING, | Statement / continuation | Contributes RuntimeState.LOADING: ConnectionState.CONNECTING, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 398 | RuntimeState.STARTING: ConnectionState.CONNECTING, | Statement / continuation | Contributes RuntimeState.STARTING: ConnectionState.CONNECTING, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 399 | RuntimeState.FAILED: ConnectionState.ERROR, | Statement / continuation | Contributes RuntimeState.FAILED: ConnectionState.ERROR, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 400 | }.get(state, ConnectionState.OFFLINE) | Statement / continuation | Contributes }.get(state, ConnectionState.OFFLINE) to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 401 | hops = [ | Assignment / annotation | Updates hops from [h if h.state == connection else h.model_copy(update={'state': connection, 'detail': f'Runtime {state.value.lower()}'}) for h in evidence.hops]. | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | hops |
| 402 | h if h.state == connection else h.model_copy(update={"state": connection, "detail": f"Runtime {state.value.lower()}"}) | Function or method call | Applies h.model_copy to the configured arguments. | Runs when RobotRuntimeManager.observe reaches the expression. | h.model_copy |
| 403 | for h in evidence.hops | Statement / continuation | Contributes for h in evidence.hops to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 404 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 405 | telemetry = None | Assignment / annotation | Updates telemetry from None. | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | telemetry |
| 406 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 407 | selected = self._registry.active().id == rid | Assignment / annotation | Updates selected from self._registry.active().id == rid. | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | selected |
| 408 | permissions = [ | Assignment / annotation | Updates permissions from [self._permission(kind, self._command_problem(adapter, selected, evidence, kind)) for kind in CommandKind]. | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | permissions |
| 409 | self._permission(kind, self._command_problem(adapter, selected, evidence, kind)) for kind in CommandKind | Function or method call | Applies self._permission to kind, self._command_problem(adapter, selected, evidence, kind). | Runs when RobotRuntimeManager.observe reaches the expression. | self._permission |
| 410 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 411 | block = self._command_problem(adapter, selected, evidence, CommandKind.MOVEMENT) | Assignment / annotation | Updates block from self._command_problem(adapter, selected, evidence, CommandKind.MOVEMENT). | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | block |
| 412 | if state == RuntimeState.RUNNING: | Conditional | Checks state == RuntimeState.RUNNING. | Only the matching branch executes in RobotRuntimeManager.observe. | Branch body |
| 413 | detail = evidence.detail | Assignment / annotation | Updates detail from evidence.detail. | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | detail |
| 414 | elif state == RuntimeState.UNAVAILABLE: | Conditional | Checks state == RuntimeState.UNAVAILABLE. | Only the matching branch executes in RobotRuntimeManager.observe. | Branch body |
| 415 | detail = facts.unavailable_reason or record.error or "Runtime unavailable" | Assignment / annotation | Updates detail from facts.unavailable_reason or record.error or 'Runtime unavailable'. | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | detail |
| 416 | elif owner is not None and owner != rid and not facts.loaded: | Conditional | Checks owner is not None and owner != rid and (not facts.loaded). | Only the matching branch executes in RobotRuntimeManager.observe. | Branch body |
| 417 | detail = f"Metadata only: this backend process owns the {owner} runtime (one robot runtime per process)" | Assignment / annotation | Updates detail from f'Metadata only: this backend process owns the {owner} runtime (one robot runtime per process)'. | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | detail |
| 418 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 419 | detail = facts.detail | Assignment / annotation | Updates detail from facts.detail. | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | detail |
| 420 | if record.note: | Conditional | Checks record.note. | Only the matching branch executes in RobotRuntimeManager.observe. | Branch body |
| 421 | detail = f"{detail}. {record.note}" | Assignment / annotation | Updates detail from f'{detail}. {record.note}'. | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | detail |
| 422 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 423 | snapshot = RobotRuntimeSnapshot( | Assignment / annotation | Updates snapshot from RobotRuntimeSnapshot(robot_id=rid, server_time=time.time() * 1000.0, selected=selected, runtime_owner=owner == rid or co_hosted, adapter_attached=facts.attache…. | Evaluated in RobotRuntimeManager.observe; state changes may affect later calls. | snapshot |
| 424 | robot_id=rid, | Statement / continuation | Contributes robot_id=rid, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 425 | server_time=time.time() * 1000.0, | Function or method call | Applies time.time to the configured arguments. | Runs when RobotRuntimeManager.observe reaches the expression. | time.time |
| 426 | selected=selected, | Statement / continuation | Contributes selected=selected, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 427 | runtime_owner=owner == rid or co_hosted, | Statement / continuation | Contributes runtime_owner=owner == rid or co_hosted, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 428 | adapter_attached=facts.attached, | Statement / continuation | Contributes adapter_attached=facts.attached, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 429 | runtime_state=state, | Statement / continuation | Contributes runtime_state=state, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 430 | runtime_loaded=facts.loaded, | Statement / continuation | Contributes runtime_loaded=facts.loaded, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 431 | transport_initialized=evidence.transport_initialized, | Statement / continuation | Contributes transport_initialized=evidence.transport_initialized, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 432 | state_reception_started=evidence.state_reception_started, | Statement / continuation | Contributes state_reception_started=evidence.state_reception_started, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 433 | connection_state=connection, | Statement / continuation | Contributes connection_state=connection, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 434 | hops=hops, | Statement / continuation | Contributes hops=hops, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 435 | telemetry=telemetry, | Statement / continuation | Contributes telemetry=telemetry, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 436 | commands_enabled=block is None, | Statement / continuation | Contributes commands_enabled=block is None, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 437 | command_block_code=block.code if block else None, | Statement / continuation | Contributes command_block_code=block.code if block else None, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 438 | command_block_reason=block.message if block else None, | Statement / continuation | Contributes command_block_reason=block.message if block else None, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 439 | command_permissions=permissions, | Statement / continuation | Contributes command_permissions=permissions, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 440 | physical_commands_enabled=facts.physical_commands_enabled, | Statement / continuation | Contributes physical_commands_enabled=facts.physical_commands_enabled, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 441 | data_source=adapter.data_source, | Statement / continuation | Contributes data_source=adapter.data_source, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 442 | execution_mode=adapter.execution_mode, | Statement / continuation | Contributes execution_mode=adapter.execution_mode, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 443 | releasable=facts.releasable, | Statement / continuation | Contributes releasable=facts.releasable, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 444 | release_detail=facts.release_detail, | Statement / continuation | Contributes release_detail=facts.release_detail, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 445 | detail=detail, | Statement / continuation | Contributes detail=detail, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 446 | last_transition=record.last_transition, | Statement / continuation | Contributes last_transition=record.last_transition, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 447 | error=record.error, | Statement / continuation | Contributes error=record.error, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager.observe; effects depend on adjacent lines. | Enclosing construct |
| 448 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 449 | return snapshot, evidence | Return | Exits with (snapshot, evidence). | Control and any result return to the caller. | Caller |
| 450 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 451 | def snapshot(self, robot_id: str) -&gt; RobotRuntimeSnapshot: | Function definition | Binds snapshot with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | snapshot |
| 452 | return self.observe(robot_id)[0] | Return | Exits with self.observe(robot_id)[0]. | Control and any result return to the caller. | Caller |
| 453 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 454 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager; effects depend on adjacent lines. | Enclosing construct |
| 455 | def _permission(kind: CommandKind, problem: Optional[ApiProblem]) -&gt; CommandPermission: | Function definition | Binds _permission with arguments kind: CommandKind, problem: Optional[ApiProblem] . | Defines the callable during module or class initialization; body runs on invocation. | _permission |
| 456 | if problem is None: | Conditional | Checks problem is None. | Only the matching branch executes in RobotRuntimeManager._permission. | Branch body |
| 457 | return CommandPermission(kind=kind.value, allowed=True) | Return | Exits with CommandPermission(kind=kind.value, allowed=True). | Control and any result return to the caller. | Caller |
| 458 | reason = (problem.details or {}).get("reason") | Assignment / annotation | Updates reason from (problem.details or {}).get('reason'). | Evaluated in RobotRuntimeManager._permission; state changes may affect later calls. | reason |
| 459 | if reason is None: | Conditional | Checks reason is None. | Only the matching branch executes in RobotRuntimeManager._permission. | Branch body |
| 460 | reason = { | Assignment / annotation | Updates reason from {ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH: CommandReason.COMMANDS_DISABLED.value, ErrorCode.CAPABILITY_UNAVAILABLE: CommandReason.CAPABILITY_UNAVAILABLE.value, …. | Evaluated in RobotRuntimeManager._permission; state changes may affect later calls. | reason |
| 461 | ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH: CommandReason.COMMANDS_DISABLED.value, | Statement / continuation | Contributes ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH: CommandReason.COMMANDS_DISABLED.value, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager._permission; effects depend on adjacent lines. | Enclosing construct |
| 462 | ErrorCode.CAPABILITY_UNAVAILABLE: CommandReason.CAPABILITY_UNAVAILABLE.value, | Statement / continuation | Contributes ErrorCode.CAPABILITY_UNAVAILABLE: CommandReason.CAPABILITY_UNAVAILABLE.value, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager._permission; effects depend on adjacent lines. | Enclosing construct |
| 463 | ErrorCode.CAPABILITY_UNSUPPORTED: CommandReason.CAPABILITY_UNAVAILABLE.value, | Statement / continuation | Contributes ErrorCode.CAPABILITY_UNSUPPORTED: CommandReason.CAPABILITY_UNAVAILABLE.value, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager._permission; effects depend on adjacent lines. | Enclosing construct |
| 464 | }.get(problem.code, CommandReason.COMMANDS_DISABLED.value) | Statement / continuation | Contributes }.get(problem.code, CommandReason.COMMANDS_DISABLED.value) to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager._permission; effects depend on adjacent lines. | Enclosing construct |
| 465 | return CommandPermission(kind=kind.value, allowed=False, code=problem.code, reason=reason, message=problem.message) | Return | Exits with CommandPermission(kind=kind.value, allowed=False, code=problem.code, reason=reason, message=problem.message). | Control and any result return to the caller. | Caller |
| 466 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 467 | def _command_problem( | Function definition | Binds _command_problem with arguments self, adapter: RobotAdapter, selected: bool, evidence: RuntimeEvidence, kind: CommandKind=CommandKind.MOVEMENT . | Defines the callable during module or class initialization; body runs on invocation. | _command_problem |
| 468 | self, adapter: RobotAdapter, selected: bool, evidence: RuntimeEvidence, kind: CommandKind = CommandKind.MOVEMENT | Statement / continuation | Contributes self, adapter: RobotAdapter, selected: bool, evidence: RuntimeEvidence, kind: CommandKind = CommandKind.MOVEMENT to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager._command_problem; effects depend on adjacent lines. | Enclosing construct |
| 469 | ) -&gt; Optional[ApiProblem]: | Statement / continuation | Contributes ) -&gt; Optional[ApiProblem]: to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager._command_problem; effects depend on adjacent lines. | Enclosing construct |
| 470 | """Why a command of ``kind`` for this robot would be refused now, or None.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 471 | problem = RobotScope.integration_problem(adapter.descriptor) | Assignment / annotation | Updates problem from RobotScope.integration_problem(adapter.descriptor). | Evaluated in RobotRuntimeManager._command_problem; state changes may affect later calls. | problem |
| 472 | if problem is not None: | Conditional | Checks problem is not None. | Only the matching branch executes in RobotRuntimeManager._command_problem. | Branch body |
| 473 | return problem | Return | Exits with problem. | Control and any result return to the caller. | Caller |
| 474 | commands = [adapter.availability(key) for key in PATH_KEYS if key != "telemetry"] | Assignment / annotation | Updates commands from [adapter.availability(key) for key in PATH_KEYS if key != 'telemetry']. | Evaluated in RobotRuntimeManager._command_problem; state changes may affect later calls. | commands |
| 475 | if not any(p.available for p in commands): | Conditional | Checks not any((p.available for p in commands)). | Only the matching branch executes in RobotRuntimeManager._command_problem. | Branch body |
| 476 | first = commands[0] | Assignment / annotation | Updates first from commands[0]. | Evaluated in RobotRuntimeManager._command_problem; state changes may affect later calls. | first |
| 477 | return ApiProblem(first.error_code or ErrorCode.CAPABILITY_UNAVAILABLE, first.detail, robot_id=adapter.robot_id) | Return | Exits with ApiProblem(first.error_code or ErrorCode.CAPABILITY_UNAVAILABLE, first.detail, robot_id=adapter.robot_id). | Control and any result return to the caller. | Caller |
| 478 | if not selected: | Conditional | Checks not selected. | Only the matching branch executes in RobotRuntimeManager._command_problem. | Branch body |
| 479 | return ApiProblem( | Return | Exits with ApiProblem(ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH, f'{adapter.descriptor.name} is not the active robot; its commands are refused', robot_id=ada…. | Control and any result return to the caller. | Caller |
| 480 | ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH, | Statement / continuation | Contributes ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager._command_problem; effects depend on adjacent lines. | Enclosing construct |
| 481 | f"{adapter.descriptor.name} is not the active robot; its commands are refused", | Statement / continuation | Contributes f"{adapter.descriptor.name} is not the active robot; its commands are refused", to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager._command_problem; effects depend on adjacent lines. | Enclosing construct |
| 482 | robot_id=adapter.robot_id, | Statement / continuation | Contributes robot_id=adapter.robot_id, to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeManager._command_problem; effects depend on adjacent lines. | Enclosing construct |
| 483 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 484 | return self._lifecycle_block(adapter.robot_id, f"{kind.value} command", kind, evidence) | Return | Exits with self._lifecycle_block(adapter.robot_id, f'{kind.value} command', kind, evidence). | Control and any result return to the caller. | Caller |

<a id="f-d24116d4f0fe2a"></a>

#### 10.362 Booster_T2/dashboard/backend/app/services/safety_service.py

- Package and format — · python · dashboard Python service. 224 lines.
- Role Robot-neutral safety status (Stage 24): ``GET /api/robots/{robot_id}/safety``..
- Entry Python import / console entry point if registered.
- References [Booster_T2/assets/booster_assets/src/booster_assets/motions.py](part_035.md#f-d4ef62dd9e85c9), [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/motions.py](part_036.md#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/models/runtime.py](part_037.md#f-4448b6ac67adf6), [Booster_T2/dashboard/backend/app/models/safety.py](part_037.md#f-916c41d8ee1cb6), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/safety.py](part_039.md#f-37663c227f217d), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](part_040.md#f-283b9e3d572616), [Booster_T2/dashboard/backend/app/robots/unitree_r1/safety.py](part_040.md#f-1894eefb235391), [Booster_T2/dashboard/backend/app/services/health_service.py](part_041.md#f-9069ac61d04c86), [Booster_T2/dashboard/backend/app/services/physical_policy.py](part_042.md#f-a83ed31c73b38e), [Booster_T2/dashboard/backend/app/services/robot_scope.py](part_042.md#f-d3f2db56d45a43), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](#f-4e82d6f0912cdd).
- Referenced by [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/tests/test_safety.py](part_048.md#f-974134d5c580eb).
- Definitions _permission L75, _prerequisite L86, SafetyService L99, __init__ L100, snapshot L108.

**Original source with line numbers**

```python
    1  """Robot-neutral safety status (Stage 24): ``GET /api/robots/{robot_id}/safety``.
    2  
    3  Presents, side by side and never merged, what already exists:
    4  
    5      command permissions   Stage 21 command policy (RobotRuntimeManager.snapshot)       POLICY
    6      STOP semantics        Stage 21 (teleop STOP; not an emergency stop)               POLICY
    7      connection            runtime lifecycle, connection, telemetry freshness           RUNTIME
    8      physical execution    Stage 22 PhysicalExecutionService.evaluate                    POLICY / RUNTIME
    9      hardware acceptance   Stage 22 PRODUCTION_ACCEPTANCE (code only)                    POLICY
   10      robot prerequisites   the robot's physical facts (e.g. Unitree enabled / armed)     POLICY / RUNTIME / unknown
   11      robot-reported        RobotAdapter.safety_facts()                                    ROBOT / unknown
   12      hazardous actions     the robot's motion catalog (Stage 19 protection)               POLICY
   13      issues                Stage 11 robot health issues                                   RUNTIME / ROBOT
   14  
   15  Read-only: it changes no policy, sends nothing and never creates, connects or
   16  starts a robot runtime. It is not a safety authority.
   17  """
   18  
   19  from __future__ import annotations
   20  
   21  import time
   22  from app.models.motions import PhysicalPrerequisite
   23  from app.models.runtime import CommandPermission, ConnectionState, RuntimeState
   24  from app.models.safety import (
   25      FactSource,
   26      FactStatus,
   27      HazardousAction,
   28      SafetyFact,
   29      SafetyIssue,
   30      SafetySnapshot,
   31      SafetySummary,
   32      unknown_fact as unknown,
   33  )
   34  from app.models.status import Severity
   35  from app.services.health_service import HealthService
   36  from app.services.physical_policy import PREREQUISITE_NAMES, PhysicalExecutionService, PhysicalFacts
   37  from app.services.robot_scope import RobotScope
   38  from app.services.runtime_manager import RobotRuntimeManager
   39  
   40  STATEMENT = (
   41      "Observation only: the dashboard presents its own policies and what the backend and the robot report. "
   42      "It is not a safety system and is not the robot's safety authority."
   43  )
   44  
   45  STOP_DETAIL = (
   46      "Teleop STOP asks the robot's teleop path to stop teleop motion. Accepted in every link state while the "
   47      "runtime runs, refused while switching or without a running runtime (Stage 21). It is not an emergency "
   48      "stop: the robot's own safety systems remain the authority."
   49  )
   50  
   51  ACCEPTANCE_DETAIL = (
   52      "Set only in code by a hardware-acceptance stage on the real robot (Stage 22); "
   53      "not changeable from the dashboard, the API or the environment"
   54  )
   55  
   56  _KIND_LABELS = {
   57      "movement": "Movement commands (teleop motion, physical motions)",
   58      "stop": "Teleop STOP",
   59      "software": "Software-only requests (dry run, simulation)",
   60  }
   61  
   62  # Prerequisites decided by dashboard policy or configuration rather than observed.
   63  _POLICY_PREREQUISITES = {"policy_enabled", "hardware_accepted", "commands_enabled", "port_physical_gate"}
   64  
   65  _CONNECTION_STATUS = {
   66      ConnectionState.CONNECTED: FactStatus.OK,
   67      ConnectionState.ERROR: FactStatus.FAULT,
   68      ConnectionState.DEGRADED: FactStatus.WARNING,
   69      ConnectionState.STALE: FactStatus.WARNING,
   70      ConnectionState.CONNECTING: FactStatus.WARNING,
   71      ConnectionState.RECONNECTING: FactStatus.WARNING,
   72  }
   73  
   74  
   75  def _permission(p: CommandPermission) -> SafetyFact:
   76      return SafetyFact(
   77          key=f"command_{p.kind}",
   78          label=_KIND_LABELS.get(p.kind, p.kind),
   79          source=FactSource.POLICY,
   80          status=FactStatus.ALLOWED if p.allowed else FactStatus.DENIED,
   81          value="allowed" if p.allowed else (p.reason or "denied"),
   82          detail=p.message or "Permitted by the Stage 21 command policy",
   83      )
   84  
   85  
   86  def _prerequisite(p: PhysicalPrerequisite) -> SafetyFact:
   87      if p.ok is None:
   88          return unknown(p.key, p.name, p.detail or "Not known in this backend")
   89      return SafetyFact(
   90          key=p.key,
   91          label=p.name,
   92          source=FactSource.POLICY if p.key in _POLICY_PREREQUISITES else FactSource.RUNTIME,
   93          status=FactStatus.MET if p.ok else FactStatus.NOT_MET,
   94          value="yes" if p.ok else "no",
   95          detail=p.detail,
   96      )
   97  
   98  
   99  class SafetyService:
  100      def __init__(
  101          self, scope: RobotScope, runtime: RobotRuntimeManager, health: HealthService, physical: PhysicalExecutionService
  102      ) -> None:
  103          self._scope = scope
  104          self._runtime = runtime
  105          self._health = health
  106          self._physical = physical
  107  
  108      def snapshot(self, robot_id: str) -> SafetySnapshot:
  109          adapter = self._scope.resolve(robot_id, allow_active=True)
  110          rid = adapter.robot_id
  111          runtime = self._runtime.snapshot(rid)
  112          health = self._health.robot(rid)
  113          path = adapter.paths.motions if adapter.availability("motions").available else None
  114          no_path = f"No motions path for {adapter.descriptor.name} in this backend"
  115          facts = path.physical_facts() if path is not None else PhysicalFacts(False, False, no_path)
  116          physical = self._physical.evaluate(rid, facts)
  117  
  118          permissions = [_permission(p) for p in runtime.command_permissions]
  119          allowed = {p.kind: p.allowed for p in runtime.command_permissions}
  120          stop = SafetyFact(
  121              key="stop_semantics", label="STOP semantics", source=FactSource.POLICY, status=FactStatus.INFO,
  122              value="teleop stop", detail=STOP_DETAIL,
  123          )
  124  
  125          running = runtime.runtime_state == RuntimeState.RUNNING
  126          connection_status = _CONNECTION_STATUS.get(runtime.connection_state)
  127          if connection_status is None:  # OFFLINE: expected without a runtime here, a warning when one runs
  128              connection_status = FactStatus.WARNING if running else FactStatus.INFO
  129          telemetry = runtime.telemetry
  130          if telemetry is None or not telemetry.received:
  131              telemetry_fact = unknown(
  132                  "telemetry", "Telemetry freshness",
  133                  "No telemetry source in this backend" if telemetry is None else "Nothing received yet",
  134              )
  135          else:
  136              telemetry_fact = SafetyFact(
  137                  key="telemetry", label="Telemetry freshness", source=FactSource.RUNTIME,
  138                  status=FactStatus.WARNING if telemetry.stale else FactStatus.OK,
  139                  value="STALE" if telemetry.stale else "FRESH",
  140                  detail=f"{telemetry.age_ms} ms old (stale after {telemetry.stale_after_ms} ms)", freshness=telemetry,
  141              )
  142          connection = [
  143              SafetyFact(
  144                  key="runtime_state", label="Runtime", source=FactSource.RUNTIME,
  145                  status=FactStatus.OK if running else FactStatus.FAULT if runtime.runtime_state == RuntimeState.FAILED else FactStatus.INFO,
  146                  value=runtime.runtime_state.value, detail=runtime.detail,
  147              ),
  148              SafetyFact(
  149                  key="connection", label="Connection", source=FactSource.RUNTIME, status=connection_status,
  150                  value=runtime.connection_state.value,
  151                  detail="; ".join(f"{h.label}: {h.state.value}" for h in runtime.hops) or runtime.detail,
  152              ),
  153              telemetry_fact,
  154          ]
  155  
  156          physical_fact = SafetyFact(
  157              key="physical_execution", label="Physical execution", source=FactSource.POLICY,
  158              status=FactStatus.ALLOWED if physical.physical_execution_allowed else FactStatus.DENIED,
  159              value="allowed" if physical.physical_execution_allowed else "denied", detail=physical.detail,
  160          )
  161          common = [p for p in physical.prerequisites if p.key in PREREQUISITE_NAMES and p.key != "hardware_accepted"]
  162          specific = [p for p in physical.prerequisites if p.key not in PREREQUISITE_NAMES]
  163          acceptance = SafetyFact(
  164              key="hardware_acceptance", label="Hardware acceptance", source=FactSource.POLICY,
  165              status=FactStatus.MET if physical.hardware_acceptance == "ACCEPTED" else FactStatus.NOT_MET,
  166              value=physical.hardware_acceptance, detail=ACCEPTANCE_DETAIL,
  167          )
  168  
  169          hazardous: list[HazardousAction] = []
  170          hazard_detail = no_path
  171          if path is not None:
  172              hazard_detail = "From the robot's motion catalog (Stage 19 classification); protected actions are dry run only"
  173              hazardous = [
  174                  HazardousAction(
  175                      action_id=a.id, label=a.label, hazard=a.hazard, protected=a.protected,
  176                      modes=[m.value for m in a.modes], detail=a.mode_detail or "",
  177                  )
  178                  for a in path.catalog().actions
  179                  if a.protected or a.hazard
  180              ]
  181  
  182          issues = [
  183              SafetyIssue(
  184                  severity=i.severity, code=i.code, message=i.message, subsystem=i.subsystem,
  185                  source=FactSource.ROBOT if i.subsystem == "robot" else FactSource.RUNTIME,
  186              )
  187              for i in health.issues
  188          ]
  189          snapshot = SafetySnapshot(
  190              robot_id=rid,
  191              server_time=time.time() * 1000.0,
  192              name=adapter.descriptor.name,
  193              summary=SafetySummary(
  194                  movement_commands=FactStatus.ALLOWED if allowed.get("movement") else FactStatus.DENIED,
  195                  stop_command=FactStatus.ALLOWED if allowed.get("stop") else FactStatus.DENIED,
  196                  physical_execution=physical_fact.status,
  197                  hardware_acceptance=physical.hardware_acceptance,
  198                  unknown_facts=0,
  199                  warnings=0,
  200                  faults=0,
  201                  statement=STATEMENT,
  202              ),
  203              command_permissions=permissions,
  204              stop=stop,
  205              connection=connection,
  206              physical_execution=physical_fact,
  207              physical_prerequisites=[_prerequisite(p) for p in common],
  208              hardware_acceptance=acceptance,
  209              robot_prerequisites=[_prerequisite(p) for p in specific],
  210              robot_reported=adapter.safety_facts(),
  211              hazardous_actions=hazardous,
  212              hazardous_actions_detail=hazard_detail,
  213              issues=issues,
  214          )
  215          all_facts = snapshot.facts()
  216          snapshot.summary.unknown_facts = sum(f.status == FactStatus.UNKNOWN for f in all_facts)
  217          snapshot.summary.warnings = sum(f.status == FactStatus.WARNING for f in all_facts) + sum(
  218              i.severity == Severity.WARN for i in issues
  219          )
  220          snapshot.summary.faults = sum(f.status == FactStatus.FAULT for f in all_facts) + sum(
  221              i.severity in (Severity.ERROR, Severity.CRITICAL) for i in issues
  222          )
  223          return snapshot
  224  
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot-neutral safety status (Stage 24): ``GET /api/robots/{robot_id}/safety``. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Presents, side by side and never merged, what already exists: | Statement / continuation | Contributes Presents, side by side and never merged, what already exists: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | command permissions   Stage 21 command policy (RobotRuntimeManager.snapshot)       POLICY | Statement / continuation | Contributes command permissions Stage 21 command policy (RobotRuntimeManager.snapshot) POLICY to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | STOP semantics        Stage 21 (teleop STOP; not an emergency stop)               POLICY | Statement / continuation | Contributes STOP semantics Stage 21 (teleop STOP; not an emergency stop) POLICY to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | connection            runtime lifecycle, connection, telemetry freshness           RUNTIME | Statement / continuation | Contributes connection runtime lifecycle, connection, telemetry freshness RUNTIME to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | physical execution    Stage 22 PhysicalExecutionService.evaluate                    POLICY / RUNTIME | Statement / continuation | Contributes physical execution Stage 22 PhysicalExecutionService.evaluate POLICY / RUNTIME to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | hardware acceptance   Stage 22 PRODUCTION_ACCEPTANCE (code only)                    POLICY | Statement / continuation | Contributes hardware acceptance Stage 22 PRODUCTION_ACCEPTANCE (code only) POLICY to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | robot prerequisites   the robot's physical facts (e.g. Unitree enabled / armed)     POLICY / RUNTIME / unknown | Statement / continuation | Contributes robot prerequisites the robot's physical facts (e.g. Unitree enabled / armed) POLICY / RUNTIME / unknown to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | robot-reported        RobotAdapter.safety_facts()                                    ROBOT / unknown | Statement / continuation | Contributes robot-reported RobotAdapter.safety_facts() ROBOT / unknown to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | hazardous actions     the robot's motion catalog (Stage 19 protection)               POLICY | Statement / continuation | Contributes hazardous actions the robot's motion catalog (Stage 19 protection) POLICY to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | issues                Stage 11 robot health issues                                   RUNTIME / ROBOT | Statement / continuation | Contributes issues Stage 11 robot health issues RUNTIME / ROBOT to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | Read-only: it changes no policy, sends nothing and never creates, connects or | Statement / continuation | Contributes Read-only: it changes no policy, sends nothing and never creates, connects or to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | starts a robot runtime. It is not a safety authority. | Statement / continuation | Contributes starts a robot runtime. It is not a safety authority. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.models.motions import PhysicalPrerequisite | Python import | from app.models.motions import PhysicalPrerequisite | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from app.models.runtime import CommandPermission, ConnectionState, RuntimeState | Python import | from app.models.runtime import CommandPermission, ConnectionState, RuntimeState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from app.models.safety import ( | Python import | from app.models.safety import FactSource, FactStatus, HazardousAction, SafetyFact, SafetyIssue, SafetySnapshot, SafetySummary, unknown_fact as unknown | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | FactSource, | Statement / continuation | Contributes FactSource, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | FactStatus, | Statement / continuation | Contributes FactStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | HazardousAction, | Statement / continuation | Contributes HazardousAction, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | SafetyFact, | Statement / continuation | Contributes SafetyFact, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | SafetyIssue, | Statement / continuation | Contributes SafetyIssue, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | SafetySnapshot, | Statement / continuation | Contributes SafetySnapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | SafetySummary, | Statement / continuation | Contributes SafetySummary, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | unknown_fact as unknown, | Statement / continuation | Contributes unknown_fact as unknown, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | from app.models.status import Severity | Python import | from app.models.status import Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 | from app.services.health_service import HealthService | Python import | from app.services.health_service import HealthService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 36 | from app.services.physical_policy import PREREQUISITE_NAMES, PhysicalExecutionService, PhysicalFacts | Python import | from app.services.physical_policy import PREREQUISITE_NAMES, PhysicalExecutionService, PhysicalFacts | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 37 | from app.services.robot_scope import RobotScope | Python import | from app.services.robot_scope import RobotScope | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 38 | from app.services.runtime_manager import RobotRuntimeManager | Python import | from app.services.runtime_manager import RobotRuntimeManager | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | STATEMENT = ( | Assignment / annotation | Updates STATEMENT from "Observation only: the dashboard presents its own policies and what the backend and the robot report. It is not a safety system and is not the robot's safety a…. | Evaluated in module / file scope; state changes may affect later calls. | STATEMENT |
| 41 | "Observation only: the dashboard presents its own policies and what the backend and the robot report. " | Statement / continuation | Contributes "Observation only: the dashboard presents its own policies and what the backend and the robot report. " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | "It is not a safety system and is not the robot's safety authority." | Statement / continuation | Contributes "It is not a safety system and is not the robot's safety authority." to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | STOP_DETAIL = ( | Assignment / annotation | Updates STOP_DETAIL from "Teleop STOP asks the robot's teleop path to stop teleop motion. Accepted in every link state while the runtime runs, refused while switching or without a runn…. | Evaluated in module / file scope; state changes may affect later calls. | STOP_DETAIL |
| 46 | "Teleop STOP asks the robot's teleop path to stop teleop motion. Accepted in every link state while the " | Statement / continuation | Contributes "Teleop STOP asks the robot's teleop path to stop teleop motion. Accepted in every link state while the " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | "runtime runs, refused while switching or without a running runtime (Stage 21). It is not an emergency " | Statement / continuation | Contributes "runtime runs, refused while switching or without a running runtime (Stage 21). It is not an emergency " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | "stop: the robot's own safety systems remain the authority." | Statement / continuation | Contributes "stop: the robot's own safety systems remain the authority." to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | ACCEPTANCE_DETAIL = ( | Assignment / annotation | Updates ACCEPTANCE_DETAIL from 'Set only in code by a hardware-acceptance stage on the real robot (Stage 22); not changeable from the dashboard, the API or the environment'. | Evaluated in module / file scope; state changes may affect later calls. | ACCEPTANCE_DETAIL |
| 52 | "Set only in code by a hardware-acceptance stage on the real robot (Stage 22); " | Statement / continuation | Contributes "Set only in code by a hardware-acceptance stage on the real robot (Stage 22); " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | "not changeable from the dashboard, the API or the environment" | Statement / continuation | Contributes "not changeable from the dashboard, the API or the environment" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | _KIND_LABELS = { | Assignment / annotation | Updates _KIND_LABELS from {'movement': 'Movement commands (teleop motion, physical motions)', 'stop': 'Teleop STOP', 'software': 'Software-only requests (dry run, simulation)'}. | Evaluated in module / file scope; state changes may affect later calls. | _KIND_LABELS |
| 57 | "movement": "Movement commands (teleop motion, physical motions)", | Statement / continuation | Contributes "movement": "Movement commands (teleop motion, physical motions)", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | "stop": "Teleop STOP", | Statement / continuation | Contributes "stop": "Teleop STOP", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | "software": "Software-only requests (dry run, simulation)", | Statement / continuation | Contributes "software": "Software-only requests (dry run, simulation)", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | # Prerequisites decided by dashboard policy or configuration rather than observed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | _POLICY_PREREQUISITES = {"policy_enabled", "hardware_accepted", "commands_enabled", "port_physical_gate"} | Assignment / annotation | Updates _POLICY_PREREQUISITES from {'policy_enabled', 'hardware_accepted', 'commands_enabled', 'port_physical_gate'}. | Evaluated in module / file scope; state changes may affect later calls. | _POLICY_PREREQUISITES |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | _CONNECTION_STATUS = { | Assignment / annotation | Updates _CONNECTION_STATUS from {ConnectionState.CONNECTED: FactStatus.OK, ConnectionState.ERROR: FactStatus.FAULT, ConnectionState.DEGRADED: FactStatus.WARNING, ConnectionState.STALE: FactSt…. | Evaluated in module / file scope; state changes may affect later calls. | _CONNECTION_STATUS |
| 66 | ConnectionState.CONNECTED: FactStatus.OK, | Statement / continuation | Contributes ConnectionState.CONNECTED: FactStatus.OK, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | ConnectionState.ERROR: FactStatus.FAULT, | Statement / continuation | Contributes ConnectionState.ERROR: FactStatus.FAULT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | ConnectionState.DEGRADED: FactStatus.WARNING, | Statement / continuation | Contributes ConnectionState.DEGRADED: FactStatus.WARNING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | ConnectionState.STALE: FactStatus.WARNING, | Statement / continuation | Contributes ConnectionState.STALE: FactStatus.WARNING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | ConnectionState.CONNECTING: FactStatus.WARNING, | Statement / continuation | Contributes ConnectionState.CONNECTING: FactStatus.WARNING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | ConnectionState.RECONNECTING: FactStatus.WARNING, | Statement / continuation | Contributes ConnectionState.RECONNECTING: FactStatus.WARNING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | def _permission(p: CommandPermission) -&gt; SafetyFact: | Function definition | Binds _permission with arguments p: CommandPermission . | Defines the callable during module or class initialization; body runs on invocation. | _permission |
| 76 | return SafetyFact( | Return | Exits with SafetyFact(key=f'command_{p.kind}', label=_KIND_LABELS.get(p.kind, p.kind), source=FactSource.POLICY, status=FactStatus.ALLOWED if p.allowed els…. | Control and any result return to the caller. | Caller |
| 77 | key=f"command_{p.kind}", | Statement / continuation | Contributes key=f"command_{p.kind}", to the surrounding expression, declaration or configuration. | Interpreted in _permission; effects depend on adjacent lines. | Enclosing construct |
| 78 | label=_KIND_LABELS.get(p.kind, p.kind), | Function or method call | Applies _KIND_LABELS.get to p.kind, p.kind. | Runs when _permission reaches the expression. | _KIND_LABELS.get |
| 79 | source=FactSource.POLICY, | Statement / continuation | Contributes source=FactSource.POLICY, to the surrounding expression, declaration or configuration. | Interpreted in _permission; effects depend on adjacent lines. | Enclosing construct |
| 80 | status=FactStatus.ALLOWED if p.allowed else FactStatus.DENIED, | Statement / continuation | Contributes status=FactStatus.ALLOWED if p.allowed else FactStatus.DENIED, to the surrounding expression, declaration or configuration. | Interpreted in _permission; effects depend on adjacent lines. | Enclosing construct |
| 81 | value="allowed" if p.allowed else (p.reason or "denied"), | Statement / continuation | Contributes value="allowed" if p.allowed else (p.reason or "denied"), to the surrounding expression, declaration or configuration. | Interpreted in _permission; effects depend on adjacent lines. | Enclosing construct |
| 82 | detail=p.message or "Permitted by the Stage 21 command policy", | Statement / continuation | Contributes detail=p.message or "Permitted by the Stage 21 command policy", to the surrounding expression, declaration or configuration. | Interpreted in _permission; effects depend on adjacent lines. | Enclosing construct |
| 83 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | def _prerequisite(p: PhysicalPrerequisite) -&gt; SafetyFact: | Function definition | Binds _prerequisite with arguments p: PhysicalPrerequisite . | Defines the callable during module or class initialization; body runs on invocation. | _prerequisite |
| 87 | if p.ok is None: | Conditional | Checks p.ok is None. | Only the matching branch executes in _prerequisite. | Branch body |
| 88 | return unknown(p.key, p.name, p.detail or "Not known in this backend") | Return | Exits with unknown(p.key, p.name, p.detail or 'Not known in this backend'). | Control and any result return to the caller. | Caller |
| 89 | return SafetyFact( | Return | Exits with SafetyFact(key=p.key, label=p.name, source=FactSource.POLICY if p.key in _POLICY_PREREQUISITES else FactSource.RUNTIME, status=FactStatus.MET if…. | Control and any result return to the caller. | Caller |
| 90 | key=p.key, | Statement / continuation | Contributes key=p.key, to the surrounding expression, declaration or configuration. | Interpreted in _prerequisite; effects depend on adjacent lines. | Enclosing construct |
| 91 | label=p.name, | Statement / continuation | Contributes label=p.name, to the surrounding expression, declaration or configuration. | Interpreted in _prerequisite; effects depend on adjacent lines. | Enclosing construct |
| 92 | source=FactSource.POLICY if p.key in _POLICY_PREREQUISITES else FactSource.RUNTIME, | Statement / continuation | Contributes source=FactSource.POLICY if p.key in _POLICY_PREREQUISITES else FactSource.RUNTIME, to the surrounding expression, declaration or configuration. | Interpreted in _prerequisite; effects depend on adjacent lines. | Enclosing construct |
| 93 | status=FactStatus.MET if p.ok else FactStatus.NOT_MET, | Statement / continuation | Contributes status=FactStatus.MET if p.ok else FactStatus.NOT_MET, to the surrounding expression, declaration or configuration. | Interpreted in _prerequisite; effects depend on adjacent lines. | Enclosing construct |
| 94 | value="yes" if p.ok else "no", | Statement / continuation | Contributes value="yes" if p.ok else "no", to the surrounding expression, declaration or configuration. | Interpreted in _prerequisite; effects depend on adjacent lines. | Enclosing construct |
| 95 | detail=p.detail, | Statement / continuation | Contributes detail=p.detail, to the surrounding expression, declaration or configuration. | Interpreted in _prerequisite; effects depend on adjacent lines. | Enclosing construct |
| 96 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | class SafetyService: | Class definition | Binds SafetyService with bases object. | Class body is evaluated when the definition is reached. | SafetyService |
| 100 | def __init__( | Function definition | Binds __init__ with arguments self, scope: RobotScope, runtime: RobotRuntimeManager, health: HealthService, physical: PhysicalExecutionService . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 101 | self, scope: RobotScope, runtime: RobotRuntimeManager, health: HealthService, physical: PhysicalExecutionService | Statement / continuation | Contributes self, scope: RobotScope, runtime: RobotRuntimeManager, health: HealthService, physical: PhysicalExecutionService to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 102 | ) -&gt; None: | Statement / continuation | Contributes ) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 103 | self._scope = scope | Assignment / annotation | Updates self._scope from scope. | Evaluated in SafetyService.__init__; state changes may affect later calls. | self._scope |
| 104 | self._runtime = runtime | Assignment / annotation | Updates self._runtime from runtime. | Evaluated in SafetyService.__init__; state changes may affect later calls. | self._runtime |
| 105 | self._health = health | Assignment / annotation | Updates self._health from health. | Evaluated in SafetyService.__init__; state changes may affect later calls. | self._health |
| 106 | self._physical = physical | Assignment / annotation | Updates self._physical from physical. | Evaluated in SafetyService.__init__; state changes may affect later calls. | self._physical |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | def snapshot(self, robot_id: str) -&gt; SafetySnapshot: | Function definition | Binds snapshot with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | snapshot |
| 109 | adapter = self._scope.resolve(robot_id, allow_active=True) | Assignment / annotation | Updates adapter from self._scope.resolve(robot_id, allow_active=True). | Evaluated in SafetyService.snapshot; state changes may affect later calls. | adapter |
| 110 | rid = adapter.robot_id | Assignment / annotation | Updates rid from adapter.robot_id. | Evaluated in SafetyService.snapshot; state changes may affect later calls. | rid |
| 111 | runtime = self._runtime.snapshot(rid) | Assignment / annotation | Updates runtime from self._runtime.snapshot(rid). | Evaluated in SafetyService.snapshot; state changes may affect later calls. | runtime |
| 112 | health = self._health.robot(rid) | Assignment / annotation | Updates health from self._health.robot(rid). | Evaluated in SafetyService.snapshot; state changes may affect later calls. | health |
| 113 | path = adapter.paths.motions if adapter.availability("motions").available else None | Assignment / annotation | Updates path from adapter.paths.motions if adapter.availability('motions').available else None. | Evaluated in SafetyService.snapshot; state changes may affect later calls. | path |
| 114 | no_path = f"No motions path for {adapter.descriptor.name} in this backend" | Assignment / annotation | Updates no_path from f'No motions path for {adapter.descriptor.name} in this backend'. | Evaluated in SafetyService.snapshot; state changes may affect later calls. | no_path |
| 115 | facts = path.physical_facts() if path is not None else PhysicalFacts(False, False, no_path) | Assignment / annotation | Updates facts from path.physical_facts() if path is not None else PhysicalFacts(False, False, no_path). | Evaluated in SafetyService.snapshot; state changes may affect later calls. | facts |
| 116 | physical = self._physical.evaluate(rid, facts) | Assignment / annotation | Updates physical from self._physical.evaluate(rid, facts). | Evaluated in SafetyService.snapshot; state changes may affect later calls. | physical |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | permissions = [_permission(p) for p in runtime.command_permissions] | Assignment / annotation | Updates permissions from [_permission(p) for p in runtime.command_permissions]. | Evaluated in SafetyService.snapshot; state changes may affect later calls. | permissions |
| 119 | allowed = {p.kind: p.allowed for p in runtime.command_permissions} | Assignment / annotation | Updates allowed from {p.kind: p.allowed for p in runtime.command_permissions}. | Evaluated in SafetyService.snapshot; state changes may affect later calls. | allowed |
| 120 | stop = SafetyFact( | Assignment / annotation | Updates stop from SafetyFact(key='stop_semantics', label='STOP semantics', source=FactSource.POLICY, status=FactStatus.INFO, value='teleop stop', detail=STOP_DETAIL). | Evaluated in SafetyService.snapshot; state changes may affect later calls. | stop |
| 121 | key="stop_semantics", label="STOP semantics", source=FactSource.POLICY, status=FactStatus.INFO, | Statement / continuation | Contributes key="stop_semantics", label="STOP semantics", source=FactSource.POLICY, status=FactStatus.INFO, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 122 | value="teleop stop", detail=STOP_DETAIL, | Statement / continuation | Contributes value="teleop stop", detail=STOP_DETAIL, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 123 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | running = runtime.runtime_state == RuntimeState.RUNNING | Assignment / annotation | Updates running from runtime.runtime_state == RuntimeState.RUNNING. | Evaluated in SafetyService.snapshot; state changes may affect later calls. | running |
| 126 | connection_status = _CONNECTION_STATUS.get(runtime.connection_state) | Assignment / annotation | Updates connection_status from _CONNECTION_STATUS.get(runtime.connection_state). | Evaluated in SafetyService.snapshot; state changes may affect later calls. | connection_status |
| 127 | if connection_status is None:  # OFFLINE: expected without a runtime here, a warning when one runs | Conditional | Checks connection_status is None. | Only the matching branch executes in SafetyService.snapshot. | Branch body |
| 128 | connection_status = FactStatus.WARNING if running else FactStatus.INFO | Assignment / annotation | Updates connection_status from FactStatus.WARNING if running else FactStatus.INFO. | Evaluated in SafetyService.snapshot; state changes may affect later calls. | connection_status |
| 129 | telemetry = runtime.telemetry | Assignment / annotation | Updates telemetry from runtime.telemetry. | Evaluated in SafetyService.snapshot; state changes may affect later calls. | telemetry |
| 130 | if telemetry is None or not telemetry.received: | Conditional | Checks telemetry is None or not telemetry.received. | Only the matching branch executes in SafetyService.snapshot. | Branch body |
| 131 | telemetry_fact = unknown( | Assignment / annotation | Updates telemetry_fact from unknown('telemetry', 'Telemetry freshness', 'No telemetry source in this backend' if telemetry is None else 'Nothing received yet'). | Evaluated in SafetyService.snapshot; state changes may affect later calls. | telemetry_fact |
| 132 | "telemetry", "Telemetry freshness", | Statement / continuation | Contributes "telemetry", "Telemetry freshness", to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 133 | "No telemetry source in this backend" if telemetry is None else "Nothing received yet", | Statement / continuation | Contributes "No telemetry source in this backend" if telemetry is None else "Nothing received yet", to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 134 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 136 | telemetry_fact = SafetyFact( | Assignment / annotation | Updates telemetry_fact from SafetyFact(key='telemetry', label='Telemetry freshness', source=FactSource.RUNTIME, status=FactStatus.WARNING if telemetry.stale else FactStatus.OK, value='STA…. | Evaluated in SafetyService.snapshot; state changes may affect later calls. | telemetry_fact |
| 137 | key="telemetry", label="Telemetry freshness", source=FactSource.RUNTIME, | Statement / continuation | Contributes key="telemetry", label="Telemetry freshness", source=FactSource.RUNTIME, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 138 | status=FactStatus.WARNING if telemetry.stale else FactStatus.OK, | Statement / continuation | Contributes status=FactStatus.WARNING if telemetry.stale else FactStatus.OK, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 139 | value="STALE" if telemetry.stale else "FRESH", | Statement / continuation | Contributes value="STALE" if telemetry.stale else "FRESH", to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 140 | detail=f"{telemetry.age_ms} ms old (stale after {telemetry.stale_after_ms} ms)", freshness=telemetry, | Statement / continuation | Contributes detail=f"{telemetry.age_ms} ms old (stale after {telemetry.stale_after_ms} ms)", freshness=telemetry, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 141 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 142 | connection = [ | Assignment / annotation | Updates connection from [SafetyFact(key='runtime_state', label='Runtime', source=FactSource.RUNTIME, status=FactStatus.OK if running else FactStatus.FAULT if runtime.runtime_state == …. | Evaluated in SafetyService.snapshot; state changes may affect later calls. | connection |
| 143 | SafetyFact( | Function or method call | Applies SafetyFact to the configured arguments. | Runs when SafetyService.snapshot reaches the expression. | SafetyFact |
| 144 | key="runtime_state", label="Runtime", source=FactSource.RUNTIME, | Statement / continuation | Contributes key="runtime_state", label="Runtime", source=FactSource.RUNTIME, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 145 | status=FactStatus.OK if running else FactStatus.FAULT if runtime.runtime_state == RuntimeState.FAILED else FactStatus.INFO, | Statement / continuation | Contributes status=FactStatus.OK if running else FactStatus.FAULT if runtime.runtime_state == RuntimeState.FAILED else FactStatus.INFO, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 146 | value=runtime.runtime_state.value, detail=runtime.detail, | Statement / continuation | Contributes value=runtime.runtime_state.value, detail=runtime.detail, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 147 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 148 | SafetyFact( | Function or method call | Applies SafetyFact to the configured arguments. | Runs when SafetyService.snapshot reaches the expression. | SafetyFact |
| 149 | key="connection", label="Connection", source=FactSource.RUNTIME, status=connection_status, | Statement / continuation | Contributes key="connection", label="Connection", source=FactSource.RUNTIME, status=connection_status, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 150 | value=runtime.connection_state.value, | Statement / continuation | Contributes value=runtime.connection_state.value, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 151 | detail="; ".join(f"{h.label}: {h.state.value}" for h in runtime.hops) or runtime.detail, | Function or method call | Applies '; '.join to (f'{h.label}: {h.state.value}' for h in runtime.hops). | Runs when SafetyService.snapshot reaches the expression. | '; '.join |
| 152 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 | telemetry_fact, | Statement / continuation | Contributes telemetry_fact, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 154 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | physical_fact = SafetyFact( | Assignment / annotation | Updates physical_fact from SafetyFact(key='physical_execution', label='Physical execution', source=FactSource.POLICY, status=FactStatus.ALLOWED if physical.physical_execution_allowed els…. | Evaluated in SafetyService.snapshot; state changes may affect later calls. | physical_fact |
| 157 | key="physical_execution", label="Physical execution", source=FactSource.POLICY, | Statement / continuation | Contributes key="physical_execution", label="Physical execution", source=FactSource.POLICY, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 158 | status=FactStatus.ALLOWED if physical.physical_execution_allowed else FactStatus.DENIED, | Statement / continuation | Contributes status=FactStatus.ALLOWED if physical.physical_execution_allowed else FactStatus.DENIED, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 159 | value="allowed" if physical.physical_execution_allowed else "denied", detail=physical.detail, | Statement / continuation | Contributes value="allowed" if physical.physical_execution_allowed else "denied", detail=physical.detail, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 160 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 | common = [p for p in physical.prerequisites if p.key in PREREQUISITE_NAMES and p.key != "hardware_accepted"] | Assignment / annotation | Updates common from [p for p in physical.prerequisites if p.key in PREREQUISITE_NAMES and p.key != 'hardware_accepted']. | Evaluated in SafetyService.snapshot; state changes may affect later calls. | common |
| 162 | specific = [p for p in physical.prerequisites if p.key not in PREREQUISITE_NAMES] | Assignment / annotation | Updates specific from [p for p in physical.prerequisites if p.key not in PREREQUISITE_NAMES]. | Evaluated in SafetyService.snapshot; state changes may affect later calls. | specific |
| 163 | acceptance = SafetyFact( | Assignment / annotation | Updates acceptance from SafetyFact(key='hardware_acceptance', label='Hardware acceptance', source=FactSource.POLICY, status=FactStatus.MET if physical.hardware_acceptance == 'ACCEPTED…. | Evaluated in SafetyService.snapshot; state changes may affect later calls. | acceptance |
| 164 | key="hardware_acceptance", label="Hardware acceptance", source=FactSource.POLICY, | Statement / continuation | Contributes key="hardware_acceptance", label="Hardware acceptance", source=FactSource.POLICY, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 165 | status=FactStatus.MET if physical.hardware_acceptance == "ACCEPTED" else FactStatus.NOT_MET, | Statement / continuation | Contributes status=FactStatus.MET if physical.hardware_acceptance == "ACCEPTED" else FactStatus.NOT_MET, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 166 | value=physical.hardware_acceptance, detail=ACCEPTANCE_DETAIL, | Statement / continuation | Contributes value=physical.hardware_acceptance, detail=ACCEPTANCE_DETAIL, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 167 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | hazardous: list[HazardousAction] = [] | Assignment / annotation | Updates hazardous from []. | Evaluated in SafetyService.snapshot; state changes may affect later calls. | hazardous |
| 170 | hazard_detail = no_path | Assignment / annotation | Updates hazard_detail from no_path. | Evaluated in SafetyService.snapshot; state changes may affect later calls. | hazard_detail |
| 171 | if path is not None: | Conditional | Checks path is not None. | Only the matching branch executes in SafetyService.snapshot. | Branch body |
| 172 | hazard_detail = "From the robot's motion catalog (Stage 19 classification); protected actions are dry run only" | Assignment / annotation | Updates hazard_detail from "From the robot's motion catalog (Stage 19 classification); protected actions are dry run only". | Evaluated in SafetyService.snapshot; state changes may affect later calls. | hazard_detail |
| 173 | hazardous = [ | Assignment / annotation | Updates hazardous from [HazardousAction(action_id=a.id, label=a.label, hazard=a.hazard, protected=a.protected, modes=[m.value for m in a.modes], detail=a.mode_detail or '') for a in …. | Evaluated in SafetyService.snapshot; state changes may affect later calls. | hazardous |
| 174 | HazardousAction( | Function or method call | Applies HazardousAction to the configured arguments. | Runs when SafetyService.snapshot reaches the expression. | HazardousAction |
| 175 | action_id=a.id, label=a.label, hazard=a.hazard, protected=a.protected, | Statement / continuation | Contributes action_id=a.id, label=a.label, hazard=a.hazard, protected=a.protected, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 176 | modes=[m.value for m in a.modes], detail=a.mode_detail or "", | Statement / continuation | Contributes modes=[m.value for m in a.modes], detail=a.mode_detail or "", to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 177 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 178 | for a in path.catalog().actions | Function or method call | Applies path.catalog to the configured arguments. | Runs when SafetyService.snapshot reaches the expression. | path.catalog |
| 179 | if a.protected or a.hazard | Statement / continuation | Contributes if a.protected or a.hazard to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 180 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | issues = [ | Assignment / annotation | Updates issues from [SafetyIssue(severity=i.severity, code=i.code, message=i.message, subsystem=i.subsystem, source=FactSource.ROBOT if i.subsystem == 'robot' else FactSource.RUNT…. | Evaluated in SafetyService.snapshot; state changes may affect later calls. | issues |
| 183 | SafetyIssue( | Function or method call | Applies SafetyIssue to the configured arguments. | Runs when SafetyService.snapshot reaches the expression. | SafetyIssue |
| 184 | severity=i.severity, code=i.code, message=i.message, subsystem=i.subsystem, | Statement / continuation | Contributes severity=i.severity, code=i.code, message=i.message, subsystem=i.subsystem, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 185 | source=FactSource.ROBOT if i.subsystem == "robot" else FactSource.RUNTIME, | Statement / continuation | Contributes source=FactSource.ROBOT if i.subsystem == "robot" else FactSource.RUNTIME, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 186 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 | for i in health.issues | Statement / continuation | Contributes for i in health.issues to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 188 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 189 | snapshot = SafetySnapshot( | Assignment / annotation | Updates snapshot from SafetySnapshot(robot_id=rid, server_time=time.time() * 1000.0, name=adapter.descriptor.name, summary=SafetySummary(movement_commands=FactStatus.ALLOWED if allo…. | Evaluated in SafetyService.snapshot; state changes may affect later calls. | snapshot |
| 190 | robot_id=rid, | Statement / continuation | Contributes robot_id=rid, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 191 | server_time=time.time() * 1000.0, | Function or method call | Applies time.time to the configured arguments. | Runs when SafetyService.snapshot reaches the expression. | time.time |
| 192 | name=adapter.descriptor.name, | Statement / continuation | Contributes name=adapter.descriptor.name, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 193 | summary=SafetySummary( | Function or method call | Applies SafetySummary to the configured arguments. | Runs when SafetyService.snapshot reaches the expression. | SafetySummary |
| 194 | movement_commands=FactStatus.ALLOWED if allowed.get("movement") else FactStatus.DENIED, | Function or method call | Applies allowed.get to 'movement'. | Runs when SafetyService.snapshot reaches the expression. | allowed.get |
| 195 | stop_command=FactStatus.ALLOWED if allowed.get("stop") else FactStatus.DENIED, | Function or method call | Applies allowed.get to 'stop'. | Runs when SafetyService.snapshot reaches the expression. | allowed.get |
| 196 | physical_execution=physical_fact.status, | Statement / continuation | Contributes physical_execution=physical_fact.status, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 197 | hardware_acceptance=physical.hardware_acceptance, | Statement / continuation | Contributes hardware_acceptance=physical.hardware_acceptance, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 198 | unknown_facts=0, | Statement / continuation | Contributes unknown_facts=0, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 199 | warnings=0, | Statement / continuation | Contributes warnings=0, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 200 | faults=0, | Statement / continuation | Contributes faults=0, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 201 | statement=STATEMENT, | Statement / continuation | Contributes statement=STATEMENT, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 202 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 203 | command_permissions=permissions, | Statement / continuation | Contributes command_permissions=permissions, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 204 | stop=stop, | Statement / continuation | Contributes stop=stop, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 205 | connection=connection, | Statement / continuation | Contributes connection=connection, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 206 | physical_execution=physical_fact, | Statement / continuation | Contributes physical_execution=physical_fact, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 207 | physical_prerequisites=[_prerequisite(p) for p in common], | Function or method call | Applies _prerequisite to p. | Runs when SafetyService.snapshot reaches the expression. | _prerequisite |
| 208 | hardware_acceptance=acceptance, | Statement / continuation | Contributes hardware_acceptance=acceptance, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 209 | robot_prerequisites=[_prerequisite(p) for p in specific], | Function or method call | Applies _prerequisite to p. | Runs when SafetyService.snapshot reaches the expression. | _prerequisite |
| 210 | robot_reported=adapter.safety_facts(), | Function or method call | Applies adapter.safety_facts to the configured arguments. | Runs when SafetyService.snapshot reaches the expression. | adapter.safety_facts |
| 211 | hazardous_actions=hazardous, | Statement / continuation | Contributes hazardous_actions=hazardous, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 212 | hazardous_actions_detail=hazard_detail, | Statement / continuation | Contributes hazardous_actions_detail=hazard_detail, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 213 | issues=issues, | Statement / continuation | Contributes issues=issues, to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 214 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 215 | all_facts = snapshot.facts() | Assignment / annotation | Updates all_facts from snapshot.facts(). | Evaluated in SafetyService.snapshot; state changes may affect later calls. | all_facts |
| 216 | snapshot.summary.unknown_facts = sum(f.status == FactStatus.UNKNOWN for f in all_facts) | Assignment / annotation | Updates snapshot.summary.unknown_facts from sum((f.status == FactStatus.UNKNOWN for f in all_facts)). | Evaluated in SafetyService.snapshot; state changes may affect later calls. | snapshot.summary.unknown_facts |
| 217 | snapshot.summary.warnings = sum(f.status == FactStatus.WARNING for f in all_facts) + sum( | Assignment / annotation | Updates snapshot.summary.warnings from sum((f.status == FactStatus.WARNING for f in all_facts)) + sum((i.severity == Severity.WARN for i in issues)). | Evaluated in SafetyService.snapshot; state changes may affect later calls. | snapshot.summary.warnings |
| 218 | i.severity == Severity.WARN for i in issues | Statement / continuation | Contributes i.severity == Severity.WARN for i in issues to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 219 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 220 | snapshot.summary.faults = sum(f.status == FactStatus.FAULT for f in all_facts) + sum( | Assignment / annotation | Updates snapshot.summary.faults from sum((f.status == FactStatus.FAULT for f in all_facts)) + sum((i.severity in (Severity.ERROR, Severity.CRITICAL) for i in issues)). | Evaluated in SafetyService.snapshot; state changes may affect later calls. | snapshot.summary.faults |
| 221 | i.severity in (Severity.ERROR, Severity.CRITICAL) for i in issues | Statement / continuation | Contributes i.severity in (Severity.ERROR, Severity.CRITICAL) for i in issues to the surrounding expression, declaration or configuration. | Interpreted in SafetyService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 222 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 223 | return snapshot | Return | Exits with snapshot. | Control and any result return to the caller. | Caller |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |

<a id="f-f7dfd55466d734"></a>

#### 10.363 Booster_T2/dashboard/backend/app/services/sensor_service.py

- Package and format — · python · dashboard Python service. 60 lines.
- Role Robot-neutral sensor reads (Stage 23): ``GET /api/robots/{robot_id}/sensors``..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/sensors.py](part_037.md#f-e08d624cba2869), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde), [Booster_T2/dashboard/backend/app/robots/unitree_r1/sensors.py](part_040.md#f-4a2ee28d983b28), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c), [Booster_T2/dashboard/backend/app/services/host_stats.py](part_041.md#f-5f28f4e9287103), [Booster_T2/dashboard/backend/app/services/robot_scope.py](part_042.md#f-d3f2db56d45a43).
- Referenced by [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/tests/test_sensors_complete.py](part_049.md#f-35c243341a7fc0).
- Definitions SensorService L28, __init__ L29, snapshot L34, _dashboard_compute L49.

**Original source with line numbers**

```python
    1  """Robot-neutral sensor reads (Stage 23): ``GET /api/robots/{robot_id}/sensors``.
    2  
    3  The robot's adapter translates its own data into the common ``SensorSnapshot``
    4  (``RobotAdapter.sensor_snapshot()``); this service only resolves the robot and
    5  refuses a snapshot that names another robot. A read never creates, connects or
    6  starts a robot runtime: a robot without a source answers with every group
    7  saying why (unsupported, integration pending, unavailable, not reported).
    8  """
    9  
   10  from __future__ import annotations
   11  
   12  import time
   13  
   14  from typing import Optional
   15  
   16  from app.models.common import ErrorCode
   17  from app.models.sensors import ComputeValues, SensorOrigin, SensorSnapshot, SensorState
   18  from app.models.status import Freshness
   19  from app.robots.sensors import group
   20  from app.services.errors import ApiProblem
   21  from app.services.host_stats import HostStats
   22  from app.services.robot_scope import RobotScope
   23  
   24  # The host reading is re-sampled every few seconds; older than this it is shown as stale.
   25  HOST_STALE_MS = 10_000
   26  
   27  
   28  class SensorService:
   29      def __init__(self, scope: RobotScope, host: Optional[HostStats] = None) -> None:
   30          self._scope = scope
   31          # The dashboard computer's load: shown as Compute when the robot reports none.
   32          self._host = host
   33  
   34      def snapshot(self, robot_id: str) -> SensorSnapshot:
   35          adapter = self._scope.resolve(robot_id, allow_active=True)
   36          snap = adapter.sensor_snapshot()
   37          if snap.robot_id != adapter.robot_id:
   38              # Never hand one robot's sensor data out as another's.
   39              raise ApiProblem(
   40                  ErrorCode.CAPABILITY_UNAVAILABLE,
   41                  f"The sensor source of {adapter.descriptor.name} reported data of {snap.robot_id}; refused",
   42                  robot_id=adapter.robot_id,
   43                  details={"capability": "sensors", "served": snap.robot_id},
   44              )
   45          if self._host is not None and snap.compute.state == SensorState.NOT_REPORTED:
   46              snap.compute = self._dashboard_compute(snap.compute.reason)
   47          return snap
   48  
   49      def _dashboard_compute(self, robot_reason: str):  # type: ignore[no-untyped-def]
   50          """Compute = the dashboard computer (labelled so), since the robot does not report its own."""
   51          r = self._host.reading()  # type: ignore[union-attr]
   52          age_ms = max(0, int((time.time() - r.taken_at) * 1000))
   53          fresh = Freshness(received=True, last_update=r.taken_at * 1000.0, age_ms=age_ms, stale=age_ms > HOST_STALE_MS,
   54                            stale_after_ms=HOST_STALE_MS)
   55          label = f"Dashboard computer ({r.host})"
   56          if r.error:
   57              return group("compute", SensorState.ERROR, freshness=fresh, source=label, origin=SensorOrigin.DASHBOARD, reason=r.error)
   58          values = ComputeValues(**{k: getattr(r, k) for k in ComputeValues.model_fields})
   59          return group("compute", SensorState.STALE if fresh.stale else SensorState.LIVE, values=values, freshness=fresh, source=label,
   60                       origin=SensorOrigin.DASHBOARD, reason=f"The robot does not report its own load ({robot_reason})")
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot-neutral sensor reads (Stage 23): ``GET /api/robots/{robot_id}/sensors``. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The robot's adapter translates its own data into the common ``SensorSnapshot`` | Statement / continuation | Contributes The robot's adapter translates its own data into the common ``SensorSnapshot`` to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | (``RobotAdapter.sensor_snapshot()``); this service only resolves the robot and | Statement / continuation | Contributes (``RobotAdapter.sensor_snapshot()``); this service only resolves the robot and to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | refuses a snapshot that names another robot. A read never creates, connects or | Statement / continuation | Contributes refuses a snapshot that names another robot. A read never creates, connects or to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | starts a robot runtime: a robot without a source answers with every group | Statement / continuation | Contributes starts a robot runtime: a robot without a source answers with every group to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | saying why (unsupported, integration pending, unavailable, not reported). | Statement / continuation | Contributes saying why (unsupported, integration pending, unavailable, not reported). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from app.models.common import ErrorCode | Python import | from app.models.common import ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.models.sensors import ComputeValues, SensorOrigin, SensorSnapshot, SensorState | Python import | from app.models.sensors import ComputeValues, SensorOrigin, SensorSnapshot, SensorState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.models.status import Freshness | Python import | from app.models.status import Freshness | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.robots.sensors import group | Python import | from app.robots.sensors import group | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.services.host_stats import HostStats | Python import | from app.services.host_stats import HostStats | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.services.robot_scope import RobotScope | Python import | from app.services.robot_scope import RobotScope | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | # The host reading is re-sampled every few seconds; older than this it is shown as stale. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | HOST_STALE_MS = 10_000 | Assignment / annotation | Updates HOST_STALE_MS from 10000. | Evaluated in module / file scope; state changes may affect later calls. | HOST_STALE_MS |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | class SensorService: | Class definition | Binds SensorService with bases object. | Class body is evaluated when the definition is reached. | SensorService |
| 29 | def __init__(self, scope: RobotScope, host: Optional[HostStats] = None) -&gt; None: | Function definition | Binds __init__ with arguments self, scope: RobotScope, host: Optional[HostStats]=None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 30 | self._scope = scope | Assignment / annotation | Updates self._scope from scope. | Evaluated in SensorService.__init__; state changes may affect later calls. | self._scope |
| 31 | # The dashboard computer's load: shown as Compute when the robot reports none. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | self._host = host | Assignment / annotation | Updates self._host from host. | Evaluated in SensorService.__init__; state changes may affect later calls. | self._host |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | def snapshot(self, robot_id: str) -&gt; SensorSnapshot: | Function definition | Binds snapshot with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | snapshot |
| 35 | adapter = self._scope.resolve(robot_id, allow_active=True) | Assignment / annotation | Updates adapter from self._scope.resolve(robot_id, allow_active=True). | Evaluated in SensorService.snapshot; state changes may affect later calls. | adapter |
| 36 | snap = adapter.sensor_snapshot() | Assignment / annotation | Updates snap from adapter.sensor_snapshot(). | Evaluated in SensorService.snapshot; state changes may affect later calls. | snap |
| 37 | if snap.robot_id != adapter.robot_id: | Conditional | Checks snap.robot_id != adapter.robot_id. | Only the matching branch executes in SensorService.snapshot. | Branch body |
| 38 | # Never hand one robot's sensor data out as another's. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 | raise ApiProblem( | Exception | Raises ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, f'The sensor source of {adapter.descriptor.name} reported data of {snap.robot_id}; refused', robot_…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 40 | ErrorCode.CAPABILITY_UNAVAILABLE, | Statement / continuation | Contributes ErrorCode.CAPABILITY_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in SensorService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 41 | f"The sensor source of {adapter.descriptor.name} reported data of {snap.robot_id}; refused", | Statement / continuation | Contributes f"The sensor source of {adapter.descriptor.name} reported data of {snap.robot_id}; refused", to the surrounding expression, declaration or configuration. | Interpreted in SensorService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 42 | robot_id=adapter.robot_id, | Statement / continuation | Contributes robot_id=adapter.robot_id, to the surrounding expression, declaration or configuration. | Interpreted in SensorService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 43 | details={"capability": "sensors", "served": snap.robot_id}, | Statement / continuation | Contributes details={"capability": "sensors", "served": snap.robot_id}, to the surrounding expression, declaration or configuration. | Interpreted in SensorService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 44 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | if self._host is not None and snap.compute.state == SensorState.NOT_REPORTED: | Conditional | Checks self._host is not None and snap.compute.state == SensorState.NOT_REPORTED. | Only the matching branch executes in SensorService.snapshot. | Branch body |
| 46 | snap.compute = self._dashboard_compute(snap.compute.reason) | Assignment / annotation | Updates snap.compute from self._dashboard_compute(snap.compute.reason). | Evaluated in SensorService.snapshot; state changes may affect later calls. | snap.compute |
| 47 | return snap | Return | Exits with snap. | Control and any result return to the caller. | Caller |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | def _dashboard_compute(self, robot_reason: str):  # type: ignore[no-untyped-def] | Function definition | Binds _dashboard_compute with arguments self, robot_reason: str . | Defines the callable during module or class initialization; body runs on invocation. | _dashboard_compute |
| 50 | """Compute = the dashboard computer (labelled so), since the robot does not report its own.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 51 | r = self._host.reading()  # type: ignore[union-attr] | Assignment / annotation | Updates r from self._host.reading(). | Evaluated in SensorService._dashboard_compute; state changes may affect later calls. | r |
| 52 | age_ms = max(0, int((time.time() - r.taken_at) * 1000)) | Assignment / annotation | Updates age_ms from max(0, int((time.time() - r.taken_at) * 1000)). | Evaluated in SensorService._dashboard_compute; state changes may affect later calls. | age_ms |
| 53 | fresh = Freshness(received=True, last_update=r.taken_at * 1000.0, age_ms=age_ms, stale=age_ms &gt; HOST_STALE_MS, | Assignment / annotation | Updates fresh from Freshness(received=True, last_update=r.taken_at * 1000.0, age_ms=age_ms, stale=age_ms &gt; HOST_STALE_MS, stale_after_ms=HOST_STALE_MS). | Evaluated in SensorService._dashboard_compute; state changes may affect later calls. | fresh |
| 54 | stale_after_ms=HOST_STALE_MS) | Statement / continuation | Contributes stale_after_ms=HOST_STALE_MS) to the surrounding expression, declaration or configuration. | Interpreted in SensorService._dashboard_compute; effects depend on adjacent lines. | Enclosing construct |
| 55 | label = f"Dashboard computer ({r.host})" | Assignment / annotation | Updates label from f'Dashboard computer ({r.host})'. | Evaluated in SensorService._dashboard_compute; state changes may affect later calls. | label |
| 56 | if r.error: | Conditional | Checks r.error. | Only the matching branch executes in SensorService._dashboard_compute. | Branch body |
| 57 | return group("compute", SensorState.ERROR, freshness=fresh, source=label, origin=SensorOrigin.DASHBOARD, reason=r.error) | Return | Exits with group('compute', SensorState.ERROR, freshness=fresh, source=label, origin=SensorOrigin.DASHBOARD, reason=r.error). | Control and any result return to the caller. | Caller |
| 58 | values = ComputeValues(**{k: getattr(r, k) for k in ComputeValues.model_fields}) | Assignment / annotation | Updates values from ComputeValues(**{k: getattr(r, k) for k in ComputeValues.model_fields}). | Evaluated in SensorService._dashboard_compute; state changes may affect later calls. | values |
| 59 | return group("compute", SensorState.STALE if fresh.stale else SensorState.LIVE, values=values, freshness=fresh, source=label, | Return | Exits with group('compute', SensorState.STALE if fresh.stale else SensorState.LIVE, values=values, freshness=fresh, source=label, origin=SensorOrigin.DASHB…. | Control and any result return to the caller. | Caller |
| 60 | origin=SensorOrigin.DASHBOARD, reason=f"The robot does not report its own load ({robot_reason})") | Statement / continuation | Contributes origin=SensorOrigin.DASHBOARD, reason=f"The robot does not report its own load ({robot_reason})") to the surrounding expression, declaration or configuration. | Interpreted in SensorService._dashboard_compute; effects depend on adjacent lines. | Enclosing construct |

<a id="f-2e6445915adb0f"></a>

#### 10.364 Booster_T2/dashboard/backend/app/services/task_service.py

- Package and format — · python · dashboard Python service. 428 lines.
- Role AI task orchestration (Stage 28): plans from a planner, actions only through common services..
- Entry Python import / console entry point if registered.
- References [Booster_T2/assets/booster_assets/src/booster_assets/motions.py](part_035.md#f-d4ef62dd9e85c9), [Booster_T2/dashboard/backend/app/api/health.py](part_035.md#f-52b789ed316865), [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/ai_tasks.py](part_036.md#f-16e891cef7e7ab), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/health.py](part_036.md#f-96006af9e9ff88), [Booster_T2/dashboard/backend/app/models/manipulation.py](part_036.md#f-acaae012c00999), [Booster_T2/dashboard/backend/app/models/motions.py](part_036.md#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/models/navigation.py](part_036.md#f-2e5efa3e558c27), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/manipulation.py](part_038.md#f-24a7eb9c303fa0), [Booster_T2/dashboard/backend/app/robots/booster_t2/navigation.py](part_038.md#f-e93decfa4ce562), [Booster_T2/dashboard/backend/app/robots/manipulation.py](part_039.md#f-c29e30fc7763a8), [Booster_T2/dashboard/backend/app/robots/navigation.py](part_039.md#f-1006bbc96b99a3), [Booster_T2/dashboard/backend/app/robots/unitree_r1/manipulation.py](part_040.md#f-de85983446ee93), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/services/ai_planner.py](part_041.md#f-f1a18a96cb4c41), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c).
- Referenced by [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/tests/test_ai_tasks.py](part_045.md#f-27791be354e15c).
- Definitions _reason_of L69, TaskService L86, __init__ L87, _now L103, _log L106, context L117, _context L121, tasks L178, get L185, propose L192, run L215, cancel L233, _validated L254, _check L275, _advance L300, _execute L325, _refresh L362, _settle L374, _failed L382, _with L387, _observe L391, _store L410, _find L419, _conflict L426.

**Original source with line numbers**

```python
    1  """AI task orchestration (Stage 28): plans from a planner, actions only through common services.
    2  
    3      AI planner  →  AiContext (common snapshots of ONE robot)  →  raw proposal
    4                  →  PlanProposal (strict schema)  →  every step resolved against that
    5                     robot's own catalogs and policies (allowlist)
    6                  →  run: each command step through the common services of the task's
    7                     robot (MotionRequests / ManipulationService / NavigationService),
    8                     so the Stage 21 command guard and the Stage 22 physical policy decide
    9  
   10  The orchestrator is not a command authority and adds no guard of its own: it
   11  refuses what the catalogs and policies already refuse (to show why before
   12  running) and maps the services' refusals to task reasons. A task belongs to
   13  the robot it was proposed for; selecting another robot never moves, cancels
   14  or retargets it (a run then waits: ``robot_switched``). Physical tasks are
   15  rejected; the AI layer cannot enable physical execution or mark hardware
   16  accepted. Hazardous (protected) actions are refused. Runs are cooperative and
   17  deterministic: a run dispatches steps until one is in progress on the robot's
   18  path; the next run continues. Tasks live in process memory (bounded).
   19  """
   20  
   21  from __future__ import annotations
   22  
   23  import threading
   24  import time
   25  from collections import OrderedDict
   26  from typing import Any, Callable, Optional
   27  
   28  from pydantic import ValidationError
   29  
   30  from app.models.ai_tasks import (
   31      COMMAND_KINDS,
   32      SECTION_STALE_STATES,
   33      STEP_DONE_STATES,
   34      STEP_FAILED_STATES,
   35      TERMINAL_TASK_STATES,
   36      AiContext,
   37      AiReason,
   38      ContextAction,
   39      ContextSection,
   40      PlanProposal,
   41      PlanStep,
   42      StepKind,
   43      StepStatus,
   44      Task,
   45      TaskList,
   46      TaskProposalRequest,
   47      TaskStatus,
   48  )
   49  from app.models.common import ErrorCode
   50  from app.models.health import HealthLevel
   51  from app.models.manipulation import ManipulationRequest
   52  from app.models.motions import MotionMode, MotionRequestBody
   53  from app.models.navigation import NavigationGoalRequest
   54  from app.models.status import Severity
   55  from app.services.ai_planner import TaskPlanner
   56  from app.services.errors import ApiProblem
   57  
   58  HISTORY = 20
   59  STARTED = frozenset({TaskStatus.RUNNING, TaskStatus.WAITING})
   60  DOMAIN = {StepKind.MOTION: "motion", StepKind.MANIPULATION: "manipulation", StepKind.NAVIGATE: "navigation"}
   61  # Common refusals (ErrorCode, details.reason) → task reasons.
   62  _REASONS: dict[str, AiReason] = {
   63      "protected": AiReason.ACTION_PROTECTED,
   64      "physical_execution_disabled": AiReason.PHYSICAL_EXECUTION_DISABLED,
   65      "mode_not_offered": AiReason.MODE_NOT_OFFERED,
   66  }
   67  
   68  
   69  def _reason_of(problem: ApiProblem) -> AiReason:
   70      if problem.code == ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH:
   71          return AiReason.ROBOT_SWITCHED
   72      reason = (problem.details or {}).get("reason")
   73      if reason in _REASONS:
   74          return _REASONS[reason]
   75      if problem.code == ErrorCode.RUNTIME_UNAVAILABLE:
   76          return AiReason.RUNTIME_UNAVAILABLE
   77      if problem.code in (ErrorCode.CAPABILITY_UNSUPPORTED, ErrorCode.CAPABILITY_UNAVAILABLE, ErrorCode.ROBOT_INTEGRATION_PENDING):
   78          return AiReason.UNSUPPORTED_CAPABILITY
   79      if problem.code in (ErrorCode.MOTION_CONFLICT, ErrorCode.REQUEST_ID_CONFLICT):
   80          return AiReason.TASK_CONFLICT
   81      if problem.code == ErrorCode.NOT_FOUND:
   82          return AiReason.INVALID_PLAN
   83      return AiReason.REQUEST_FAILED
   84  
   85  
   86  class TaskService:
   87      def __init__(self, scope: Any, health: Any, sensors: Any, perception: Any, navigation: Any, manipulation: Any,
   88                   motions: Any, planner: TaskPlanner, clock: Callable[[], float] = time.time, logs: Any = None) -> None:
   89          self._scope = scope
   90          self._health = health
   91          self._sensors = sensors
   92          self._perception = perception
   93          self._navigation = navigation
   94          self._manipulation = manipulation
   95          self._motions = motions
   96          self.planner = planner
   97          self._clock = clock
   98          self._logs = logs
   99          self._lock = threading.RLock()
  100          self._tasks: dict[str, "OrderedDict[str, Task]"] = {}
  101          self._seq = 0
  102  
  103      def _now(self) -> float:
  104          return self._clock() * 1000.0
  105  
  106      def _log(self, task: Task, message: str, code: str, request_id: Optional[str] = None, **details: Any) -> None:
  107          """Task-level audit (Stage 30); each dispatched step is also logged by the service that ran it."""
  108          if self._logs is None:
  109              return
  110          bad = task.status in (TaskStatus.REJECTED, TaskStatus.FAILED)
  111          self._logs.add(Severity.WARN if bad else Severity.INFO, "ai", message, robot_id=task.robot_id, category="ai", code=code,
  112                         task_id=task.task_id, request_id=request_id, execution_mode=task.mode.value,
  113                         details={"status": task.status.value, **({"reason": task.reason.value} if task.reason else {}), **details})
  114  
  115      # ---- context (reads only; never builds a runtime) -------------------------------------------------
  116  
  117      def context(self, robot_id: str) -> AiContext:
  118          adapter = self._scope.resolve(robot_id, allow_active=True)
  119          return self._context(adapter.robot_id)
  120  
  121      def _context(self, rid: str) -> AiContext:
  122          health = self._health.robot(rid)
  123          permissions = {p.kind: p for p in health.runtime.command_permissions}
  124          software, movement = permissions.get("software"), permissions.get("movement")
  125          sensors = self._sensors.snapshot(rid)
  126          perception = self._perception.snapshot(rid)
  127          navigation = self._navigation.snapshot(rid)
  128          manipulation = self._manipulation.snapshot(rid)
  129          live = sum(1 for g in sensors.groups() if g.available)
  130          sections = [
  131              ContextSection(key="health", state=health.status.value, available=health.level in (HealthLevel.HEALTHY, HealthLevel.DEGRADED),
  132                             detail=health.detail),
  133              ContextSection(key="sensors", state=sensors.joints.state.value, available=sensors.joints.available,
  134                             detail=f"{live} of {len(sensors.groups())} sensor groups with data; joints {sensors.joints.state.value.lower()}"),
  135              ContextSection(key="safety", state="OBSERVED", available=True, detail="Policy and robot facts (observation only)"),
  136              ContextSection(key="perception", state=perception.detections.state.value, available=perception.detections.available,
  137                             detail=perception.detections.reason or "detections"),
  138              ContextSection(key="navigation", state=navigation.state.value, available=navigation.available, detail=navigation.reason),
  139              ContextSection(key="manipulation", state=manipulation.capability, available=manipulation.available, detail=manipulation.reason),
  140          ]
  141          manipulation_ids = {a.id for a in manipulation.actions}
  142          actions = [ContextAction(domain="manipulation", action_id=a.id, label=a.label, modes=a.modes, protected=a.protected,
  143                                   hazard=a.hazard) for a in manipulation.actions if a.modes]
  144          physical_allowed, physical_reasons = False, ["no_motion_path"]
  145          simulation, simulation_detail = False, "No motion path in this backend"
  146          if any(p.key == "motions" and p.available for p in self._scope.status(rid).paths):
  147              catalog = self._motions.catalog(rid)
  148              simulation, simulation_detail = catalog.execution.simulation, catalog.execution.detail
  149              actions = [
  150                  ContextAction(domain="motion", action_id=a.id, label=a.label, protected=a.protected, hazard=a.hazard,
  151                                modes=[m for m in a.modes if m != MotionMode.PHYSICAL] if a.availability.value in ("DRY_RUN", "AVAILABLE", "TEST_LATER") else [])
  152                  for a in catalog.actions if a.id not in manipulation_ids
  153              ] + actions
  154              status = self._motions.status(rid).physical
  155              if status is not None:
  156                  physical_allowed, physical_reasons = status.physical_execution_allowed, list(status.reasons)
  157          if navigation.commands.goal.supported:
  158              actions.append(ContextAction(domain="navigation", action_id="goal", label="Navigation goal",
  159                                           modes=[m for m in navigation.commands.goal.modes if m != MotionMode.PHYSICAL]))
  160          with self._lock:
  161              current = next((t.task_id for t in reversed(self._tasks.get(rid, {}).values()) if t.status not in TERMINAL_TASK_STATES), None)
  162          return AiContext(
  163              robot_id=rid, server_time=self._now(), name=health.name, selected=health.selected,
  164              capabilities={c.key: c.support for c in health.capabilities},
  165              health=sections[0],
  166              software_commands_allowed=bool(software and software.allowed),
  167              software_commands_reason=(software.message or software.reason) if software and not software.allowed else None,
  168              software_commands_code=software.code.value if software and not software.allowed and software.code else None,
  169              movement_commands_allowed=bool(movement and movement.allowed),
  170              simulation_available=simulation, simulation_detail=simulation_detail,
  171              sections=sections, actions=actions,
  172              physical_execution_allowed=physical_allowed, physical_reasons=physical_reasons,
  173              issues=[i.message for i in health.issues[:5]], current_task=current,
  174          )
  175  
  176      # ---- reads ----------------------------------------------------------------------------------
  177  
  178      def tasks(self, robot_id: str) -> TaskList:
  179          adapter = self._scope.resolve(robot_id, allow_active=True)
  180          rid = adapter.robot_id
  181          with self._lock:
  182              tasks = [self._observe(t) for t in reversed(self._tasks.get(rid, {}).values())]
  183          return TaskList(robot_id=rid, server_time=self._now(), planner=self.planner.name, planner_detail=self.planner.detail, tasks=tasks)
  184  
  185      def get(self, robot_id: str, task_id: str) -> Task:
  186          adapter = self._scope.resolve(robot_id, allow_active=True)
  187          with self._lock:
  188              return self._observe(self._find(adapter.robot_id, task_id))
  189  
  190      # ---- commands (explicit robot only) ------------------------------------------------------
  191  
  192      def propose(self, robot_id: str, body: TaskProposalRequest) -> Task:
  193          rid = self._scope.resolve(robot_id).robot_id
  194          context = self._context(rid)
  195          now = self._now()
  196          with self._lock:
  197              self._seq += 1
  198              task_id = f"{rid}-task-{self._seq}"
  199          base = dict(task_id=task_id, robot_id=rid, intent=body.intent, mode=body.mode, planner=self.planner.name,
  200                      created_at=now, updated_at=now, context_time=context.server_time)
  201          try:
  202              proposal = PlanProposal.model_validate(self.planner.propose(body.intent, context))
  203          except ValidationError as exc:
  204              first = exc.errors()[0]
  205              detail = f"Invalid plan from the planner: {'.'.join(str(p) for p in first['loc'])}: {first['msg']}"
  206              task = self._store(Task(**base, status=TaskStatus.REJECTED, reason=AiReason.INVALID_PLAN, detail=detail, steps=[]))
  207              self._log(task, f"AI task proposed for {rid}: {task.status.value} ({detail})", "task_proposed", planner=self.planner.name)
  208              return task
  209          steps = [PlanStep(index=i, **s.model_dump()) for i, s in enumerate(proposal.steps)]
  210          task = Task(**base, status=TaskStatus.PROPOSED, summary=proposal.summary, steps=steps)
  211          task = self._store(self._validated(task, context))
  212          self._log(task, f"AI task proposed for {rid}: {task.status.value}, {len(task.steps)} step(s)", "task_proposed", planner=self.planner.name)
  213          return task
  214  
  215      def run(self, robot_id: str, task_id: str) -> Task:
  216          rid = self._scope.resolve(robot_id).robot_id
  217          with self._lock:
  218              task = self._observe(self._find(rid, task_id))
  219              if task.status in TERMINAL_TASK_STATES:
  220                  raise self._conflict(task, f"Task {task_id} is {task.status.value}: {task.detail or 'nothing to run'}")
  221              other = next((t for t in self._tasks[rid].values() if t.task_id != task_id and t.status in STARTED), None)
  222              if other is not None:
  223                  raise self._conflict(task, f"Task {other.task_id} of {rid} is {other.status.value}; one task at a time")
  224          context = self._context(rid)  # always the task's own robot, read now
  225          task = self._validated(task, context, keep_progress=True)
  226          if task.status != TaskStatus.REJECTED:
  227              task = self._advance(task, context)
  228          task = self._store(task)
  229          dispatched = [s.request_id for s in task.steps if s.request_id]
  230          self._log(task, f"AI task run on {rid}: {task.status.value}", "task_run", dispatched_requests=dispatched)
  231          return task
  232  
  233      def cancel(self, robot_id: str, task_id: str) -> Task:
  234          rid = self._scope.resolve(robot_id).robot_id
  235          with self._lock:
  236              task = self._observe(self._find(rid, task_id))
  237              if task.status in TERMINAL_TASK_STATES:
  238                  raise self._conflict(task, f"Task {task_id} is already {task.status.value}")
  239              steps = []
  240              for s in task.steps:
  241                  if s.status == StepStatus.RUNNING:
  242                      s = s.model_copy(update={"status": StepStatus.CANCELLED, "detail": (
  243                          f"Orchestration stopped; request {s.request_id} continues under the robot's own lifecycle (no cancel interface)")})
  244                  elif s.status in (StepStatus.PENDING, StepStatus.VALID):
  245                      s = s.model_copy(update={"status": StepStatus.CANCELLED})
  246                  steps.append(s)
  247              task = self._store(task.model_copy(update={"status": TaskStatus.CANCELLED, "steps": steps, "updated_at": self._now(),
  248                                                         "detail": "Cancelled by the operator; no further step is dispatched"}))
  249          self._log(task, f"AI task cancelled on {rid}", "task_cancelled")
  250          return task
  251  
  252      # ---- validation: allowlisted action resolution --------------------------------------------------
  253  
  254      def _validated(self, task: Task, context: AiContext, keep_progress: bool = False) -> Task:
  255          if not task.steps:
  256              return task.model_copy(update={"status": TaskStatus.REJECTED, "reason": AiReason.INVALID_PLAN,
  257                                             "detail": "The planner proposed no steps for this intent"})
  258          steps, blocked = [], None
  259          for step in task.steps:
  260              if keep_progress and step.status not in (StepStatus.PENDING, StepStatus.VALID):
  261                  steps.append(step)
  262                  continue
  263              reason, detail = self._check(step, task.mode, context)
  264              step = step.model_copy(update={"status": StepStatus.BLOCKED if reason else StepStatus.VALID, "reason": reason, "detail": detail})
  265              blocked = blocked or (step if reason else None)
  266              steps.append(step)
  267          if blocked is not None:
  268              return task.model_copy(update={"steps": steps, "status": TaskStatus.REJECTED, "reason": blocked.reason, "updated_at": self._now(),
  269                                             "detail": f"Step {blocked.index + 1}: {blocked.detail}", "context_time": context.server_time})
  270          status = task.status if keep_progress and task.status in STARTED else (TaskStatus.READY if context.selected else TaskStatus.VALIDATED)
  271          detail = task.detail if keep_progress else ("" if context.selected else f"{context.name} is not the active robot: select it to run")
  272          return task.model_copy(update={"steps": steps, "status": status, "reason": None if not keep_progress else task.reason,
  273                                         "detail": detail, "context_time": context.server_time, "updated_at": self._now()})
  274  
  275      def _check(self, step: PlanStep, mode: MotionMode, context: AiContext) -> tuple[Optional[AiReason], str]:
  276          if mode == MotionMode.PHYSICAL:
  277              return AiReason.PHYSICAL_EXECUTION_DISABLED, "Physical execution is disabled by policy; the AI layer cannot enable it"
  278          if step.kind not in COMMAND_KINDS:
  279              return None, step.description
  280          domain = DOMAIN[step.kind]
  281          action_id = step.action_id if step.kind != StepKind.NAVIGATE else "goal"
  282          action = next((a for a in context.actions if a.domain == domain and a.action_id == action_id), None)
  283          if action is None:
  284              if step.kind == StepKind.NAVIGATE or context.capabilities.get(domain if domain != "motion" else "motions") in ("unsupported", "integration_pending"):
  285                  return AiReason.UNSUPPORTED_CAPABILITY, f"{context.name} offers no {domain} {'goals' if domain == 'navigation' else 'actions'} to the dashboard"
  286              return AiReason.INVALID_PLAN, f"'{action_id}' is not an action of {context.name}'s {domain} catalog"
  287          if action.protected:
  288              return AiReason.ACTION_PROTECTED, f"{action.label} is protected ({action.hazard or 'hazardous'}): never planned automatically"
  289          if mode == MotionMode.SIMULATE and mode not in action.modes and step.kind != StepKind.NAVIGATE and not context.simulation_available:
  290              return AiReason.RUNTIME_UNAVAILABLE, f"Simulation is unavailable on {context.name}'s motion path: {context.simulation_detail}"
  291          if mode not in action.modes:
  292              return AiReason.MODE_NOT_OFFERED, f"{action.label} is not offered as {mode.value} (offered: {', '.join(m.value for m in action.modes) or 'none'})"
  293          # Another robot selected is not a runtime problem: the task waits for its robot (robot_switched at run).
  294          if not context.software_commands_allowed and context.software_commands_code != ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH.value:
  295              return AiReason.RUNTIME_UNAVAILABLE, context.software_commands_reason or "The command policy refuses software commands now"
  296          return None, action.label
  297  
  298      # ---- running ------------------------------------------------------------------------------
  299  
  300      def _advance(self, task: Task, context: AiContext) -> Task:
  301          steps = list(task.steps)
  302          for i, step in enumerate(steps):
  303              if step.status in (StepStatus.DONE, StepStatus.SKIPPED):
  304                  continue
  305              if step.status == StepStatus.RUNNING:
  306                  steps[i] = step = self._refresh(task.robot_id, step)
  307                  if step.status == StepStatus.RUNNING:
  308                      return self._with(task, steps, TaskStatus.RUNNING, i, None, f"Step {i + 1} in progress on the robot's path")
  309                  if step.status == StepStatus.FAILED:
  310                      return self._failed(task, steps, i)
  311                  continue
  312              outcome = self._execute(task, step, context)
  313              if outcome is None:  # the guard refused because another robot is active: wait, nothing dispatched
  314                  return self._with(task, steps, TaskStatus.WAITING, i, AiReason.ROBOT_SWITCHED,
  315                                    f"{context.name} is not the active robot; select it and run again (nothing was sent)")
  316              steps[i] = step = outcome
  317              if step.status == StepStatus.FAILED:
  318                  return self._failed(task, steps, i)
  319              if step.status == StepStatus.RUNNING:
  320                  return self._with(task, steps, TaskStatus.RUNNING, i, None, f"Step {i + 1} in progress on the robot's path")
  321              if step.status == StepStatus.VALID:  # a wait whose condition does not hold yet
  322                  return self._with(task, steps, TaskStatus.WAITING, i, None, step.detail)
  323          return self._with(task, steps, TaskStatus.COMPLETED, None, None, "Every step done")
  324  
  325      def _execute(self, task: Task, step: PlanStep, context: AiContext) -> Optional[PlanStep]:
  326          rid = task.robot_id
  327          if step.kind == StepKind.INSPECT_STATE:
  328              section = next(s for s in context.sections if s.key == step.target)
  329              if section.state in SECTION_STALE_STATES:
  330                  return step.model_copy(update={"status": StepStatus.FAILED, "reason": AiReason.STALE_CONTEXT,
  331                                                 "detail": f"{section.key}: {section.state.lower()} ({section.detail}); not acting on it"})
  332              return step.model_copy(update={"status": StepStatus.DONE, "detail": f"{section.key}: {section.state} ({section.detail})"})
  333          if step.kind == StepKind.REPORT:
  334              done = sum(1 for s in task.steps if s.status == StepStatus.DONE)
  335              return step.model_copy(update={"status": StepStatus.DONE, "detail": f"{step.description} ({done} step(s) done)".strip()})
  336          if step.kind == StepKind.WAIT:
  337              active = self._motions.status(rid).active if any(a.domain == "motion" for a in context.actions) else None
  338              if active is not None:
  339                  return step.model_copy(update={"status": StepStatus.VALID, "detail": f"Waiting: {active.label} is still {active.state.value}"})
  340              return step.model_copy(update={"status": StepStatus.DONE, "detail": "No motion active"})
  341          request_id = f"{task.task_id}-s{step.index + 1}"
  342          try:
  343              if step.kind == StepKind.MOTION:
  344                  record = self._motions.request(rid, step.action_id, MotionRequestBody(mode=task.mode, request_id=request_id))
  345                  served, state, message = record.robot_id, record.state.value, record.message
  346              elif step.kind == StepKind.MANIPULATION:
  347                  record = self._manipulation.request(rid, ManipulationRequest(action_id=step.action_id, mode=task.mode, closure=step.closure,
  348                                                                               request_id=request_id))
  349                  served, state, message = record.robot_id, record.state.value, record.message
  350              else:
  351                  goal = self._navigation.goal(rid, NavigationGoalRequest(pose=step.pose, mode=task.mode, request_id=request_id))
  352                  served, state, message = goal.robot_id, goal.state.value, goal.detail
  353          except ApiProblem as problem:
  354              reason = _reason_of(problem)
  355              if reason == AiReason.ROBOT_SWITCHED:
  356                  return None
  357              return step.model_copy(update={"status": StepStatus.FAILED, "reason": reason, "detail": problem.message})
  358          if served != rid:  # the services refuse this already; never record a foreign result
  359              return step.model_copy(update={"status": StepStatus.FAILED, "reason": AiReason.REQUEST_FAILED, "detail": f"result of {served} refused"})
  360          return self._settle(step.model_copy(update={"request_id": request_id, "request_state": state}), message)
  361  
  362      def _refresh(self, rid: str, step: PlanStep) -> PlanStep:
  363          """A dispatched step's request state, read from the robot's own path (observation only)."""
  364          state = step.request_state
  365          if step.kind in (StepKind.MOTION, StepKind.MANIPULATION):
  366              record = self._scope.motions(rid, allow_active=True).get(step.request_id)
  367              state = record.state.value if record is not None else state
  368          elif step.kind == StepKind.NAVIGATE:
  369              goal = self._navigation.snapshot(rid).goal
  370              state = goal.state.value if goal is not None and goal.request_id == step.request_id else state
  371          return self._settle(step.model_copy(update={"request_state": state}))
  372  
  373      @staticmethod
  374      def _settle(step: PlanStep, message: str = "") -> PlanStep:
  375          detail = f"{step.description}: {step.request_state}" + (f" ({message})" if message else "")
  376          if step.request_state in STEP_DONE_STATES:
  377              return step.model_copy(update={"status": StepStatus.DONE, "detail": detail})
  378          if step.request_state in STEP_FAILED_STATES:
  379              return step.model_copy(update={"status": StepStatus.FAILED, "reason": AiReason.REQUEST_FAILED, "detail": detail})
  380          return step.model_copy(update={"status": StepStatus.RUNNING, "detail": detail})
  381  
  382      def _failed(self, task: Task, steps: list[PlanStep], i: int) -> Task:
  383          steps = [s.model_copy(update={"status": StepStatus.SKIPPED}) if j > i and s.status in (StepStatus.PENDING, StepStatus.VALID) else s
  384                   for j, s in enumerate(steps)]
  385          return self._with(task, steps, TaskStatus.FAILED, i, steps[i].reason, f"Step {i + 1}: {steps[i].detail}")
  386  
  387      def _with(self, task: Task, steps: list[PlanStep], status: TaskStatus, current: Optional[int], reason: Optional[AiReason], detail: str) -> Task:
  388          return task.model_copy(update={"steps": steps, "status": status, "current_step": current, "reason": reason, "detail": detail,
  389                                         "updated_at": self._now()})
  390  
  391      def _observe(self, task: Task) -> Task:
  392          """A read: a running step's request may have finished (no dispatch; the next run continues)."""
  393          if task.status != TaskStatus.RUNNING or task.current_step is None:
  394              return task
  395          steps = list(task.steps)
  396          i = task.current_step
  397          steps[i] = step = self._refresh(task.robot_id, steps[i])
  398          if step.status == StepStatus.RUNNING:
  399              return task
  400          if step.status == StepStatus.FAILED:
  401              updated = self._failed(task, steps, i)
  402          elif all(s.status in (StepStatus.DONE, StepStatus.SKIPPED) for s in steps):
  403              updated = self._with(task, steps, TaskStatus.COMPLETED, None, None, "Every step done")
  404          else:
  405              updated = self._with(task, steps, TaskStatus.WAITING, i, None, f"Step {i + 1} finished; run to continue")
  406          return self._store(updated)
  407  
  408      # ---- store --------------------------------------------------------------------------------
  409  
  410      def _store(self, task: Task) -> Task:
  411          task = Task.model_validate(task.model_dump())  # every stored task passes the model's truth rules
  412          with self._lock:
  413              tasks = self._tasks.setdefault(task.robot_id, OrderedDict())
  414              tasks[task.task_id] = task
  415              while len(tasks) > HISTORY:
  416                  tasks.popitem(last=False)
  417          return task
  418  
  419      def _find(self, rid: str, task_id: str) -> Task:
  420          task = self._tasks.get(rid, {}).get(task_id)
  421          if task is None:  # a task of another robot is not this robot's: never found through it
  422              raise ApiProblem(ErrorCode.NOT_FOUND, f"No task {task_id} for {rid}", robot_id=rid, details={"task_id": task_id})
  423          return task
  424  
  425      @staticmethod
  426      def _conflict(task: Task, message: str) -> ApiProblem:
  427          return ApiProblem(ErrorCode.COMMAND_DISABLED, message, robot_id=task.robot_id,
  428                            details={"reason": AiReason.TASK_CONFLICT.value, "task_id": task.task_id, "status": task.status.value})
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """AI task orchestration (Stage 28): plans from a planner, actions only through common services. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | AI planner  →  AiContext (common snapshots of ONE robot)  →  raw proposal | Statement / continuation | Contributes AI planner → AiContext (common snapshots of ONE robot) → raw proposal to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | →  PlanProposal (strict schema)  →  every step resolved against that | Statement / continuation | Contributes → PlanProposal (strict schema) → every step resolved against that to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | robot's own catalogs and policies (allowlist) | Statement / continuation | Contributes robot's own catalogs and policies (allowlist) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | →  run: each command step through the common services of the task's | Statement / continuation | Contributes → run: each command step through the common services of the task's to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | robot (MotionRequests / ManipulationService / NavigationService), | Statement / continuation | Contributes robot (MotionRequests / ManipulationService / NavigationService), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | so the Stage 21 command guard and the Stage 22 physical policy decide | Statement / continuation | Contributes so the Stage 21 command guard and the Stage 22 physical policy decide to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | The orchestrator is not a command authority and adds no guard of its own: it | Statement / continuation | Contributes The orchestrator is not a command authority and adds no guard of its own: it to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | refuses what the catalogs and policies already refuse (to show why before | Statement / continuation | Contributes refuses what the catalogs and policies already refuse (to show why before to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | running) and maps the services' refusals to task reasons. A task belongs to | Statement / continuation | Contributes running) and maps the services' refusals to task reasons. A task belongs to to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | the robot it was proposed for; selecting another robot never moves, cancels | Statement / continuation | Contributes the robot it was proposed for; selecting another robot never moves, cancels to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | or retargets it (a run then waits: ``robot_switched``). Physical tasks are | Statement / continuation | Contributes or retargets it (a run then waits: ``robot_switched``). Physical tasks are to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | rejected; the AI layer cannot enable physical execution or mark hardware | Statement / continuation | Contributes rejected; the AI layer cannot enable physical execution or mark hardware to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | accepted. Hazardous (protected) actions are refused. Runs are cooperative and | Statement / continuation | Contributes accepted. Hazardous (protected) actions are refused. Runs are cooperative and to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | deterministic: a run dispatches steps until one is in progress on the robot's | Statement / continuation | Contributes deterministic: a run dispatches steps until one is in progress on the robot's to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | path; the next run continues. Tasks live in process memory (bounded). | Statement / continuation | Contributes path; the next run continues. Tasks live in process memory (bounded). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from collections import OrderedDict | Python import | from collections import OrderedDict | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from typing import Any, Callable, Optional | Python import | from typing import Any, Callable, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | from pydantic import ValidationError | Python import | from pydantic import ValidationError | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | from app.models.ai_tasks import ( | Python import | from app.models.ai_tasks import COMMAND_KINDS, SECTION_STALE_STATES, STEP_DONE_STATES, STEP_FAILED_STATES, TERMINAL_TASK_STATES, AiContext, AiReason, ContextAction, ContextSe… | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | COMMAND_KINDS, | Statement / continuation | Contributes COMMAND_KINDS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | SECTION_STALE_STATES, | Statement / continuation | Contributes SECTION_STALE_STATES, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | STEP_DONE_STATES, | Statement / continuation | Contributes STEP_DONE_STATES, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | STEP_FAILED_STATES, | Statement / continuation | Contributes STEP_FAILED_STATES, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | TERMINAL_TASK_STATES, | Statement / continuation | Contributes TERMINAL_TASK_STATES, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | AiContext, | Statement / continuation | Contributes AiContext, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | AiReason, | Statement / continuation | Contributes AiReason, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | ContextAction, | Statement / continuation | Contributes ContextAction, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | ContextSection, | Statement / continuation | Contributes ContextSection, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | PlanProposal, | Statement / continuation | Contributes PlanProposal, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | PlanStep, | Statement / continuation | Contributes PlanStep, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | StepKind, | Statement / continuation | Contributes StepKind, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | StepStatus, | Statement / continuation | Contributes StepStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | Task, | Statement / continuation | Contributes Task, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | TaskList, | Statement / continuation | Contributes TaskList, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | TaskProposalRequest, | Statement / continuation | Contributes TaskProposalRequest, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | TaskStatus, | Statement / continuation | Contributes TaskStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | from app.models.common import ErrorCode | Python import | from app.models.common import ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 50 | from app.models.health import HealthLevel | Python import | from app.models.health import HealthLevel | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 51 | from app.models.manipulation import ManipulationRequest | Python import | from app.models.manipulation import ManipulationRequest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 52 | from app.models.motions import MotionMode, MotionRequestBody | Python import | from app.models.motions import MotionMode, MotionRequestBody | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 53 | from app.models.navigation import NavigationGoalRequest | Python import | from app.models.navigation import NavigationGoalRequest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 54 | from app.models.status import Severity | Python import | from app.models.status import Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 55 | from app.services.ai_planner import TaskPlanner | Python import | from app.services.ai_planner import TaskPlanner | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 56 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | HISTORY = 20 | Assignment / annotation | Updates HISTORY from 20. | Evaluated in module / file scope; state changes may affect later calls. | HISTORY |
| 59 | STARTED = frozenset({TaskStatus.RUNNING, TaskStatus.WAITING}) | Assignment / annotation | Updates STARTED from frozenset({TaskStatus.RUNNING, TaskStatus.WAITING}). | Evaluated in module / file scope; state changes may affect later calls. | STARTED |
| 60 | DOMAIN = {StepKind.MOTION: "motion", StepKind.MANIPULATION: "manipulation", StepKind.NAVIGATE: "navigation"} | Assignment / annotation | Updates DOMAIN from {StepKind.MOTION: 'motion', StepKind.MANIPULATION: 'manipulation', StepKind.NAVIGATE: 'navigation'}. | Evaluated in module / file scope; state changes may affect later calls. | DOMAIN |
| 61 | # Common refusals (ErrorCode, details.reason) → task reasons. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 62 | _REASONS: dict[str, AiReason] = { | Assignment / annotation | Updates _REASONS from {'protected': AiReason.ACTION_PROTECTED, 'physical_execution_disabled': AiReason.PHYSICAL_EXECUTION_DISABLED, 'mode_not_offered': AiReason.MODE_NOT_OFFERED}. | Evaluated in module / file scope; state changes may affect later calls. | _REASONS |
| 63 | "protected": AiReason.ACTION_PROTECTED, | Statement / continuation | Contributes "protected": AiReason.ACTION_PROTECTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | "physical_execution_disabled": AiReason.PHYSICAL_EXECUTION_DISABLED, | Statement / continuation | Contributes "physical_execution_disabled": AiReason.PHYSICAL_EXECUTION_DISABLED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | "mode_not_offered": AiReason.MODE_NOT_OFFERED, | Statement / continuation | Contributes "mode_not_offered": AiReason.MODE_NOT_OFFERED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | def _reason_of(problem: ApiProblem) -&gt; AiReason: | Function definition | Binds _reason_of with arguments problem: ApiProblem . | Defines the callable during module or class initialization; body runs on invocation. | _reason_of |
| 70 | if problem.code == ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH: | Conditional | Checks problem.code == ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH. | Only the matching branch executes in _reason_of. | Branch body |
| 71 | return AiReason.ROBOT_SWITCHED | Return | Exits with AiReason.ROBOT_SWITCHED. | Control and any result return to the caller. | Caller |
| 72 | reason = (problem.details or {}).get("reason") | Assignment / annotation | Updates reason from (problem.details or {}).get('reason'). | Evaluated in _reason_of; state changes may affect later calls. | reason |
| 73 | if reason in _REASONS: | Conditional | Checks reason in _REASONS. | Only the matching branch executes in _reason_of. | Branch body |
| 74 | return _REASONS[reason] | Return | Exits with _REASONS[reason]. | Control and any result return to the caller. | Caller |
| 75 | if problem.code == ErrorCode.RUNTIME_UNAVAILABLE: | Conditional | Checks problem.code == ErrorCode.RUNTIME_UNAVAILABLE. | Only the matching branch executes in _reason_of. | Branch body |
| 76 | return AiReason.RUNTIME_UNAVAILABLE | Return | Exits with AiReason.RUNTIME_UNAVAILABLE. | Control and any result return to the caller. | Caller |
| 77 | if problem.code in (ErrorCode.CAPABILITY_UNSUPPORTED, ErrorCode.CAPABILITY_UNAVAILABLE, ErrorCode.ROBOT_INTEGRATION_PENDING): | Conditional | Checks problem.code in (ErrorCode.CAPABILITY_UNSUPPORTED, ErrorCode.CAPABILITY_UNAVAILABLE, ErrorCode.ROBOT_INTEGRATION_PENDING). | Only the matching branch executes in _reason_of. | Branch body |
| 78 | return AiReason.UNSUPPORTED_CAPABILITY | Return | Exits with AiReason.UNSUPPORTED_CAPABILITY. | Control and any result return to the caller. | Caller |
| 79 | if problem.code in (ErrorCode.MOTION_CONFLICT, ErrorCode.REQUEST_ID_CONFLICT): | Conditional | Checks problem.code in (ErrorCode.MOTION_CONFLICT, ErrorCode.REQUEST_ID_CONFLICT). | Only the matching branch executes in _reason_of. | Branch body |
| 80 | return AiReason.TASK_CONFLICT | Return | Exits with AiReason.TASK_CONFLICT. | Control and any result return to the caller. | Caller |
| 81 | if problem.code == ErrorCode.NOT_FOUND: | Conditional | Checks problem.code == ErrorCode.NOT_FOUND. | Only the matching branch executes in _reason_of. | Branch body |
| 82 | return AiReason.INVALID_PLAN | Return | Exits with AiReason.INVALID_PLAN. | Control and any result return to the caller. | Caller |
| 83 | return AiReason.REQUEST_FAILED | Return | Exits with AiReason.REQUEST_FAILED. | Control and any result return to the caller. | Caller |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | class TaskService: | Class definition | Binds TaskService with bases object. | Class body is evaluated when the definition is reached. | TaskService |
| 87 | def __init__(self, scope: Any, health: Any, sensors: Any, perception: Any, navigation: Any, manipulation: Any, | Function definition | Binds __init__ with arguments self, scope: Any, health: Any, sensors: Any, perception: Any, navigation: Any, manipulation: Any, motions: Any, planner: TaskPlan… . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 88 | motions: Any, planner: TaskPlanner, clock: Callable[[], float] = time.time, logs: Any = None) -&gt; None: | Statement / continuation | Contributes motions: Any, planner: TaskPlanner, clock: Callable[[], float] = time.time, logs: Any = None) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in TaskService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 89 | self._scope = scope | Assignment / annotation | Updates self._scope from scope. | Evaluated in TaskService.__init__; state changes may affect later calls. | self._scope |
| 90 | self._health = health | Assignment / annotation | Updates self._health from health. | Evaluated in TaskService.__init__; state changes may affect later calls. | self._health |
| 91 | self._sensors = sensors | Assignment / annotation | Updates self._sensors from sensors. | Evaluated in TaskService.__init__; state changes may affect later calls. | self._sensors |
| 92 | self._perception = perception | Assignment / annotation | Updates self._perception from perception. | Evaluated in TaskService.__init__; state changes may affect later calls. | self._perception |
| 93 | self._navigation = navigation | Assignment / annotation | Updates self._navigation from navigation. | Evaluated in TaskService.__init__; state changes may affect later calls. | self._navigation |
| 94 | self._manipulation = manipulation | Assignment / annotation | Updates self._manipulation from manipulation. | Evaluated in TaskService.__init__; state changes may affect later calls. | self._manipulation |
| 95 | self._motions = motions | Assignment / annotation | Updates self._motions from motions. | Evaluated in TaskService.__init__; state changes may affect later calls. | self._motions |
| 96 | self.planner = planner | Assignment / annotation | Updates self.planner from planner. | Evaluated in TaskService.__init__; state changes may affect later calls. | self.planner |
| 97 | self._clock = clock | Assignment / annotation | Updates self._clock from clock. | Evaluated in TaskService.__init__; state changes may affect later calls. | self._clock |
| 98 | self._logs = logs | Assignment / annotation | Updates self._logs from logs. | Evaluated in TaskService.__init__; state changes may affect later calls. | self._logs |
| 99 | self._lock = threading.RLock() | Assignment / annotation | Updates self._lock from threading.RLock(). | Evaluated in TaskService.__init__; state changes may affect later calls. | self._lock |
| 100 | self._tasks: dict[str, "OrderedDict[str, Task]"] = {} | Assignment / annotation | Updates self._tasks from {}. | Evaluated in TaskService.__init__; state changes may affect later calls. | self._tasks |
| 101 | self._seq = 0 | Assignment / annotation | Updates self._seq from 0. | Evaluated in TaskService.__init__; state changes may affect later calls. | self._seq |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | def _now(self) -&gt; float: | Function definition | Binds _now with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _now |
| 104 | return self._clock() * 1000.0 | Return | Exits with self._clock() * 1000.0. | Control and any result return to the caller. | Caller |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | def _log(self, task: Task, message: str, code: str, request_id: Optional[str] = None, **details: Any) -&gt; None: | Function definition | Binds _log with arguments self, task: Task, message: str, code: str, request_id: Optional[str]=None, **details: Any . | Defines the callable during module or class initialization; body runs on invocation. | _log |
| 107 | """Task-level audit (Stage 30); each dispatched step is also logged by the service that ran it.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 108 | if self._logs is None: | Conditional | Checks self._logs is None. | Only the matching branch executes in TaskService._log. | Branch body |
| 109 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 110 | bad = task.status in (TaskStatus.REJECTED, TaskStatus.FAILED) | Assignment / annotation | Updates bad from task.status in (TaskStatus.REJECTED, TaskStatus.FAILED). | Evaluated in TaskService._log; state changes may affect later calls. | bad |
| 111 | self._logs.add(Severity.WARN if bad else Severity.INFO, "ai", message, robot_id=task.robot_id, category="ai", code=code, | Function or method call | Applies self._logs.add to Severity.WARN if bad else Severity.INFO, 'ai', message. | Runs when TaskService._log reaches the expression. | self._logs.add |
| 112 | task_id=task.task_id, request_id=request_id, execution_mode=task.mode.value, | Statement / continuation | Contributes task_id=task.task_id, request_id=request_id, execution_mode=task.mode.value, to the surrounding expression, declaration or configuration. | Interpreted in TaskService._log; effects depend on adjacent lines. | Enclosing construct |
| 113 | details={"status": task.status.value, **({"reason": task.reason.value} if task.reason else {}), **details}) | Statement / continuation | Contributes details={"status": task.status.value, **({"reason": task.reason.value} if task.reason else {}), **details}) to the surrounding expression, declaration or configuration. | Interpreted in TaskService._log; effects depend on adjacent lines. | Enclosing construct |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | # ---- context (reads only; never builds a runtime) ------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | def context(self, robot_id: str) -&gt; AiContext: | Function definition | Binds context with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | context |
| 118 | adapter = self._scope.resolve(robot_id, allow_active=True) | Assignment / annotation | Updates adapter from self._scope.resolve(robot_id, allow_active=True). | Evaluated in TaskService.context; state changes may affect later calls. | adapter |
| 119 | return self._context(adapter.robot_id) | Return | Exits with self._context(adapter.robot_id). | Control and any result return to the caller. | Caller |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | def _context(self, rid: str) -&gt; AiContext: | Function definition | Binds _context with arguments self, rid: str . | Defines the callable during module or class initialization; body runs on invocation. | _context |
| 122 | health = self._health.robot(rid) | Assignment / annotation | Updates health from self._health.robot(rid). | Evaluated in TaskService._context; state changes may affect later calls. | health |
| 123 | permissions = {p.kind: p for p in health.runtime.command_permissions} | Assignment / annotation | Updates permissions from {p.kind: p for p in health.runtime.command_permissions}. | Evaluated in TaskService._context; state changes may affect later calls. | permissions |
| 124 | software, movement = permissions.get("software"), permissions.get("movement") | Assignment / annotation | Updates (software, movement) from (permissions.get('software'), permissions.get('movement')). | Evaluated in TaskService._context; state changes may affect later calls. | (software, movement) |
| 125 | sensors = self._sensors.snapshot(rid) | Assignment / annotation | Updates sensors from self._sensors.snapshot(rid). | Evaluated in TaskService._context; state changes may affect later calls. | sensors |
| 126 | perception = self._perception.snapshot(rid) | Assignment / annotation | Updates perception from self._perception.snapshot(rid). | Evaluated in TaskService._context; state changes may affect later calls. | perception |
| 127 | navigation = self._navigation.snapshot(rid) | Assignment / annotation | Updates navigation from self._navigation.snapshot(rid). | Evaluated in TaskService._context; state changes may affect later calls. | navigation |
| 128 | manipulation = self._manipulation.snapshot(rid) | Assignment / annotation | Updates manipulation from self._manipulation.snapshot(rid). | Evaluated in TaskService._context; state changes may affect later calls. | manipulation |
| 129 | live = sum(1 for g in sensors.groups() if g.available) | Assignment / annotation | Updates live from sum((1 for g in sensors.groups() if g.available)). | Evaluated in TaskService._context; state changes may affect later calls. | live |
| 130 | sections = [ | Assignment / annotation | Updates sections from [ContextSection(key='health', state=health.status.value, available=health.level in (HealthLevel.HEALTHY, HealthLevel.DEGRADED), detail=health.detail), ContextS…. | Evaluated in TaskService._context; state changes may affect later calls. | sections |
| 131 | ContextSection(key="health", state=health.status.value, available=health.level in (HealthLevel.HEALTHY, HealthLevel.DEGRADED), | Function or method call | Applies ContextSection to the configured arguments. | Runs when TaskService._context reaches the expression. | ContextSection |
| 132 | detail=health.detail), | Statement / continuation | Contributes detail=health.detail), to the surrounding expression, declaration or configuration. | Interpreted in TaskService._context; effects depend on adjacent lines. | Enclosing construct |
| 133 | ContextSection(key="sensors", state=sensors.joints.state.value, available=sensors.joints.available, | Function or method call | Applies ContextSection to the configured arguments. | Runs when TaskService._context reaches the expression. | ContextSection |
| 134 | detail=f"{live} of {len(sensors.groups())} sensor groups with data; joints {sensors.joints.state.value.lower()}"), | Function or method call | Applies len to sensors.groups(). | Runs when TaskService._context reaches the expression. | len |
| 135 | ContextSection(key="safety", state="OBSERVED", available=True, detail="Policy and robot facts (observation only)"), | Function or method call | Applies ContextSection to the configured arguments. | Runs when TaskService._context reaches the expression. | ContextSection |
| 136 | ContextSection(key="perception", state=perception.detections.state.value, available=perception.detections.available, | Function or method call | Applies ContextSection to the configured arguments. | Runs when TaskService._context reaches the expression. | ContextSection |
| 137 | detail=perception.detections.reason or "detections"), | Statement / continuation | Contributes detail=perception.detections.reason or "detections"), to the surrounding expression, declaration or configuration. | Interpreted in TaskService._context; effects depend on adjacent lines. | Enclosing construct |
| 138 | ContextSection(key="navigation", state=navigation.state.value, available=navigation.available, detail=navigation.reason), | Function or method call | Applies ContextSection to the configured arguments. | Runs when TaskService._context reaches the expression. | ContextSection |
| 139 | ContextSection(key="manipulation", state=manipulation.capability, available=manipulation.available, detail=manipulation.reason), | Function or method call | Applies ContextSection to the configured arguments. | Runs when TaskService._context reaches the expression. | ContextSection |
| 140 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 141 | manipulation_ids = {a.id for a in manipulation.actions} | Assignment / annotation | Updates manipulation_ids from {a.id for a in manipulation.actions}. | Evaluated in TaskService._context; state changes may affect later calls. | manipulation_ids |
| 142 | actions = [ContextAction(domain="manipulation", action_id=a.id, label=a.label, modes=a.modes, protected=a.protected, | Assignment / annotation | Updates actions from [ContextAction(domain='manipulation', action_id=a.id, label=a.label, modes=a.modes, protected=a.protected, hazard=a.hazard) for a in manipulation.actions if a.…. | Evaluated in TaskService._context; state changes may affect later calls. | actions |
| 143 | hazard=a.hazard) for a in manipulation.actions if a.modes] | Statement / continuation | Contributes hazard=a.hazard) for a in manipulation.actions if a.modes] to the surrounding expression, declaration or configuration. | Interpreted in TaskService._context; effects depend on adjacent lines. | Enclosing construct |
| 144 | physical_allowed, physical_reasons = False, ["no_motion_path"] | Assignment / annotation | Updates (physical_allowed, physical_reasons) from (False, ['no_motion_path']). | Evaluated in TaskService._context; state changes may affect later calls. | (physical_allowed, physical_reasons) |
| 145 | simulation, simulation_detail = False, "No motion path in this backend" | Assignment / annotation | Updates (simulation, simulation_detail) from (False, 'No motion path in this backend'). | Evaluated in TaskService._context; state changes may affect later calls. | (simulation, simulation_detail) |
| 146 | if any(p.key == "motions" and p.available for p in self._scope.status(rid).paths): | Conditional | Checks any((p.key == 'motions' and p.available for p in self._scope.status(rid).paths)). | Only the matching branch executes in TaskService._context. | Branch body |
| 147 | catalog = self._motions.catalog(rid) | Assignment / annotation | Updates catalog from self._motions.catalog(rid). | Evaluated in TaskService._context; state changes may affect later calls. | catalog |
| 148 | simulation, simulation_detail = catalog.execution.simulation, catalog.execution.detail | Assignment / annotation | Updates (simulation, simulation_detail) from (catalog.execution.simulation, catalog.execution.detail). | Evaluated in TaskService._context; state changes may affect later calls. | (simulation, simulation_detail) |
| 149 | actions = [ | Assignment / annotation | Updates actions from [ContextAction(domain='motion', action_id=a.id, label=a.label, protected=a.protected, hazard=a.hazard, modes=[m for m in a.modes if m != MotionMode.PHYSICAL] i…. | Evaluated in TaskService._context; state changes may affect later calls. | actions |
| 150 | ContextAction(domain="motion", action_id=a.id, label=a.label, protected=a.protected, hazard=a.hazard, | Function or method call | Applies ContextAction to the configured arguments. | Runs when TaskService._context reaches the expression. | ContextAction |
| 151 | modes=[m for m in a.modes if m != MotionMode.PHYSICAL] if a.availability.value in ("DRY_RUN", "AVAILABLE", "TEST_LATER") else []) | Statement / continuation | Contributes modes=[m for m in a.modes if m != MotionMode.PHYSICAL] if a.availability.value in ("DRY_RUN", "AVAILABLE", "TEST_LATER") else []) to the surrounding expression, declaration or configuration. | Interpreted in TaskService._context; effects depend on adjacent lines. | Enclosing construct |
| 152 | for a in catalog.actions if a.id not in manipulation_ids | Statement / continuation | Contributes for a in catalog.actions if a.id not in manipulation_ids to the surrounding expression, declaration or configuration. | Interpreted in TaskService._context; effects depend on adjacent lines. | Enclosing construct |
| 153 | ] + actions | Statement / continuation | Contributes ] + actions to the surrounding expression, declaration or configuration. | Interpreted in TaskService._context; effects depend on adjacent lines. | Enclosing construct |
| 154 | status = self._motions.status(rid).physical | Assignment / annotation | Updates status from self._motions.status(rid).physical. | Evaluated in TaskService._context; state changes may affect later calls. | status |
| 155 | if status is not None: | Conditional | Checks status is not None. | Only the matching branch executes in TaskService._context. | Branch body |
| 156 | physical_allowed, physical_reasons = status.physical_execution_allowed, list(status.reasons) | Assignment / annotation | Updates (physical_allowed, physical_reasons) from (status.physical_execution_allowed, list(status.reasons)). | Evaluated in TaskService._context; state changes may affect later calls. | (physical_allowed, physical_reasons) |
| 157 | if navigation.commands.goal.supported: | Conditional | Checks navigation.commands.goal.supported. | Only the matching branch executes in TaskService._context. | Branch body |
| 158 | actions.append(ContextAction(domain="navigation", action_id="goal", label="Navigation goal", | Function or method call | Applies actions.append to ContextAction(domain='navigation', action_id='goal', label='Navigation goal', modes=[m for m in navigation.commands.goal.modes if m != MotionMod…. | Runs when TaskService._context reaches the expression. | actions.append |
| 159 | modes=[m for m in navigation.commands.goal.modes if m != MotionMode.PHYSICAL])) | Statement / continuation | Contributes modes=[m for m in navigation.commands.goal.modes if m != MotionMode.PHYSICAL])) to the surrounding expression, declaration or configuration. | Interpreted in TaskService._context; effects depend on adjacent lines. | Enclosing construct |
| 160 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 161 | current = next((t.task_id for t in reversed(self._tasks.get(rid, {}).values()) if t.status not in TERMINAL_TASK_STATES), None) | Assignment / annotation | Updates current from next((t.task_id for t in reversed(self._tasks.get(rid, {}).values()) if t.status not in TERMINAL_TASK_STATES), None). | Evaluated in TaskService._context; state changes may affect later calls. | current |
| 162 | return AiContext( | Return | Exits with AiContext(robot_id=rid, server_time=self._now(), name=health.name, selected=health.selected, capabilities={c.key: c.support for c in health.capa…. | Control and any result return to the caller. | Caller |
| 163 | robot_id=rid, server_time=self._now(), name=health.name, selected=health.selected, | Function or method call | Applies self._now to the configured arguments. | Runs when TaskService._context reaches the expression. | self._now |
| 164 | capabilities={c.key: c.support for c in health.capabilities}, | Statement / continuation | Contributes capabilities={c.key: c.support for c in health.capabilities}, to the surrounding expression, declaration or configuration. | Interpreted in TaskService._context; effects depend on adjacent lines. | Enclosing construct |
| 165 | health=sections[0], | Statement / continuation | Contributes health=sections[0], to the surrounding expression, declaration or configuration. | Interpreted in TaskService._context; effects depend on adjacent lines. | Enclosing construct |
| 166 | software_commands_allowed=bool(software and software.allowed), | Function or method call | Applies bool to software and software.allowed. | Runs when TaskService._context reaches the expression. | bool |
| 167 | software_commands_reason=(software.message or software.reason) if software and not software.allowed else None, | Statement / continuation | Contributes software_commands_reason=(software.message or software.reason) if software and not software.allowed else None, to the surrounding expression, declaration or configuration. | Interpreted in TaskService._context; effects depend on adjacent lines. | Enclosing construct |
| 168 | software_commands_code=software.code.value if software and not software.allowed and software.code else None, | Statement / continuation | Contributes software_commands_code=software.code.value if software and not software.allowed and software.code else None, to the surrounding expression, declaration or configuration. | Interpreted in TaskService._context; effects depend on adjacent lines. | Enclosing construct |
| 169 | movement_commands_allowed=bool(movement and movement.allowed), | Function or method call | Applies bool to movement and movement.allowed. | Runs when TaskService._context reaches the expression. | bool |
| 170 | simulation_available=simulation, simulation_detail=simulation_detail, | Statement / continuation | Contributes simulation_available=simulation, simulation_detail=simulation_detail, to the surrounding expression, declaration or configuration. | Interpreted in TaskService._context; effects depend on adjacent lines. | Enclosing construct |
| 171 | sections=sections, actions=actions, | Statement / continuation | Contributes sections=sections, actions=actions, to the surrounding expression, declaration or configuration. | Interpreted in TaskService._context; effects depend on adjacent lines. | Enclosing construct |
| 172 | physical_execution_allowed=physical_allowed, physical_reasons=physical_reasons, | Statement / continuation | Contributes physical_execution_allowed=physical_allowed, physical_reasons=physical_reasons, to the surrounding expression, declaration or configuration. | Interpreted in TaskService._context; effects depend on adjacent lines. | Enclosing construct |
| 173 | issues=[i.message for i in health.issues[:5]], current_task=current, | Statement / continuation | Contributes issues=[i.message for i in health.issues[:5]], current_task=current, to the surrounding expression, declaration or configuration. | Interpreted in TaskService._context; effects depend on adjacent lines. | Enclosing construct |
| 174 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | # ---- reads ---------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | def tasks(self, robot_id: str) -&gt; TaskList: | Function definition | Binds tasks with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | tasks |
| 179 | adapter = self._scope.resolve(robot_id, allow_active=True) | Assignment / annotation | Updates adapter from self._scope.resolve(robot_id, allow_active=True). | Evaluated in TaskService.tasks; state changes may affect later calls. | adapter |
| 180 | rid = adapter.robot_id | Assignment / annotation | Updates rid from adapter.robot_id. | Evaluated in TaskService.tasks; state changes may affect later calls. | rid |
| 181 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 182 | tasks = [self._observe(t) for t in reversed(self._tasks.get(rid, {}).values())] | Assignment / annotation | Updates tasks from [self._observe(t) for t in reversed(self._tasks.get(rid, {}).values())]. | Evaluated in TaskService.tasks; state changes may affect later calls. | tasks |
| 183 | return TaskList(robot_id=rid, server_time=self._now(), planner=self.planner.name, planner_detail=self.planner.detail, tasks=tasks) | Return | Exits with TaskList(robot_id=rid, server_time=self._now(), planner=self.planner.name, planner_detail=self.planner.detail, tasks=tasks). | Control and any result return to the caller. | Caller |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | def get(self, robot_id: str, task_id: str) -&gt; Task: | Function definition | Binds get with arguments self, robot_id: str, task_id: str . | Defines the callable during module or class initialization; body runs on invocation. | get |
| 186 | adapter = self._scope.resolve(robot_id, allow_active=True) | Assignment / annotation | Updates adapter from self._scope.resolve(robot_id, allow_active=True). | Evaluated in TaskService.get; state changes may affect later calls. | adapter |
| 187 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 188 | return self._observe(self._find(adapter.robot_id, task_id)) | Return | Exits with self._observe(self._find(adapter.robot_id, task_id)). | Control and any result return to the caller. | Caller |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | # ---- commands (explicit robot only) ------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | def propose(self, robot_id: str, body: TaskProposalRequest) -&gt; Task: | Function definition | Binds propose with arguments self, robot_id: str, body: TaskProposalRequest . | Defines the callable during module or class initialization; body runs on invocation. | propose |
| 193 | rid = self._scope.resolve(robot_id).robot_id | Assignment / annotation | Updates rid from self._scope.resolve(robot_id).robot_id. | Evaluated in TaskService.propose; state changes may affect later calls. | rid |
| 194 | context = self._context(rid) | Assignment / annotation | Updates context from self._context(rid). | Evaluated in TaskService.propose; state changes may affect later calls. | context |
| 195 | now = self._now() | Assignment / annotation | Updates now from self._now(). | Evaluated in TaskService.propose; state changes may affect later calls. | now |
| 196 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 197 | self._seq += 1 | Assignment / annotation | Updates self._seq from 1. | Evaluated in TaskService.propose; state changes may affect later calls. | self._seq |
| 198 | task_id = f"{rid}-task-{self._seq}" | Assignment / annotation | Updates task_id from f'{rid}-task-{self._seq}'. | Evaluated in TaskService.propose; state changes may affect later calls. | task_id |
| 199 | base = dict(task_id=task_id, robot_id=rid, intent=body.intent, mode=body.mode, planner=self.planner.name, | Assignment / annotation | Updates base from dict(task_id=task_id, robot_id=rid, intent=body.intent, mode=body.mode, planner=self.planner.name, created_at=now, updated_at=now, context_time=context.server_…. | Evaluated in TaskService.propose; state changes may affect later calls. | base |
| 200 | created_at=now, updated_at=now, context_time=context.server_time) | Statement / continuation | Contributes created_at=now, updated_at=now, context_time=context.server_time) to the surrounding expression, declaration or configuration. | Interpreted in TaskService.propose; effects depend on adjacent lines. | Enclosing construct |
| 201 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in TaskService.propose; effects depend on adjacent lines. | Enclosing construct |
| 202 | proposal = PlanProposal.model_validate(self.planner.propose(body.intent, context)) | Assignment / annotation | Updates proposal from PlanProposal.model_validate(self.planner.propose(body.intent, context)). | Evaluated in TaskService.propose; state changes may affect later calls. | proposal |
| 203 | except ValidationError as exc: | Statement / continuation | Contributes except ValidationError as exc: to the surrounding expression, declaration or configuration. | Interpreted in TaskService.propose; effects depend on adjacent lines. | Enclosing construct |
| 204 | first = exc.errors()[0] | Assignment / annotation | Updates first from exc.errors()[0]. | Evaluated in TaskService.propose; state changes may affect later calls. | first |
| 205 | detail = f"Invalid plan from the planner: {'.'.join(str(p) for p in first['loc'])}: {first['msg']}" | Assignment / annotation | Updates detail from f'Invalid plan from the planner: {'.'.join((str(p) for p in first['loc']))}: {first['msg']}'. | Evaluated in TaskService.propose; state changes may affect later calls. | detail |
| 206 | task = self._store(Task(**base, status=TaskStatus.REJECTED, reason=AiReason.INVALID_PLAN, detail=detail, steps=[])) | Assignment / annotation | Updates task from self._store(Task(**base, status=TaskStatus.REJECTED, reason=AiReason.INVALID_PLAN, detail=detail, steps=[])). | Evaluated in TaskService.propose; state changes may affect later calls. | task |
| 207 | self._log(task, f"AI task proposed for {rid}: {task.status.value} ({detail})", "task_proposed", planner=self.planner.name) | Function or method call | Applies self._log to task, f'AI task proposed for {rid}: {task.status.value} ({detail})', 'task_proposed'. | Runs when TaskService.propose reaches the expression. | self._log |
| 208 | return task | Return | Exits with task. | Control and any result return to the caller. | Caller |
| 209 | steps = [PlanStep(index=i, **s.model_dump()) for i, s in enumerate(proposal.steps)] | Assignment / annotation | Updates steps from [PlanStep(index=i, **s.model_dump()) for i, s in enumerate(proposal.steps)]. | Evaluated in TaskService.propose; state changes may affect later calls. | steps |
| 210 | task = Task(**base, status=TaskStatus.PROPOSED, summary=proposal.summary, steps=steps) | Assignment / annotation | Updates task from Task(**base, status=TaskStatus.PROPOSED, summary=proposal.summary, steps=steps). | Evaluated in TaskService.propose; state changes may affect later calls. | task |
| 211 | task = self._store(self._validated(task, context)) | Assignment / annotation | Updates task from self._store(self._validated(task, context)). | Evaluated in TaskService.propose; state changes may affect later calls. | task |
| 212 | self._log(task, f"AI task proposed for {rid}: {task.status.value}, {len(task.steps)} step(s)", "task_proposed", planner=self.planner.name) | Function or method call | Applies self._log to task, f'AI task proposed for {rid}: {task.status.value}, {len(task.steps)} step(s)', 'task_proposed'. | Runs when TaskService.propose reaches the expression. | self._log |
| 213 | return task | Return | Exits with task. | Control and any result return to the caller. | Caller |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 | def run(self, robot_id: str, task_id: str) -&gt; Task: | Function definition | Binds run with arguments self, robot_id: str, task_id: str . | Defines the callable during module or class initialization; body runs on invocation. | run |
| 216 | rid = self._scope.resolve(robot_id).robot_id | Assignment / annotation | Updates rid from self._scope.resolve(robot_id).robot_id. | Evaluated in TaskService.run; state changes may affect later calls. | rid |
| 217 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 218 | task = self._observe(self._find(rid, task_id)) | Assignment / annotation | Updates task from self._observe(self._find(rid, task_id)). | Evaluated in TaskService.run; state changes may affect later calls. | task |
| 219 | if task.status in TERMINAL_TASK_STATES: | Conditional | Checks task.status in TERMINAL_TASK_STATES. | Only the matching branch executes in TaskService.run. | Branch body |
| 220 | raise self._conflict(task, f"Task {task_id} is {task.status.value}: {task.detail or 'nothing to run'}") | Exception | Raises self._conflict(task, f'Task {task_id} is {task.status.value}: {task.detail or 'nothing to run'}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 221 | other = next((t for t in self._tasks[rid].values() if t.task_id != task_id and t.status in STARTED), None) | Assignment / annotation | Updates other from next((t for t in self._tasks[rid].values() if t.task_id != task_id and t.status in STARTED), None). | Evaluated in TaskService.run; state changes may affect later calls. | other |
| 222 | if other is not None: | Conditional | Checks other is not None. | Only the matching branch executes in TaskService.run. | Branch body |
| 223 | raise self._conflict(task, f"Task {other.task_id} of {rid} is {other.status.value}; one task at a time") | Exception | Raises self._conflict(task, f'Task {other.task_id} of {rid} is {other.status.value}; one task at a time'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 224 | context = self._context(rid)  # always the task's own robot, read now | Assignment / annotation | Updates context from self._context(rid). | Evaluated in TaskService.run; state changes may affect later calls. | context |
| 225 | task = self._validated(task, context, keep_progress=True) | Assignment / annotation | Updates task from self._validated(task, context, keep_progress=True). | Evaluated in TaskService.run; state changes may affect later calls. | task |
| 226 | if task.status != TaskStatus.REJECTED: | Conditional | Checks task.status != TaskStatus.REJECTED. | Only the matching branch executes in TaskService.run. | Branch body |
| 227 | task = self._advance(task, context) | Assignment / annotation | Updates task from self._advance(task, context). | Evaluated in TaskService.run; state changes may affect later calls. | task |
| 228 | task = self._store(task) | Assignment / annotation | Updates task from self._store(task). | Evaluated in TaskService.run; state changes may affect later calls. | task |
| 229 | dispatched = [s.request_id for s in task.steps if s.request_id] | Assignment / annotation | Updates dispatched from [s.request_id for s in task.steps if s.request_id]. | Evaluated in TaskService.run; state changes may affect later calls. | dispatched |
| 230 | self._log(task, f"AI task run on {rid}: {task.status.value}", "task_run", dispatched_requests=dispatched) | Function or method call | Applies self._log to task, f'AI task run on {rid}: {task.status.value}', 'task_run'. | Runs when TaskService.run reaches the expression. | self._log |
| 231 | return task | Return | Exits with task. | Control and any result return to the caller. | Caller |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | def cancel(self, robot_id: str, task_id: str) -&gt; Task: | Function definition | Binds cancel with arguments self, robot_id: str, task_id: str . | Defines the callable during module or class initialization; body runs on invocation. | cancel |
| 234 | rid = self._scope.resolve(robot_id).robot_id | Assignment / annotation | Updates rid from self._scope.resolve(robot_id).robot_id. | Evaluated in TaskService.cancel; state changes may affect later calls. | rid |
| 235 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 236 | task = self._observe(self._find(rid, task_id)) | Assignment / annotation | Updates task from self._observe(self._find(rid, task_id)). | Evaluated in TaskService.cancel; state changes may affect later calls. | task |
| 237 | if task.status in TERMINAL_TASK_STATES: | Conditional | Checks task.status in TERMINAL_TASK_STATES. | Only the matching branch executes in TaskService.cancel. | Branch body |
| 238 | raise self._conflict(task, f"Task {task_id} is already {task.status.value}") | Exception | Raises self._conflict(task, f'Task {task_id} is already {task.status.value}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 239 | steps = [] | Assignment / annotation | Updates steps from []. | Evaluated in TaskService.cancel; state changes may affect later calls. | steps |
| 240 | for s in task.steps: | Iteration | Binds s for members of task.steps. | Repeats the enclosed operations in TaskService.cancel. | Loop body |
| 241 | if s.status == StepStatus.RUNNING: | Conditional | Checks s.status == StepStatus.RUNNING. | Only the matching branch executes in TaskService.cancel. | Branch body |
| 242 | s = s.model_copy(update={"status": StepStatus.CANCELLED, "detail": ( | Assignment / annotation | Updates s from s.model_copy(update={'status': StepStatus.CANCELLED, 'detail': f"Orchestration stopped; request {s.request_id} continues under the robot's own lifecycle (no ca…. | Evaluated in TaskService.cancel; state changes may affect later calls. | s |
| 243 | f"Orchestration stopped; request {s.request_id} continues under the robot's own lifecycle (no cancel interface)")}) | Statement / continuation | Contributes f"Orchestration stopped; request {s.request_id} continues under the robot's own lifecycle (no cancel interface)")}) to the surrounding expression, declaration or configuration. | Interpreted in TaskService.cancel; effects depend on adjacent lines. | Enclosing construct |
| 244 | elif s.status in (StepStatus.PENDING, StepStatus.VALID): | Conditional | Checks s.status in (StepStatus.PENDING, StepStatus.VALID). | Only the matching branch executes in TaskService.cancel. | Branch body |
| 245 | s = s.model_copy(update={"status": StepStatus.CANCELLED}) | Assignment / annotation | Updates s from s.model_copy(update={'status': StepStatus.CANCELLED}). | Evaluated in TaskService.cancel; state changes may affect later calls. | s |
| 246 | steps.append(s) | Function or method call | Applies steps.append to s. | Runs when TaskService.cancel reaches the expression. | steps.append |
| 247 | task = self._store(task.model_copy(update={"status": TaskStatus.CANCELLED, "steps": steps, "updated_at": self._now(), | Assignment / annotation | Updates task from self._store(task.model_copy(update={'status': TaskStatus.CANCELLED, 'steps': steps, 'updated_at': self._now(), 'detail': 'Cancelled by the operator; no further…. | Evaluated in TaskService.cancel; state changes may affect later calls. | task |
| 248 | "detail": "Cancelled by the operator; no further step is dispatched"})) | Statement / continuation | Contributes "detail": "Cancelled by the operator; no further step is dispatched"})) to the surrounding expression, declaration or configuration. | Interpreted in TaskService.cancel; effects depend on adjacent lines. | Enclosing construct |
| 249 | self._log(task, f"AI task cancelled on {rid}", "task_cancelled") | Function or method call | Applies self._log to task, f'AI task cancelled on {rid}', 'task_cancelled'. | Runs when TaskService.cancel reaches the expression. | self._log |
| 250 | return task | Return | Exits with task. | Control and any result return to the caller. | Caller |
| 251 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 252 | # ---- validation: allowlisted action resolution -------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | def _validated(self, task: Task, context: AiContext, keep_progress: bool = False) -&gt; Task: | Function definition | Binds _validated with arguments self, task: Task, context: AiContext, keep_progress: bool=False . | Defines the callable during module or class initialization; body runs on invocation. | _validated |
| 255 | if not task.steps: | Conditional | Checks not task.steps. | Only the matching branch executes in TaskService._validated. | Branch body |
| 256 | return task.model_copy(update={"status": TaskStatus.REJECTED, "reason": AiReason.INVALID_PLAN, | Return | Exits with task.model_copy(update={'status': TaskStatus.REJECTED, 'reason': AiReason.INVALID_PLAN, 'detail': 'The planner proposed no steps for this intent…. | Control and any result return to the caller. | Caller |
| 257 | "detail": "The planner proposed no steps for this intent"}) | Statement / continuation | Contributes "detail": "The planner proposed no steps for this intent"}) to the surrounding expression, declaration or configuration. | Interpreted in TaskService._validated; effects depend on adjacent lines. | Enclosing construct |
| 258 | steps, blocked = [], None | Assignment / annotation | Updates (steps, blocked) from ([], None). | Evaluated in TaskService._validated; state changes may affect later calls. | (steps, blocked) |
| 259 | for step in task.steps: | Iteration | Binds step for members of task.steps. | Repeats the enclosed operations in TaskService._validated. | Loop body |
| 260 | if keep_progress and step.status not in (StepStatus.PENDING, StepStatus.VALID): | Conditional | Checks keep_progress and step.status not in (StepStatus.PENDING, StepStatus.VALID). | Only the matching branch executes in TaskService._validated. | Branch body |
| 261 | steps.append(step) | Function or method call | Applies steps.append to step. | Runs when TaskService._validated reaches the expression. | steps.append |
| 262 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in TaskService._validated; effects depend on adjacent lines. | Enclosing construct |
| 263 | reason, detail = self._check(step, task.mode, context) | Assignment / annotation | Updates (reason, detail) from self._check(step, task.mode, context). | Evaluated in TaskService._validated; state changes may affect later calls. | (reason, detail) |
| 264 | step = step.model_copy(update={"status": StepStatus.BLOCKED if reason else StepStatus.VALID, "reason": reason, "detail": detail}) | Assignment / annotation | Updates step from step.model_copy(update={'status': StepStatus.BLOCKED if reason else StepStatus.VALID, 'reason': reason, 'detail': detail}). | Evaluated in TaskService._validated; state changes may affect later calls. | step |
| 265 | blocked = blocked or (step if reason else None) | Assignment / annotation | Updates blocked from blocked or (step if reason else None). | Evaluated in TaskService._validated; state changes may affect later calls. | blocked |
| 266 | steps.append(step) | Function or method call | Applies steps.append to step. | Runs when TaskService._validated reaches the expression. | steps.append |
| 267 | if blocked is not None: | Conditional | Checks blocked is not None. | Only the matching branch executes in TaskService._validated. | Branch body |
| 268 | return task.model_copy(update={"steps": steps, "status": TaskStatus.REJECTED, "reason": blocked.reason, "updated_at": self._now(), | Return | Exits with task.model_copy(update={'steps': steps, 'status': TaskStatus.REJECTED, 'reason': blocked.reason, 'updated_at': self._now(), 'detail': f'Step {bl…. | Control and any result return to the caller. | Caller |
| 269 | "detail": f"Step {blocked.index + 1}: {blocked.detail}", "context_time": context.server_time}) | Statement / continuation | Contributes "detail": f"Step {blocked.index + 1}: {blocked.detail}", "context_time": context.server_time}) to the surrounding expression, declaration or configuration. | Interpreted in TaskService._validated; effects depend on adjacent lines. | Enclosing construct |
| 270 | status = task.status if keep_progress and task.status in STARTED else (TaskStatus.READY if context.selected else TaskStatus.VALIDATED) | Assignment / annotation | Updates status from task.status if keep_progress and task.status in STARTED else TaskStatus.READY if context.selected else TaskStatus.VALIDATED. | Evaluated in TaskService._validated; state changes may affect later calls. | status |
| 271 | detail = task.detail if keep_progress else ("" if context.selected else f"{context.name} is not the active robot: select it to run") | Assignment / annotation | Updates detail from task.detail if keep_progress else '' if context.selected else f'{context.name} is not the active robot: select it to run'. | Evaluated in TaskService._validated; state changes may affect later calls. | detail |
| 272 | return task.model_copy(update={"steps": steps, "status": status, "reason": None if not keep_progress else task.reason, | Return | Exits with task.model_copy(update={'steps': steps, 'status': status, 'reason': None if not keep_progress else task.reason, 'detail': detail, 'context_time'…. | Control and any result return to the caller. | Caller |
| 273 | "detail": detail, "context_time": context.server_time, "updated_at": self._now()}) | Function or method call | Applies self._now to the configured arguments. | Runs when TaskService._validated reaches the expression. | self._now |
| 274 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 275 | def _check(self, step: PlanStep, mode: MotionMode, context: AiContext) -&gt; tuple[Optional[AiReason], str]: | Function definition | Binds _check with arguments self, step: PlanStep, mode: MotionMode, context: AiContext . | Defines the callable during module or class initialization; body runs on invocation. | _check |
| 276 | if mode == MotionMode.PHYSICAL: | Conditional | Checks mode == MotionMode.PHYSICAL. | Only the matching branch executes in TaskService._check. | Branch body |
| 277 | return AiReason.PHYSICAL_EXECUTION_DISABLED, "Physical execution is disabled by policy; the AI layer cannot enable it" | Return | Exits with (AiReason.PHYSICAL_EXECUTION_DISABLED, 'Physical execution is disabled by policy; the AI layer cannot enable it'). | Control and any result return to the caller. | Caller |
| 278 | if step.kind not in COMMAND_KINDS: | Conditional | Checks step.kind not in COMMAND_KINDS. | Only the matching branch executes in TaskService._check. | Branch body |
| 279 | return None, step.description | Return | Exits with (None, step.description). | Control and any result return to the caller. | Caller |
| 280 | domain = DOMAIN[step.kind] | Assignment / annotation | Updates domain from DOMAIN[step.kind]. | Evaluated in TaskService._check; state changes may affect later calls. | domain |
| 281 | action_id = step.action_id if step.kind != StepKind.NAVIGATE else "goal" | Assignment / annotation | Updates action_id from step.action_id if step.kind != StepKind.NAVIGATE else 'goal'. | Evaluated in TaskService._check; state changes may affect later calls. | action_id |
| 282 | action = next((a for a in context.actions if a.domain == domain and a.action_id == action_id), None) | Assignment / annotation | Updates action from next((a for a in context.actions if a.domain == domain and a.action_id == action_id), None). | Evaluated in TaskService._check; state changes may affect later calls. | action |
| 283 | if action is None: | Conditional | Checks action is None. | Only the matching branch executes in TaskService._check. | Branch body |
| 284 | if step.kind == StepKind.NAVIGATE or context.capabilities.get(domain if domain != "motion" else "motions") in ("unsupported", "integration_pending"): | Conditional | Checks step.kind == StepKind.NAVIGATE or context.capabilities.get(domain if domain != 'motion' else 'motions') in ('unsupported', 'integration_pending'). | Only the matching branch executes in TaskService._check. | Branch body |
| 285 | return AiReason.UNSUPPORTED_CAPABILITY, f"{context.name} offers no {domain} {'goals' if domain == 'navigation' else 'actions'} to the dashboard" | Return | Exits with (AiReason.UNSUPPORTED_CAPABILITY, f'{context.name} offers no {domain} {('goals' if domain == 'navigation' else 'actions')} to the dashboard'). | Control and any result return to the caller. | Caller |
| 286 | return AiReason.INVALID_PLAN, f"'{action_id}' is not an action of {context.name}'s {domain} catalog" | Return | Exits with (AiReason.INVALID_PLAN, f"'{action_id}' is not an action of {context.name}'s {domain} catalog"). | Control and any result return to the caller. | Caller |
| 287 | if action.protected: | Conditional | Checks action.protected. | Only the matching branch executes in TaskService._check. | Branch body |
| 288 | return AiReason.ACTION_PROTECTED, f"{action.label} is protected ({action.hazard or 'hazardous'}): never planned automatically" | Return | Exits with (AiReason.ACTION_PROTECTED, f'{action.label} is protected ({action.hazard or 'hazardous'}): never planned automatically'). | Control and any result return to the caller. | Caller |
| 289 | if mode == MotionMode.SIMULATE and mode not in action.modes and step.kind != StepKind.NAVIGATE and not context.simulation_available: | Conditional | Checks mode == MotionMode.SIMULATE and mode not in action.modes and (step.kind != StepKind.NAVIGATE) and (not context.simulation_available). | Only the matching branch executes in TaskService._check. | Branch body |
| 290 | return AiReason.RUNTIME_UNAVAILABLE, f"Simulation is unavailable on {context.name}'s motion path: {context.simulation_detail}" | Return | Exits with (AiReason.RUNTIME_UNAVAILABLE, f"Simulation is unavailable on {context.name}'s motion path: {context.simulation_detail}"). | Control and any result return to the caller. | Caller |
| 291 | if mode not in action.modes: | Conditional | Checks mode not in action.modes. | Only the matching branch executes in TaskService._check. | Branch body |
| 292 | return AiReason.MODE_NOT_OFFERED, f"{action.label} is not offered as {mode.value} (offered: {', '.join(m.value for m in action.modes) or 'none'})" | Return | Exits with (AiReason.MODE_NOT_OFFERED, f'{action.label} is not offered as {mode.value} (offered: {', '.join((m.value for m in action.modes)) or 'none'})'). | Control and any result return to the caller. | Caller |
| 293 | # Another robot selected is not a runtime problem: the task waits for its robot (robot_switched at run). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 294 | if not context.software_commands_allowed and context.software_commands_code != ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH.value: | Conditional | Checks not context.software_commands_allowed and context.software_commands_code != ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH.value. | Only the matching branch executes in TaskService._check. | Branch body |
| 295 | return AiReason.RUNTIME_UNAVAILABLE, context.software_commands_reason or "The command policy refuses software commands now" | Return | Exits with (AiReason.RUNTIME_UNAVAILABLE, context.software_commands_reason or 'The command policy refuses software commands now'). | Control and any result return to the caller. | Caller |
| 296 | return None, action.label | Return | Exits with (None, action.label). | Control and any result return to the caller. | Caller |
| 297 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 298 | # ---- running ------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 299 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 300 | def _advance(self, task: Task, context: AiContext) -&gt; Task: | Function definition | Binds _advance with arguments self, task: Task, context: AiContext . | Defines the callable during module or class initialization; body runs on invocation. | _advance |
| 301 | steps = list(task.steps) | Assignment / annotation | Updates steps from list(task.steps). | Evaluated in TaskService._advance; state changes may affect later calls. | steps |
| 302 | for i, step in enumerate(steps): | Iteration | Binds (i, step) for members of enumerate(steps). | Repeats the enclosed operations in TaskService._advance. | Loop body |
| 303 | if step.status in (StepStatus.DONE, StepStatus.SKIPPED): | Conditional | Checks step.status in (StepStatus.DONE, StepStatus.SKIPPED). | Only the matching branch executes in TaskService._advance. | Branch body |
| 304 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in TaskService._advance; effects depend on adjacent lines. | Enclosing construct |
| 305 | if step.status == StepStatus.RUNNING: | Conditional | Checks step.status == StepStatus.RUNNING. | Only the matching branch executes in TaskService._advance. | Branch body |
| 306 | steps[i] = step = self._refresh(task.robot_id, step) | Assignment / annotation | Updates steps[i], step from self._refresh(task.robot_id, step). | Evaluated in TaskService._advance; state changes may affect later calls. | steps[i], step |
| 307 | if step.status == StepStatus.RUNNING: | Conditional | Checks step.status == StepStatus.RUNNING. | Only the matching branch executes in TaskService._advance. | Branch body |
| 308 | return self._with(task, steps, TaskStatus.RUNNING, i, None, f"Step {i + 1} in progress on the robot's path") | Return | Exits with self._with(task, steps, TaskStatus.RUNNING, i, None, f"Step {i + 1} in progress on the robot's path"). | Control and any result return to the caller. | Caller |
| 309 | if step.status == StepStatus.FAILED: | Conditional | Checks step.status == StepStatus.FAILED. | Only the matching branch executes in TaskService._advance. | Branch body |
| 310 | return self._failed(task, steps, i) | Return | Exits with self._failed(task, steps, i). | Control and any result return to the caller. | Caller |
| 311 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in TaskService._advance; effects depend on adjacent lines. | Enclosing construct |
| 312 | outcome = self._execute(task, step, context) | Assignment / annotation | Updates outcome from self._execute(task, step, context). | Evaluated in TaskService._advance; state changes may affect later calls. | outcome |
| 313 | if outcome is None:  # the guard refused because another robot is active: wait, nothing dispatched | Conditional | Checks outcome is None. | Only the matching branch executes in TaskService._advance. | Branch body |
| 314 | return self._with(task, steps, TaskStatus.WAITING, i, AiReason.ROBOT_SWITCHED, | Return | Exits with self._with(task, steps, TaskStatus.WAITING, i, AiReason.ROBOT_SWITCHED, f'{context.name} is not the active robot; select it and run again (nothi…. | Control and any result return to the caller. | Caller |
| 315 | f"{context.name} is not the active robot; select it and run again (nothing was sent)") | Statement / continuation | Contributes f"{context.name} is not the active robot; select it and run again (nothing was sent)") to the surrounding expression, declaration or configuration. | Interpreted in TaskService._advance; effects depend on adjacent lines. | Enclosing construct |
| 316 | steps[i] = step = outcome | Assignment / annotation | Updates steps[i], step from outcome. | Evaluated in TaskService._advance; state changes may affect later calls. | steps[i], step |
| 317 | if step.status == StepStatus.FAILED: | Conditional | Checks step.status == StepStatus.FAILED. | Only the matching branch executes in TaskService._advance. | Branch body |
| 318 | return self._failed(task, steps, i) | Return | Exits with self._failed(task, steps, i). | Control and any result return to the caller. | Caller |
| 319 | if step.status == StepStatus.RUNNING: | Conditional | Checks step.status == StepStatus.RUNNING. | Only the matching branch executes in TaskService._advance. | Branch body |
| 320 | return self._with(task, steps, TaskStatus.RUNNING, i, None, f"Step {i + 1} in progress on the robot's path") | Return | Exits with self._with(task, steps, TaskStatus.RUNNING, i, None, f"Step {i + 1} in progress on the robot's path"). | Control and any result return to the caller. | Caller |
| 321 | if step.status == StepStatus.VALID:  # a wait whose condition does not hold yet | Conditional | Checks step.status == StepStatus.VALID. | Only the matching branch executes in TaskService._advance. | Branch body |
| 322 | return self._with(task, steps, TaskStatus.WAITING, i, None, step.detail) | Return | Exits with self._with(task, steps, TaskStatus.WAITING, i, None, step.detail). | Control and any result return to the caller. | Caller |
| 323 | return self._with(task, steps, TaskStatus.COMPLETED, None, None, "Every step done") | Return | Exits with self._with(task, steps, TaskStatus.COMPLETED, None, None, 'Every step done'). | Control and any result return to the caller. | Caller |
| 324 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 325 | def _execute(self, task: Task, step: PlanStep, context: AiContext) -&gt; Optional[PlanStep]: | Function definition | Binds _execute with arguments self, task: Task, step: PlanStep, context: AiContext . | Defines the callable during module or class initialization; body runs on invocation. | _execute |
| 326 | rid = task.robot_id | Assignment / annotation | Updates rid from task.robot_id. | Evaluated in TaskService._execute; state changes may affect later calls. | rid |
| 327 | if step.kind == StepKind.INSPECT_STATE: | Conditional | Checks step.kind == StepKind.INSPECT_STATE. | Only the matching branch executes in TaskService._execute. | Branch body |
| 328 | section = next(s for s in context.sections if s.key == step.target) | Assignment / annotation | Updates section from next((s for s in context.sections if s.key == step.target)). | Evaluated in TaskService._execute; state changes may affect later calls. | section |
| 329 | if section.state in SECTION_STALE_STATES: | Conditional | Checks section.state in SECTION_STALE_STATES. | Only the matching branch executes in TaskService._execute. | Branch body |
| 330 | return step.model_copy(update={"status": StepStatus.FAILED, "reason": AiReason.STALE_CONTEXT, | Return | Exits with step.model_copy(update={'status': StepStatus.FAILED, 'reason': AiReason.STALE_CONTEXT, 'detail': f'{section.key}: {section.state.lower()} ({sect…. | Control and any result return to the caller. | Caller |
| 331 | "detail": f"{section.key}: {section.state.lower()} ({section.detail}); not acting on it"}) | Function or method call | Applies section.state.lower to the configured arguments. | Runs when TaskService._execute reaches the expression. | section.state.lower |
| 332 | return step.model_copy(update={"status": StepStatus.DONE, "detail": f"{section.key}: {section.state} ({section.detail})"}) | Return | Exits with step.model_copy(update={'status': StepStatus.DONE, 'detail': f'{section.key}: {section.state} ({section.detail})'}). | Control and any result return to the caller. | Caller |
| 333 | if step.kind == StepKind.REPORT: | Conditional | Checks step.kind == StepKind.REPORT. | Only the matching branch executes in TaskService._execute. | Branch body |
| 334 | done = sum(1 for s in task.steps if s.status == StepStatus.DONE) | Assignment / annotation | Updates done from sum((1 for s in task.steps if s.status == StepStatus.DONE)). | Evaluated in TaskService._execute; state changes may affect later calls. | done |
| 335 | return step.model_copy(update={"status": StepStatus.DONE, "detail": f"{step.description} ({done} step(s) done)".strip()}) | Return | Exits with step.model_copy(update={'status': StepStatus.DONE, 'detail': f'{step.description} ({done} step(s) done)'.strip()}). | Control and any result return to the caller. | Caller |
| 336 | if step.kind == StepKind.WAIT: | Conditional | Checks step.kind == StepKind.WAIT. | Only the matching branch executes in TaskService._execute. | Branch body |
| 337 | active = self._motions.status(rid).active if any(a.domain == "motion" for a in context.actions) else None | Assignment / annotation | Updates active from self._motions.status(rid).active if any((a.domain == 'motion' for a in context.actions)) else None. | Evaluated in TaskService._execute; state changes may affect later calls. | active |
| 338 | if active is not None: | Conditional | Checks active is not None. | Only the matching branch executes in TaskService._execute. | Branch body |
| 339 | return step.model_copy(update={"status": StepStatus.VALID, "detail": f"Waiting: {active.label} is still {active.state.value}"}) | Return | Exits with step.model_copy(update={'status': StepStatus.VALID, 'detail': f'Waiting: {active.label} is still {active.state.value}'}). | Control and any result return to the caller. | Caller |
| 340 | return step.model_copy(update={"status": StepStatus.DONE, "detail": "No motion active"}) | Return | Exits with step.model_copy(update={'status': StepStatus.DONE, 'detail': 'No motion active'}). | Control and any result return to the caller. | Caller |
| 341 | request_id = f"{task.task_id}-s{step.index + 1}" | Assignment / annotation | Updates request_id from f'{task.task_id}-s{step.index + 1}'. | Evaluated in TaskService._execute; state changes may affect later calls. | request_id |
| 342 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in TaskService._execute; effects depend on adjacent lines. | Enclosing construct |
| 343 | if step.kind == StepKind.MOTION: | Conditional | Checks step.kind == StepKind.MOTION. | Only the matching branch executes in TaskService._execute. | Branch body |
| 344 | record = self._motions.request(rid, step.action_id, MotionRequestBody(mode=task.mode, request_id=request_id)) | Assignment / annotation | Updates record from self._motions.request(rid, step.action_id, MotionRequestBody(mode=task.mode, request_id=request_id)). | Evaluated in TaskService._execute; state changes may affect later calls. | record |
| 345 | served, state, message = record.robot_id, record.state.value, record.message | Assignment / annotation | Updates (served, state, message) from (record.robot_id, record.state.value, record.message). | Evaluated in TaskService._execute; state changes may affect later calls. | (served, state, message) |
| 346 | elif step.kind == StepKind.MANIPULATION: | Conditional | Checks step.kind == StepKind.MANIPULATION. | Only the matching branch executes in TaskService._execute. | Branch body |
| 347 | record = self._manipulation.request(rid, ManipulationRequest(action_id=step.action_id, mode=task.mode, closure=step.closure, | Assignment / annotation | Updates record from self._manipulation.request(rid, ManipulationRequest(action_id=step.action_id, mode=task.mode, closure=step.closure, request_id=request_id)). | Evaluated in TaskService._execute; state changes may affect later calls. | record |
| 348 | request_id=request_id)) | Statement / continuation | Contributes request_id=request_id)) to the surrounding expression, declaration or configuration. | Interpreted in TaskService._execute; effects depend on adjacent lines. | Enclosing construct |
| 349 | served, state, message = record.robot_id, record.state.value, record.message | Assignment / annotation | Updates (served, state, message) from (record.robot_id, record.state.value, record.message). | Evaluated in TaskService._execute; state changes may affect later calls. | (served, state, message) |
| 350 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in TaskService._execute; effects depend on adjacent lines. | Enclosing construct |
| 351 | goal = self._navigation.goal(rid, NavigationGoalRequest(pose=step.pose, mode=task.mode, request_id=request_id)) | Assignment / annotation | Updates goal from self._navigation.goal(rid, NavigationGoalRequest(pose=step.pose, mode=task.mode, request_id=request_id)). | Evaluated in TaskService._execute; state changes may affect later calls. | goal |
| 352 | served, state, message = goal.robot_id, goal.state.value, goal.detail | Assignment / annotation | Updates (served, state, message) from (goal.robot_id, goal.state.value, goal.detail). | Evaluated in TaskService._execute; state changes may affect later calls. | (served, state, message) |
| 353 | except ApiProblem as problem: | Statement / continuation | Contributes except ApiProblem as problem: to the surrounding expression, declaration or configuration. | Interpreted in TaskService._execute; effects depend on adjacent lines. | Enclosing construct |
| 354 | reason = _reason_of(problem) | Assignment / annotation | Updates reason from _reason_of(problem). | Evaluated in TaskService._execute; state changes may affect later calls. | reason |
| 355 | if reason == AiReason.ROBOT_SWITCHED: | Conditional | Checks reason == AiReason.ROBOT_SWITCHED. | Only the matching branch executes in TaskService._execute. | Branch body |
| 356 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 357 | return step.model_copy(update={"status": StepStatus.FAILED, "reason": reason, "detail": problem.message}) | Return | Exits with step.model_copy(update={'status': StepStatus.FAILED, 'reason': reason, 'detail': problem.message}). | Control and any result return to the caller. | Caller |
| 358 | if served != rid:  # the services refuse this already; never record a foreign result | Conditional | Checks served != rid. | Only the matching branch executes in TaskService._execute. | Branch body |
| 359 | return step.model_copy(update={"status": StepStatus.FAILED, "reason": AiReason.REQUEST_FAILED, "detail": f"result of {served} refused"}) | Return | Exits with step.model_copy(update={'status': StepStatus.FAILED, 'reason': AiReason.REQUEST_FAILED, 'detail': f'result of {served} refused'}). | Control and any result return to the caller. | Caller |
| 360 | return self._settle(step.model_copy(update={"request_id": request_id, "request_state": state}), message) | Return | Exits with self._settle(step.model_copy(update={'request_id': request_id, 'request_state': state}), message). | Control and any result return to the caller. | Caller |
| 361 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 362 | def _refresh(self, rid: str, step: PlanStep) -&gt; PlanStep: | Function definition | Binds _refresh with arguments self, rid: str, step: PlanStep . | Defines the callable during module or class initialization; body runs on invocation. | _refresh |
| 363 | """A dispatched step's request state, read from the robot's own path (observation only).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 364 | state = step.request_state | Assignment / annotation | Updates state from step.request_state. | Evaluated in TaskService._refresh; state changes may affect later calls. | state |
| 365 | if step.kind in (StepKind.MOTION, StepKind.MANIPULATION): | Conditional | Checks step.kind in (StepKind.MOTION, StepKind.MANIPULATION). | Only the matching branch executes in TaskService._refresh. | Branch body |
| 366 | record = self._scope.motions(rid, allow_active=True).get(step.request_id) | Assignment / annotation | Updates record from self._scope.motions(rid, allow_active=True).get(step.request_id). | Evaluated in TaskService._refresh; state changes may affect later calls. | record |
| 367 | state = record.state.value if record is not None else state | Assignment / annotation | Updates state from record.state.value if record is not None else state. | Evaluated in TaskService._refresh; state changes may affect later calls. | state |
| 368 | elif step.kind == StepKind.NAVIGATE: | Conditional | Checks step.kind == StepKind.NAVIGATE. | Only the matching branch executes in TaskService._refresh. | Branch body |
| 369 | goal = self._navigation.snapshot(rid).goal | Assignment / annotation | Updates goal from self._navigation.snapshot(rid).goal. | Evaluated in TaskService._refresh; state changes may affect later calls. | goal |
| 370 | state = goal.state.value if goal is not None and goal.request_id == step.request_id else state | Assignment / annotation | Updates state from goal.state.value if goal is not None and goal.request_id == step.request_id else state. | Evaluated in TaskService._refresh; state changes may affect later calls. | state |
| 371 | return self._settle(step.model_copy(update={"request_state": state})) | Return | Exits with self._settle(step.model_copy(update={'request_state': state})). | Control and any result return to the caller. | Caller |
| 372 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 373 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in TaskService; effects depend on adjacent lines. | Enclosing construct |
| 374 | def _settle(step: PlanStep, message: str = "") -&gt; PlanStep: | Function definition | Binds _settle with arguments step: PlanStep, message: str='' . | Defines the callable during module or class initialization; body runs on invocation. | _settle |
| 375 | detail = f"{step.description}: {step.request_state}" + (f" ({message})" if message else "") | Assignment / annotation | Updates detail from f'{step.description}: {step.request_state}' + (f' ({message})' if message else ''). | Evaluated in TaskService._settle; state changes may affect later calls. | detail |
| 376 | if step.request_state in STEP_DONE_STATES: | Conditional | Checks step.request_state in STEP_DONE_STATES. | Only the matching branch executes in TaskService._settle. | Branch body |
| 377 | return step.model_copy(update={"status": StepStatus.DONE, "detail": detail}) | Return | Exits with step.model_copy(update={'status': StepStatus.DONE, 'detail': detail}). | Control and any result return to the caller. | Caller |
| 378 | if step.request_state in STEP_FAILED_STATES: | Conditional | Checks step.request_state in STEP_FAILED_STATES. | Only the matching branch executes in TaskService._settle. | Branch body |
| 379 | return step.model_copy(update={"status": StepStatus.FAILED, "reason": AiReason.REQUEST_FAILED, "detail": detail}) | Return | Exits with step.model_copy(update={'status': StepStatus.FAILED, 'reason': AiReason.REQUEST_FAILED, 'detail': detail}). | Control and any result return to the caller. | Caller |
| 380 | return step.model_copy(update={"status": StepStatus.RUNNING, "detail": detail}) | Return | Exits with step.model_copy(update={'status': StepStatus.RUNNING, 'detail': detail}). | Control and any result return to the caller. | Caller |
| 381 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 382 | def _failed(self, task: Task, steps: list[PlanStep], i: int) -&gt; Task: | Function definition | Binds _failed with arguments self, task: Task, steps: list[PlanStep], i: int . | Defines the callable during module or class initialization; body runs on invocation. | _failed |
| 383 | steps = [s.model_copy(update={"status": StepStatus.SKIPPED}) if j &gt; i and s.status in (StepStatus.PENDING, StepStatus.VALID) else s | Assignment / annotation | Updates steps from [s.model_copy(update={'status': StepStatus.SKIPPED}) if j &gt; i and s.status in (StepStatus.PENDING, StepStatus.VALID) else s for j, s in enumerate(steps)]. | Evaluated in TaskService._failed; state changes may affect later calls. | steps |
| 384 | for j, s in enumerate(steps)] | Function or method call | Applies enumerate to steps. | Runs when TaskService._failed reaches the expression. | enumerate |
| 385 | return self._with(task, steps, TaskStatus.FAILED, i, steps[i].reason, f"Step {i + 1}: {steps[i].detail}") | Return | Exits with self._with(task, steps, TaskStatus.FAILED, i, steps[i].reason, f'Step {i + 1}: {steps[i].detail}'). | Control and any result return to the caller. | Caller |
| 386 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 387 | def _with(self, task: Task, steps: list[PlanStep], status: TaskStatus, current: Optional[int], reason: Optional[AiReason], detail: str) -&gt; Task: | Function definition | Binds _with with arguments self, task: Task, steps: list[PlanStep], status: TaskStatus, current: Optional[int], reason: Optional[AiReason], detail: str . | Defines the callable during module or class initialization; body runs on invocation. | _with |
| 388 | return task.model_copy(update={"steps": steps, "status": status, "current_step": current, "reason": reason, "detail": detail, | Return | Exits with task.model_copy(update={'steps': steps, 'status': status, 'current_step': current, 'reason': reason, 'detail': detail, 'updated_at': self._now()…. | Control and any result return to the caller. | Caller |
| 389 | "updated_at": self._now()}) | Function or method call | Applies self._now to the configured arguments. | Runs when TaskService._with reaches the expression. | self._now |
| 390 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 391 | def _observe(self, task: Task) -&gt; Task: | Function definition | Binds _observe with arguments self, task: Task . | Defines the callable during module or class initialization; body runs on invocation. | _observe |
| 392 | """A read: a running step's request may have finished (no dispatch; the next run continues).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 393 | if task.status != TaskStatus.RUNNING or task.current_step is None: | Conditional | Checks task.status != TaskStatus.RUNNING or task.current_step is None. | Only the matching branch executes in TaskService._observe. | Branch body |
| 394 | return task | Return | Exits with task. | Control and any result return to the caller. | Caller |
| 395 | steps = list(task.steps) | Assignment / annotation | Updates steps from list(task.steps). | Evaluated in TaskService._observe; state changes may affect later calls. | steps |
| 396 | i = task.current_step | Assignment / annotation | Updates i from task.current_step. | Evaluated in TaskService._observe; state changes may affect later calls. | i |
| 397 | steps[i] = step = self._refresh(task.robot_id, steps[i]) | Assignment / annotation | Updates steps[i], step from self._refresh(task.robot_id, steps[i]). | Evaluated in TaskService._observe; state changes may affect later calls. | steps[i], step |
| 398 | if step.status == StepStatus.RUNNING: | Conditional | Checks step.status == StepStatus.RUNNING. | Only the matching branch executes in TaskService._observe. | Branch body |
| 399 | return task | Return | Exits with task. | Control and any result return to the caller. | Caller |
| 400 | if step.status == StepStatus.FAILED: | Conditional | Checks step.status == StepStatus.FAILED. | Only the matching branch executes in TaskService._observe. | Branch body |
| 401 | updated = self._failed(task, steps, i) | Assignment / annotation | Updates updated from self._failed(task, steps, i). | Evaluated in TaskService._observe; state changes may affect later calls. | updated |
| 402 | elif all(s.status in (StepStatus.DONE, StepStatus.SKIPPED) for s in steps): | Conditional | Checks all((s.status in (StepStatus.DONE, StepStatus.SKIPPED) for s in steps)). | Only the matching branch executes in TaskService._observe. | Branch body |
| 403 | updated = self._with(task, steps, TaskStatus.COMPLETED, None, None, "Every step done") | Assignment / annotation | Updates updated from self._with(task, steps, TaskStatus.COMPLETED, None, None, 'Every step done'). | Evaluated in TaskService._observe; state changes may affect later calls. | updated |
| 404 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in TaskService._observe; effects depend on adjacent lines. | Enclosing construct |
| 405 | updated = self._with(task, steps, TaskStatus.WAITING, i, None, f"Step {i + 1} finished; run to continue") | Assignment / annotation | Updates updated from self._with(task, steps, TaskStatus.WAITING, i, None, f'Step {i + 1} finished; run to continue'). | Evaluated in TaskService._observe; state changes may affect later calls. | updated |
| 406 | return self._store(updated) | Return | Exits with self._store(updated). | Control and any result return to the caller. | Caller |
| 407 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 408 | # ---- store -------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 409 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 410 | def _store(self, task: Task) -&gt; Task: | Function definition | Binds _store with arguments self, task: Task . | Defines the callable during module or class initialization; body runs on invocation. | _store |
| 411 | task = Task.model_validate(task.model_dump())  # every stored task passes the model's truth rules | Assignment / annotation | Updates task from Task.model_validate(task.model_dump()). | Evaluated in TaskService._store; state changes may affect later calls. | task |
| 412 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 413 | tasks = self._tasks.setdefault(task.robot_id, OrderedDict()) | Assignment / annotation | Updates tasks from self._tasks.setdefault(task.robot_id, OrderedDict()). | Evaluated in TaskService._store; state changes may affect later calls. | tasks |
| 414 | tasks[task.task_id] = task | Assignment / annotation | Updates tasks[task.task_id] from task. | Evaluated in TaskService._store; state changes may affect later calls. | tasks[task.task_id] |
| 415 | while len(tasks) &gt; HISTORY: | Conditional loop | Repeats while len(tasks) &gt; HISTORY is true. | Runs until the guard changes or control exits. | Loop body |
| 416 | tasks.popitem(last=False) | Function or method call | Applies tasks.popitem to the configured arguments. | Runs when TaskService._store reaches the expression. | tasks.popitem |
| 417 | return task | Return | Exits with task. | Control and any result return to the caller. | Caller |
| 418 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 419 | def _find(self, rid: str, task_id: str) -&gt; Task: | Function definition | Binds _find with arguments self, rid: str, task_id: str . | Defines the callable during module or class initialization; body runs on invocation. | _find |
| 420 | task = self._tasks.get(rid, {}).get(task_id) | Assignment / annotation | Updates task from self._tasks.get(rid, {}).get(task_id). | Evaluated in TaskService._find; state changes may affect later calls. | task |
| 421 | if task is None:  # a task of another robot is not this robot's: never found through it | Conditional | Checks task is None. | Only the matching branch executes in TaskService._find. | Branch body |
| 422 | raise ApiProblem(ErrorCode.NOT_FOUND, f"No task {task_id} for {rid}", robot_id=rid, details={"task_id": task_id}) | Exception | Raises ApiProblem(ErrorCode.NOT_FOUND, f'No task {task_id} for {rid}', robot_id=rid, details={'task_id': task_id}). | Unwinds until a compatible handler catches it. | Exception handlers |
| 423 | return task | Return | Exits with task. | Control and any result return to the caller. | Caller |
| 424 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 425 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in TaskService; effects depend on adjacent lines. | Enclosing construct |
| 426 | def _conflict(task: Task, message: str) -&gt; ApiProblem: | Function definition | Binds _conflict with arguments task: Task, message: str . | Defines the callable during module or class initialization; body runs on invocation. | _conflict |
| 427 | return ApiProblem(ErrorCode.COMMAND_DISABLED, message, robot_id=task.robot_id, | Return | Exits with ApiProblem(ErrorCode.COMMAND_DISABLED, message, robot_id=task.robot_id, details={'reason': AiReason.TASK_CONFLICT.value, 'task_id': task.task_id…. | Control and any result return to the caller. | Caller |
| 428 | details={"reason": AiReason.TASK_CONFLICT.value, "task_id": task.task_id, "status": task.status.value}) | Statement / continuation | Contributes details={"reason": AiReason.TASK_CONFLICT.value, "task_id": task.task_id, "status": task.status.value}) to the surrounding expression, declaration or configuration. | Interpreted in TaskService._conflict; effects depend on adjacent lines. | Enclosing construct |

<a id="f-6c8306be2be8bc"></a>

#### 10.365 Booster_T2/dashboard/backend/app/services/telemetry_hub.py

- Package and format — · python · dashboard Python service. 156 lines.
- Role Single background loop that produces snapshots for all WebSocket clients..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](part_002.md#f-a4a34ea45a117d).
- Referenced by [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/tests/test_api.py](part_045.md#f-c341c5e24800af).
- Definitions EventMonitor L32, TelemetryHub L81, __init__ L35, _changed L39, observe L44, __init__ L82, set_rate L103, rate_hz L108, start L111, stop L114, tick L120, _run L140, subscribe L148, unsubscribe L155, note L45.

**Original source with line numbers**

```python
    1  """Single background loop that produces snapshots for all WebSocket clients.
    2  
    3  One snapshot is built per tick regardless of the number of clients. Each
    4  subscriber gets a size-1 queue holding only the newest snapshot, so a slow
    5  client never builds up a backlog of old data.
    6  
    7  Dual-robot mock mode: every hosted robot's snapshot is built each tick (its
    8  transitions logged under its own robot), and the one streamed is the selected
    9  robot's when it has a telemetry path here, else the owner's (the browser then
   10  hides it as another robot's data).
   11  """
   12  
   13  from __future__ import annotations
   14  
   15  import asyncio
   16  import contextlib
   17  import logging
   18  from typing import Callable, Optional
   19  
   20  from app.models.status import DashboardSnapshot, Severity
   21  from app.robots.paths import TelemetryPath, TeleopPath
   22  from app.services.log_service import LogService
   23  
   24  logger = logging.getLogger(__name__)
   25  
   26  
   27  # Transition key / subsystem -> log category (Stage 30).
   28  _CATEGORY = {"ros": "connection", "robot_link": "connection", "application": "runtime", "execution": "safety", "fall": "safety",
   29               "robot_mode": "health", "teleop": "teleop"}
   30  
   31  
   32  class EventMonitor:
   33      """Turns state transitions in successive snapshots into log entries."""
   34  
   35      def __init__(self, logs: LogService) -> None:
   36          self._logs = logs
   37          self._previous: dict[str, str] = {}
   38  
   39      def _changed(self, key: str, value: str) -> Optional[str]:
   40          old = self._previous.get(key)
   41          self._previous[key] = value
   42          return old if old != value else None
   43  
   44      def observe(self, snap: DashboardSnapshot) -> None:
   45          def note(key: str, value: str, subsystem: str, label: str, healthy: set[str]) -> None:
   46              """Log a transition: INFO when entering a healthy value, else WARN (never ERROR: a state, not a fault)."""
   47              category = _CATEGORY.get(key, _CATEGORY.get(subsystem))
   48              if key not in self._previous:
   49                  self._previous[key] = value
   50                  self._logs.add(Severity.INFO, subsystem, f"{label}: {value}", robot_id=snap.robot_id, category=category,
   51                                 code="state_transition", execution_mode=snap.source.value, details={"to": value})
   52                  return
   53              old = self._changed(key, value)
   54              if old is not None:
   55                  severity = Severity.INFO if value in healthy else Severity.WARN
   56                  self._logs.add(severity, subsystem, f"{label}: {old} -> {value}", robot_id=snap.robot_id, category=category,
   57                                 code="state_transition", execution_mode=snap.source.value, details={"from": old, "to": value})
   58  
   59          note("backend_ros", snap.connections.backend_ros.state.value, "ros",
   60               "Backend<->ROS link", {"CONNECTED", "MOCK"})
   61          note("app_state", snap.robot.application_state.value, "application",
   62               "Application state", {"STARTUP", "IDLE", "READY", "ACTIVE", "PAUSED"})
   63          # Entering EXECUTING is deliberately a warning-level event.
   64          note("execution", snap.robot.execution.value, "execution",
   65               "Execution state", {"DRY_RUN", "EXEC_REQUESTED"})
   66          note("robot_link", snap.robot_state.link.state.value, "robot", "Robot link",
   67               {"CONNECTED", "MOCK"})
   68          note("fall", snap.robot_state.fall_state or "NO_DATA", "robot", "Fall state",
   69               {"IS_READY", "NO_DATA"})
   70          note("robot_mode", snap.robot_state.mode or "NO_DATA", "robot", "Robot mode",
   71               {"DAMPING", "PREPARE", "WALKING", "CUSTOM", "SOCCER", "NO_DATA"})
   72          note("teleop", snap.teleop.state.value, "teleop", "Teleop state",
   73               {"IDLE", "DRY_RUN", "ACTIVE", "STOP_REQUIRED"})
   74          for topic, fresh in (("bridge status", snap.bridge.freshness), ("teleop status", snap.teleop.freshness)):
   75              if not fresh.received and fresh.stale_after_ms == 0:
   76                  continue  # no such stream for this robot (e.g. the R1 has no bridge)
   77              value = "NO_DATA" if not fresh.received else ("STALE" if fresh.stale else "FRESH")
   78              note(f"topic:{topic}", value, "ros", f"Topic {topic}", {"FRESH"})
   79  
   80  
   81  class TelemetryHub:
   82      def __init__(
   83          self,
   84          status: TelemetryPath,
   85          teleop: Optional[TeleopPath],
   86          logs: LogService,
   87          rate_hz: float,
   88          others: Optional[Callable[[], list[TelemetryPath]]] = None,
   89          active: Optional[Callable[[], str]] = None,
   90      ) -> None:
   91          self._status = status
   92          self._teleop = teleop
   93          self._logs = logs
   94          # Other hosted robots' telemetry (dual-robot mock mode) and the selected robot.
   95          self._others = others or (lambda: [])
   96          self._active = active
   97          self._monitors: dict[str, EventMonitor] = {}
   98          self._period = 1.0 / rate_hz
   99          self._subscribers: set[asyncio.Queue[DashboardSnapshot]] = set()
  100          self._task: Optional[asyncio.Task[None]] = None
  101          self.latest: Optional[DashboardSnapshot] = None
  102  
  103      def set_rate(self, rate_hz: float) -> None:
  104          """Snapshot rate, applied from the next tick (Stage 31 live configuration; 0.5..20 Hz validated before)."""
  105          self._period = 1.0 / rate_hz
  106  
  107      @property
  108      def rate_hz(self) -> float:
  109          return 1.0 / self._period
  110  
  111      async def start(self) -> None:
  112          self._task = asyncio.create_task(self._run(), name="telemetry-hub")
  113  
  114      async def stop(self) -> None:
  115          if self._task is not None:
  116              self._task.cancel()
  117              with contextlib.suppress(asyncio.CancelledError):
  118                  await self._task
  119  
  120      def tick(self) -> DashboardSnapshot:
  121          if self._teleop is not None:
  122              self._teleop.enforce_deadman_lease()
  123          snaps = [self._status.snapshot()]
  124          for path in self._others():
  125              try:
  126                  snaps.append(path.snapshot())
  127              except Exception:  # noqa: BLE001 - one robot's failing feed never stalls another's
  128                  logger.exception("Telemetry snapshot of %s failed", getattr(path, "robot_id", "?"))
  129          for each in snaps:
  130              self._monitors.setdefault(each.robot_id, EventMonitor(self._logs)).observe(each)
  131          selected = self._active() if self._active is not None else None
  132          snap = next((s for s in snaps if s.robot_id == selected), snaps[0])
  133          self.latest = snap
  134          for queue in self._subscribers:
  135              if queue.full():
  136                  queue.get_nowait()
  137              queue.put_nowait(snap)
  138          return snap
  139  
  140      async def _run(self) -> None:
  141          while True:
  142              try:
  143                  self.tick()
  144              except Exception:  # noqa: BLE001 - keep the loop alive
  145                  logger.exception("Telemetry tick failed")
  146              await asyncio.sleep(self._period)
  147  
  148      def subscribe(self) -> asyncio.Queue[DashboardSnapshot]:
  149          queue: asyncio.Queue[DashboardSnapshot] = asyncio.Queue(maxsize=1)
  150          if self.latest is not None:
  151              queue.put_nowait(self.latest)
  152          self._subscribers.add(queue)
  153          return queue
  154  
  155      def unsubscribe(self, queue: asyncio.Queue[DashboardSnapshot]) -> None:
  156          self._subscribers.discard(queue)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Single background loop that produces snapshots for all WebSocket clients. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | One snapshot is built per tick regardless of the number of clients. Each | Statement / continuation | Contributes One snapshot is built per tick regardless of the number of clients. Each to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | subscriber gets a size-1 queue holding only the newest snapshot, so a slow | Statement / continuation | Contributes subscriber gets a size-1 queue holding only the newest snapshot, so a slow to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | client never builds up a backlog of old data. | Statement / continuation | Contributes client never builds up a backlog of old data. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | Dual-robot mock mode: every hosted robot's snapshot is built each tick (its | Statement / continuation | Contributes Dual-robot mock mode: every hosted robot's snapshot is built each tick (its to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | transitions logged under its own robot), and the one streamed is the selected | Statement / continuation | Contributes transitions logged under its own robot), and the one streamed is the selected to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | robot's when it has a telemetry path here, else the owner's (the browser then | Statement / continuation | Contributes robot's when it has a telemetry path here, else the owner's (the browser then to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | hides it as another robot's data). | Statement / continuation | Contributes hides it as another robot's data). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | import asyncio | Python import | import asyncio | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | import contextlib | Python import | import contextlib | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | import logging | Python import | import logging | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from typing import Callable, Optional | Python import | from typing import Callable, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | from app.models.status import DashboardSnapshot, Severity | Python import | from app.models.status import DashboardSnapshot, Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.robots.paths import TelemetryPath, TeleopPath | Python import | from app.robots.paths import TelemetryPath, TeleopPath | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | logger = logging.getLogger(__name__) | Assignment / annotation | Updates logger from logging.getLogger(__name__). | Evaluated in module / file scope; state changes may affect later calls. | logger |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | # Transition key / subsystem -&gt; log category (Stage 30). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 28 | _CATEGORY = {"ros": "connection", "robot_link": "connection", "application": "runtime", "execution": "safety", "fall": "safety", | Assignment / annotation | Updates _CATEGORY from {'ros': 'connection', 'robot_link': 'connection', 'application': 'runtime', 'execution': 'safety', 'fall': 'safety', 'robot_mode': 'health', 'teleop': 'teleop'}. | Evaluated in module / file scope; state changes may affect later calls. | _CATEGORY |
| 29 | "robot_mode": "health", "teleop": "teleop"} | Statement / continuation | Contributes "robot_mode": "health", "teleop": "teleop"} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | class EventMonitor: | Class definition | Binds EventMonitor with bases object. | Class body is evaluated when the definition is reached. | EventMonitor |
| 33 | """Turns state transitions in successive snapshots into log entries.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | def __init__(self, logs: LogService) -&gt; None: | Function definition | Binds __init__ with arguments self, logs: LogService . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 36 | self._logs = logs | Assignment / annotation | Updates self._logs from logs. | Evaluated in EventMonitor.__init__; state changes may affect later calls. | self._logs |
| 37 | self._previous: dict[str, str] = {} | Assignment / annotation | Updates self._previous from {}. | Evaluated in EventMonitor.__init__; state changes may affect later calls. | self._previous |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | def _changed(self, key: str, value: str) -&gt; Optional[str]: | Function definition | Binds _changed with arguments self, key: str, value: str . | Defines the callable during module or class initialization; body runs on invocation. | _changed |
| 40 | old = self._previous.get(key) | Assignment / annotation | Updates old from self._previous.get(key). | Evaluated in EventMonitor._changed; state changes may affect later calls. | old |
| 41 | self._previous[key] = value | Assignment / annotation | Updates self._previous[key] from value. | Evaluated in EventMonitor._changed; state changes may affect later calls. | self._previous[key] |
| 42 | return old if old != value else None | Return | Exits with old if old != value else None. | Control and any result return to the caller. | Caller |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | def observe(self, snap: DashboardSnapshot) -&gt; None: | Function definition | Binds observe with arguments self, snap: DashboardSnapshot . | Defines the callable during module or class initialization; body runs on invocation. | observe |
| 45 | def note(key: str, value: str, subsystem: str, label: str, healthy: set[str]) -&gt; None: | Function definition | Binds note with arguments key: str, value: str, subsystem: str, label: str, healthy: set[str] . | Defines the callable during module or class initialization; body runs on invocation. | note |
| 46 | """Log a transition: INFO when entering a healthy value, else WARN (never ERROR: a state, not a fault).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 47 | category = _CATEGORY.get(key, _CATEGORY.get(subsystem)) | Assignment / annotation | Updates category from _CATEGORY.get(key, _CATEGORY.get(subsystem)). | Evaluated in EventMonitor.observe.note; state changes may affect later calls. | category |
| 48 | if key not in self._previous: | Conditional | Checks key not in self._previous. | Only the matching branch executes in EventMonitor.observe.note. | Branch body |
| 49 | self._previous[key] = value | Assignment / annotation | Updates self._previous[key] from value. | Evaluated in EventMonitor.observe.note; state changes may affect later calls. | self._previous[key] |
| 50 | self._logs.add(Severity.INFO, subsystem, f"{label}: {value}", robot_id=snap.robot_id, category=category, | Function or method call | Applies self._logs.add to Severity.INFO, subsystem, f'{label}: {value}'. | Runs when EventMonitor.observe.note reaches the expression. | self._logs.add |
| 51 | code="state_transition", execution_mode=snap.source.value, details={"to": value}) | Statement / continuation | Contributes code="state_transition", execution_mode=snap.source.value, details={"to": value}) to the surrounding expression, declaration or configuration. | Interpreted in EventMonitor.observe.note; effects depend on adjacent lines. | Enclosing construct |
| 52 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 53 | old = self._changed(key, value) | Assignment / annotation | Updates old from self._changed(key, value). | Evaluated in EventMonitor.observe.note; state changes may affect later calls. | old |
| 54 | if old is not None: | Conditional | Checks old is not None. | Only the matching branch executes in EventMonitor.observe.note. | Branch body |
| 55 | severity = Severity.INFO if value in healthy else Severity.WARN | Assignment / annotation | Updates severity from Severity.INFO if value in healthy else Severity.WARN. | Evaluated in EventMonitor.observe.note; state changes may affect later calls. | severity |
| 56 | self._logs.add(severity, subsystem, f"{label}: {old} -&gt; {value}", robot_id=snap.robot_id, category=category, | Function or method call | Applies self._logs.add to severity, subsystem, f'{label}: {old} -&gt; {value}'. | Runs when EventMonitor.observe.note reaches the expression. | self._logs.add |
| 57 | code="state_transition", execution_mode=snap.source.value, details={"from": old, "to": value}) | Statement / continuation | Contributes code="state_transition", execution_mode=snap.source.value, details={"from": old, "to": value}) to the surrounding expression, declaration or configuration. | Interpreted in EventMonitor.observe.note; effects depend on adjacent lines. | Enclosing construct |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | note("backend_ros", snap.connections.backend_ros.state.value, "ros", | Function or method call | Applies note to 'backend_ros', snap.connections.backend_ros.state.value, 'ros', 'Backend&lt;-&gt;ROS link', {'CONNECTED', 'MOCK'}. | Runs when EventMonitor.observe reaches the expression. | note |
| 60 | "Backend&lt;-&gt;ROS link", {"CONNECTED", "MOCK"}) | Statement / continuation | Contributes "Backend&lt;-&gt;ROS link", {"CONNECTED", "MOCK"}) to the surrounding expression, declaration or configuration. | Interpreted in EventMonitor.observe; effects depend on adjacent lines. | Enclosing construct |
| 61 | note("app_state", snap.robot.application_state.value, "application", | Function or method call | Applies note to 'app_state', snap.robot.application_state.value, 'application', 'Application state', {'STARTUP', 'IDLE', 'READY', 'ACTIVE', 'PAUSED'}. | Runs when EventMonitor.observe reaches the expression. | note |
| 62 | "Application state", {"STARTUP", "IDLE", "READY", "ACTIVE", "PAUSED"}) | Statement / continuation | Contributes "Application state", {"STARTUP", "IDLE", "READY", "ACTIVE", "PAUSED"}) to the surrounding expression, declaration or configuration. | Interpreted in EventMonitor.observe; effects depend on adjacent lines. | Enclosing construct |
| 63 | # Entering EXECUTING is deliberately a warning-level event. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 64 | note("execution", snap.robot.execution.value, "execution", | Function or method call | Applies note to 'execution', snap.robot.execution.value, 'execution', 'Execution state', {'DRY_RUN', 'EXEC_REQUESTED'}. | Runs when EventMonitor.observe reaches the expression. | note |
| 65 | "Execution state", {"DRY_RUN", "EXEC_REQUESTED"}) | Statement / continuation | Contributes "Execution state", {"DRY_RUN", "EXEC_REQUESTED"}) to the surrounding expression, declaration or configuration. | Interpreted in EventMonitor.observe; effects depend on adjacent lines. | Enclosing construct |
| 66 | note("robot_link", snap.robot_state.link.state.value, "robot", "Robot link", | Function or method call | Applies note to 'robot_link', snap.robot_state.link.state.value, 'robot', 'Robot link', {'CONNECTED', 'MOCK'}. | Runs when EventMonitor.observe reaches the expression. | note |
| 67 | {"CONNECTED", "MOCK"}) | Statement / continuation | Contributes {"CONNECTED", "MOCK"}) to the surrounding expression, declaration or configuration. | Interpreted in EventMonitor.observe; effects depend on adjacent lines. | Enclosing construct |
| 68 | note("fall", snap.robot_state.fall_state or "NO_DATA", "robot", "Fall state", | Function or method call | Applies note to 'fall', snap.robot_state.fall_state or 'NO_DATA', 'robot', 'Fall state', {'IS_READY', 'NO_DATA'}. | Runs when EventMonitor.observe reaches the expression. | note |
| 69 | {"IS_READY", "NO_DATA"}) | Statement / continuation | Contributes {"IS_READY", "NO_DATA"}) to the surrounding expression, declaration or configuration. | Interpreted in EventMonitor.observe; effects depend on adjacent lines. | Enclosing construct |
| 70 | note("robot_mode", snap.robot_state.mode or "NO_DATA", "robot", "Robot mode", | Function or method call | Applies note to 'robot_mode', snap.robot_state.mode or 'NO_DATA', 'robot', 'Robot mode', {'DAMPING', 'PREPARE', 'WALKING', 'CUSTOM', 'SOCCER', 'NO_DATA'}. | Runs when EventMonitor.observe reaches the expression. | note |
| 71 | {"DAMPING", "PREPARE", "WALKING", "CUSTOM", "SOCCER", "NO_DATA"}) | Statement / continuation | Contributes {"DAMPING", "PREPARE", "WALKING", "CUSTOM", "SOCCER", "NO_DATA"}) to the surrounding expression, declaration or configuration. | Interpreted in EventMonitor.observe; effects depend on adjacent lines. | Enclosing construct |
| 72 | note("teleop", snap.teleop.state.value, "teleop", "Teleop state", | Function or method call | Applies note to 'teleop', snap.teleop.state.value, 'teleop', 'Teleop state', {'IDLE', 'DRY_RUN', 'ACTIVE', 'STOP_REQUIRED'}. | Runs when EventMonitor.observe reaches the expression. | note |
| 73 | {"IDLE", "DRY_RUN", "ACTIVE", "STOP_REQUIRED"}) | Statement / continuation | Contributes {"IDLE", "DRY_RUN", "ACTIVE", "STOP_REQUIRED"}) to the surrounding expression, declaration or configuration. | Interpreted in EventMonitor.observe; effects depend on adjacent lines. | Enclosing construct |
| 74 | for topic, fresh in (("bridge status", snap.bridge.freshness), ("teleop status", snap.teleop.freshness)): | Iteration | Binds (topic, fresh) for members of (('bridge status', snap.bridge.freshness), ('teleop status', snap.teleop.freshness)). | Repeats the enclosed operations in EventMonitor.observe. | Loop body |
| 75 | if not fresh.received and fresh.stale_after_ms == 0: | Conditional | Checks not fresh.received and fresh.stale_after_ms == 0. | Only the matching branch executes in EventMonitor.observe. | Branch body |
| 76 | continue  # no such stream for this robot (e.g. the R1 has no bridge) | Statement / continuation | Contributes continue # no such stream for this robot (e.g. the R1 has no bridge) to the surrounding expression, declaration or configuration. | Interpreted in EventMonitor.observe; effects depend on adjacent lines. | Enclosing construct |
| 77 | value = "NO_DATA" if not fresh.received else ("STALE" if fresh.stale else "FRESH") | Assignment / annotation | Updates value from 'NO_DATA' if not fresh.received else 'STALE' if fresh.stale else 'FRESH'. | Evaluated in EventMonitor.observe; state changes may affect later calls. | value |
| 78 | note(f"topic:{topic}", value, "ros", f"Topic {topic}", {"FRESH"}) | Function or method call | Applies note to f'topic:{topic}', value, 'ros', f'Topic {topic}', {'FRESH'}. | Runs when EventMonitor.observe reaches the expression. | note |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | class TelemetryHub: | Class definition | Binds TelemetryHub with bases object. | Class body is evaluated when the definition is reached. | TelemetryHub |
| 82 | def __init__( | Function definition | Binds __init__ with arguments self, status: TelemetryPath, teleop: Optional[TeleopPath], logs: LogService, rate_hz: float, others: Optional[Callable[[], list[T… . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 83 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in TelemetryHub.__init__; effects depend on adjacent lines. | Enclosing construct |
| 84 | status: TelemetryPath, | Statement / continuation | Contributes status: TelemetryPath, to the surrounding expression, declaration or configuration. | Interpreted in TelemetryHub.__init__; effects depend on adjacent lines. | Enclosing construct |
| 85 | teleop: Optional[TeleopPath], | Statement / continuation | Contributes teleop: Optional[TeleopPath], to the surrounding expression, declaration or configuration. | Interpreted in TelemetryHub.__init__; effects depend on adjacent lines. | Enclosing construct |
| 86 | logs: LogService, | Statement / continuation | Contributes logs: LogService, to the surrounding expression, declaration or configuration. | Interpreted in TelemetryHub.__init__; effects depend on adjacent lines. | Enclosing construct |
| 87 | rate_hz: float, | Statement / continuation | Contributes rate_hz: float, to the surrounding expression, declaration or configuration. | Interpreted in TelemetryHub.__init__; effects depend on adjacent lines. | Enclosing construct |
| 88 | others: Optional[Callable[[], list[TelemetryPath]]] = None, | Statement / continuation | Contributes others: Optional[Callable[[], list[TelemetryPath]]] = None, to the surrounding expression, declaration or configuration. | Interpreted in TelemetryHub.__init__; effects depend on adjacent lines. | Enclosing construct |
| 89 | active: Optional[Callable[[], str]] = None, | Statement / continuation | Contributes active: Optional[Callable[[], str]] = None, to the surrounding expression, declaration or configuration. | Interpreted in TelemetryHub.__init__; effects depend on adjacent lines. | Enclosing construct |
| 90 | ) -&gt; None: | Statement / continuation | Contributes ) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in TelemetryHub.__init__; effects depend on adjacent lines. | Enclosing construct |
| 91 | self._status = status | Assignment / annotation | Updates self._status from status. | Evaluated in TelemetryHub.__init__; state changes may affect later calls. | self._status |
| 92 | self._teleop = teleop | Assignment / annotation | Updates self._teleop from teleop. | Evaluated in TelemetryHub.__init__; state changes may affect later calls. | self._teleop |
| 93 | self._logs = logs | Assignment / annotation | Updates self._logs from logs. | Evaluated in TelemetryHub.__init__; state changes may affect later calls. | self._logs |
| 94 | # Other hosted robots' telemetry (dual-robot mock mode) and the selected robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 95 | self._others = others or (lambda: []) | Assignment / annotation | Updates self._others from others or (lambda: []). | Evaluated in TelemetryHub.__init__; state changes may affect later calls. | self._others |
| 96 | self._active = active | Assignment / annotation | Updates self._active from active. | Evaluated in TelemetryHub.__init__; state changes may affect later calls. | self._active |
| 97 | self._monitors: dict[str, EventMonitor] = {} | Assignment / annotation | Updates self._monitors from {}. | Evaluated in TelemetryHub.__init__; state changes may affect later calls. | self._monitors |
| 98 | self._period = 1.0 / rate_hz | Assignment / annotation | Updates self._period from 1.0 / rate_hz. | Evaluated in TelemetryHub.__init__; state changes may affect later calls. | self._period |
| 99 | self._subscribers: set[asyncio.Queue[DashboardSnapshot]] = set() | Assignment / annotation | Updates self._subscribers from set(). | Evaluated in TelemetryHub.__init__; state changes may affect later calls. | self._subscribers |
| 100 | self._task: Optional[asyncio.Task[None]] = None | Assignment / annotation | Updates self._task from None. | Evaluated in TelemetryHub.__init__; state changes may affect later calls. | self._task |
| 101 | self.latest: Optional[DashboardSnapshot] = None | Assignment / annotation | Updates self.latest from None. | Evaluated in TelemetryHub.__init__; state changes may affect later calls. | self.latest |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | def set_rate(self, rate_hz: float) -&gt; None: | Function definition | Binds set_rate with arguments self, rate_hz: float . | Defines the callable during module or class initialization; body runs on invocation. | set_rate |
| 104 | """Snapshot rate, applied from the next tick (Stage 31 live configuration; 0.5..20 Hz validated before).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 105 | self._period = 1.0 / rate_hz | Assignment / annotation | Updates self._period from 1.0 / rate_hz. | Evaluated in TelemetryHub.set_rate; state changes may affect later calls. | self._period |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in TelemetryHub; effects depend on adjacent lines. | Enclosing construct |
| 108 | def rate_hz(self) -&gt; float: | Function definition | Binds rate_hz with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | rate_hz |
| 109 | return 1.0 / self._period | Return | Exits with 1.0 / self._period. | Control and any result return to the caller. | Caller |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | async def start(self) -&gt; None: | Asynchronous function | Binds start with arguments self . | Body runs when called; await points may yield to the event loop. | start |
| 112 | self._task = asyncio.create_task(self._run(), name="telemetry-hub") | Assignment / annotation | Updates self._task from asyncio.create_task(self._run(), name='telemetry-hub'). | Evaluated in TelemetryHub.start; state changes may affect later calls. | self._task |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | async def stop(self) -&gt; None: | Asynchronous function | Binds stop with arguments self . | Body runs when called; await points may yield to the event loop. | stop |
| 115 | if self._task is not None: | Conditional | Checks self._task is not None. | Only the matching branch executes in TelemetryHub.stop. | Branch body |
| 116 | self._task.cancel() | Function or method call | Applies self._task.cancel to the configured arguments. | Runs when TelemetryHub.stop reaches the expression. | self._task.cancel |
| 117 | with contextlib.suppress(asyncio.CancelledError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 118 | await self._task | Statement / continuation | Contributes await self._task to the surrounding expression, declaration or configuration. | Interpreted in TelemetryHub.stop; effects depend on adjacent lines. | Enclosing construct |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | def tick(self) -&gt; DashboardSnapshot: | Function definition | Binds tick with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | tick |
| 121 | if self._teleop is not None: | Conditional | Checks self._teleop is not None. | Only the matching branch executes in TelemetryHub.tick. | Branch body |
| 122 | self._teleop.enforce_deadman_lease() | Function or method call | Applies self._teleop.enforce_deadman_lease to the configured arguments. | Runs when TelemetryHub.tick reaches the expression. | self._teleop.enforce_deadman_lease |
| 123 | snaps = [self._status.snapshot()] | Assignment / annotation | Updates snaps from [self._status.snapshot()]. | Evaluated in TelemetryHub.tick; state changes may affect later calls. | snaps |
| 124 | for path in self._others(): | Iteration | Binds path for members of self._others(). | Repeats the enclosed operations in TelemetryHub.tick. | Loop body |
| 125 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in TelemetryHub.tick; effects depend on adjacent lines. | Enclosing construct |
| 126 | snaps.append(path.snapshot()) | Function or method call | Applies snaps.append to path.snapshot(). | Runs when TelemetryHub.tick reaches the expression. | snaps.append |
| 127 | except Exception:  # noqa: BLE001 - one robot's failing feed never stalls another's | Statement / continuation | Contributes except Exception: # noqa: BLE001 - one robot's failing feed never stalls another's to the surrounding expression, declaration or configuration. | Interpreted in TelemetryHub.tick; effects depend on adjacent lines. | Enclosing construct |
| 128 | logger.exception("Telemetry snapshot of %s failed", getattr(path, "robot_id", "?")) | Function or method call | Applies logger.exception to 'Telemetry snapshot of %s failed', getattr(path, 'robot_id', '?'). | Runs when TelemetryHub.tick reaches the expression. | logger.exception |
| 129 | for each in snaps: | Iteration | Binds each for members of snaps. | Repeats the enclosed operations in TelemetryHub.tick. | Loop body |
| 130 | self._monitors.setdefault(each.robot_id, EventMonitor(self._logs)).observe(each) | Function or method call | Applies self._monitors.setdefault(each.robot_id, EventMonitor(self._logs)).observe to each. | Runs when TelemetryHub.tick reaches the expression. | self._monitors.setdefault(each.robot_id, EventMonitor(self._logs)).observe |
| 131 | selected = self._active() if self._active is not None else None | Assignment / annotation | Updates selected from self._active() if self._active is not None else None. | Evaluated in TelemetryHub.tick; state changes may affect later calls. | selected |
| 132 | snap = next((s for s in snaps if s.robot_id == selected), snaps[0]) | Assignment / annotation | Updates snap from next((s for s in snaps if s.robot_id == selected), snaps[0]). | Evaluated in TelemetryHub.tick; state changes may affect later calls. | snap |
| 133 | self.latest = snap | Assignment / annotation | Updates self.latest from snap. | Evaluated in TelemetryHub.tick; state changes may affect later calls. | self.latest |
| 134 | for queue in self._subscribers: | Iteration | Binds queue for members of self._subscribers. | Repeats the enclosed operations in TelemetryHub.tick. | Loop body |
| 135 | if queue.full(): | Conditional | Checks queue.full(). | Only the matching branch executes in TelemetryHub.tick. | Branch body |
| 136 | queue.get_nowait() | Function or method call | Applies queue.get_nowait to the configured arguments. | Runs when TelemetryHub.tick reaches the expression. | queue.get_nowait |
| 137 | queue.put_nowait(snap) | Function or method call | Applies queue.put_nowait to snap. | Runs when TelemetryHub.tick reaches the expression. | queue.put_nowait |
| 138 | return snap | Return | Exits with snap. | Control and any result return to the caller. | Caller |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | async def _run(self) -&gt; None: | Asynchronous function | Binds _run with arguments self . | Body runs when called; await points may yield to the event loop. | _run |
| 141 | while True: | Conditional loop | Repeats while True is true. | Runs until the guard changes or control exits. | Loop body |
| 142 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in TelemetryHub._run; effects depend on adjacent lines. | Enclosing construct |
| 143 | self.tick() | Function or method call | Applies self.tick to the configured arguments. | Runs when TelemetryHub._run reaches the expression. | self.tick |
| 144 | except Exception:  # noqa: BLE001 - keep the loop alive | Statement / continuation | Contributes except Exception: # noqa: BLE001 - keep the loop alive to the surrounding expression, declaration or configuration. | Interpreted in TelemetryHub._run; effects depend on adjacent lines. | Enclosing construct |
| 145 | logger.exception("Telemetry tick failed") | Function or method call | Applies logger.exception to 'Telemetry tick failed'. | Runs when TelemetryHub._run reaches the expression. | logger.exception |
| 146 | await asyncio.sleep(self._period) | Function or method call | Applies asyncio.sleep to self._period. | Runs when TelemetryHub._run reaches the expression. | asyncio.sleep |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | def subscribe(self) -&gt; asyncio.Queue[DashboardSnapshot]: | Function definition | Binds subscribe with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | subscribe |
| 149 | queue: asyncio.Queue[DashboardSnapshot] = asyncio.Queue(maxsize=1) | Assignment / annotation | Updates queue from asyncio.Queue(maxsize=1). | Evaluated in TelemetryHub.subscribe; state changes may affect later calls. | queue |
| 150 | if self.latest is not None: | Conditional | Checks self.latest is not None. | Only the matching branch executes in TelemetryHub.subscribe. | Branch body |
| 151 | queue.put_nowait(self.latest) | Function or method call | Applies queue.put_nowait to self.latest. | Runs when TelemetryHub.subscribe reaches the expression. | queue.put_nowait |
| 152 | self._subscribers.add(queue) | Function or method call | Applies self._subscribers.add to queue. | Runs when TelemetryHub.subscribe reaches the expression. | self._subscribers.add |
| 153 | return queue | Return | Exits with queue. | Control and any result return to the caller. | Caller |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | def unsubscribe(self, queue: asyncio.Queue[DashboardSnapshot]) -&gt; None: | Function definition | Binds unsubscribe with arguments self, queue: asyncio.Queue[DashboardSnapshot] . | Defines the callable during module or class initialization; body runs on invocation. | unsubscribe |
| 156 | self._subscribers.discard(queue) | Function or method call | Applies self._subscribers.discard to queue. | Runs when TelemetryHub.unsubscribe reaches the expression. | self._subscribers.discard |

<a id="f-ec6c007ffde826"></a>

#### 10.366 Booster_T2/dashboard/backend/app/websocket/__init__.py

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

<a id="f-fadf506236a631"></a>

#### 10.367 Booster_T2/dashboard/backend/app/websocket/telemetry.py

- Package and format — · python · dashboard Python service. 63 lines.
- Role /ws/telemetry: pushes snapshots and new log entries..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe).
- Referenced by [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6).
- Definitions telemetry L29.

**Original source with line numbers**

```python
    1  """/ws/telemetry: pushes snapshots and new log entries.
    2  
    3  Message envelope (JSON):
    4      {"type": "hello",    "data": {"schema_version": int, "source": str, "robot_id": str}}
    5      {"type": "snapshot", "data": DashboardSnapshot}
    6      {"type": "logs",     "data": [LogEntry, ...]}
    7  
    8  Snapshots arrive at the configured telemetry rate and double as a heartbeat.
    9  """
   10  
   11  from __future__ import annotations
   12  
   13  import asyncio
   14  import logging
   15  
   16  from fastapi import APIRouter, WebSocket, WebSocketDisconnect
   17  
   18  from app.models.status import SCHEMA_VERSION
   19  from app.services.container import Services
   20  
   21  logger = logging.getLogger(__name__)
   22  router = APIRouter()
   23  
   24  # Initial log backfill sent to a newly connected client.
   25  LOG_BACKFILL = 200
   26  
   27  
   28  @router.websocket("/ws/telemetry")
   29  async def telemetry(websocket: WebSocket) -> None:
   30      services: Services = websocket.app.state.services
   31      await websocket.accept()
   32      queue = services.hub.subscribe()
   33      try:
   34          await websocket.send_json(
   35              {"type": "hello",
   36               "data": {
   37                   "schema_version": SCHEMA_VERSION,
   38                   "source": services.status.source.value,
   39                   # Robot the feed serves (source identity), not the active selection.
   40                   "robot_id": services.status.robot_id,
   41               }}
   42          )
   43          backfill = services.logs.query(limit=LOG_BACKFILL)
   44          last_seq = services.logs.last_seq
   45          if backfill:
   46              await websocket.send_json(
   47                  {"type": "logs", "data": [e.model_dump(mode="json") for e in backfill]}
   48              )
   49          while True:
   50              snap = await queue.get()
   51              await websocket.send_json({"type": "snapshot", "data": snap.model_dump(mode="json")})
   52              new_logs = services.logs.query(limit=500, after_seq=last_seq)
   53              if new_logs:
   54                  last_seq = new_logs[-1].seq
   55                  await websocket.send_json(
   56                      {"type": "logs", "data": [e.model_dump(mode="json") for e in new_logs]}
   57                  )
   58      except (WebSocketDisconnect, asyncio.CancelledError):
   59          pass
   60      except Exception:  # noqa: BLE001 - one bad client must not affect others
   61          logger.exception("Telemetry WebSocket error")
   62      finally:
   63          services.hub.unsubscribe(queue)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """/ws/telemetry: pushes snapshots and new log entries. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Message envelope (JSON): | Statement / continuation | Contributes Message envelope (JSON): to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | {"type": "hello",    "data": {"schema_version": int, "source": str, "robot_id": str}} | Statement / continuation | Contributes {"type": "hello", "data": {"schema_version": int, "source": str, "robot_id": str}} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | {"type": "snapshot", "data": DashboardSnapshot} | Statement / continuation | Contributes {"type": "snapshot", "data": DashboardSnapshot} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | {"type": "logs",     "data": [LogEntry, ...]} | Statement / continuation | Contributes {"type": "logs", "data": [LogEntry, ...]} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | Snapshots arrive at the configured telemetry rate and double as a heartbeat. | Statement / continuation | Contributes Snapshots arrive at the configured telemetry rate and double as a heartbeat. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | import asyncio | Python import | import asyncio | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | import logging | Python import | import logging | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from fastapi import APIRouter, WebSocket, WebSocketDisconnect | Python import | from fastapi import APIRouter, WebSocket, WebSocketDisconnect | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from app.models.status import SCHEMA_VERSION | Python import | from app.models.status import SCHEMA_VERSION | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.services.container import Services | Python import | from app.services.container import Services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | logger = logging.getLogger(__name__) | Assignment / annotation | Updates logger from logging.getLogger(__name__). | Evaluated in module / file scope; state changes may affect later calls. | logger |
| 22 | router = APIRouter() | Assignment / annotation | Updates router from APIRouter(). | Evaluated in module / file scope; state changes may affect later calls. | router |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | # Initial log backfill sent to a newly connected client. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | LOG_BACKFILL = 200 | Assignment / annotation | Updates LOG_BACKFILL from 200. | Evaluated in module / file scope; state changes may affect later calls. | LOG_BACKFILL |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | @router.websocket("/ws/telemetry") | Function or method call | Applies router.websocket to '/ws/telemetry'. | Runs when module / file scope reaches the expression. | router.websocket |
| 29 | async def telemetry(websocket: WebSocket) -&gt; None: | Asynchronous function | Binds telemetry with arguments websocket: WebSocket . | Body runs when called; await points may yield to the event loop. | telemetry |
| 30 | services: Services = websocket.app.state.services | Assignment / annotation | Updates services from websocket.app.state.services. | Evaluated in telemetry; state changes may affect later calls. | services |
| 31 | await websocket.accept() | Function or method call | Applies websocket.accept to the configured arguments. | Runs when telemetry reaches the expression. | websocket.accept |
| 32 | queue = services.hub.subscribe() | Assignment / annotation | Updates queue from services.hub.subscribe(). | Evaluated in telemetry; state changes may affect later calls. | queue |
| 33 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in telemetry; effects depend on adjacent lines. | Enclosing construct |
| 34 | await websocket.send_json( | Function or method call | Applies websocket.send_json to {'type': 'hello', 'data': {'schema_version': SCHEMA_VERSION, 'source': services.status.source.value, 'robot_id': services.status.robot_id}}. | Runs when telemetry reaches the expression. | websocket.send_json |
| 35 | {"type": "hello", | Statement / continuation | Contributes {"type": "hello", to the surrounding expression, declaration or configuration. | Interpreted in telemetry; effects depend on adjacent lines. | Enclosing construct |
| 36 | "data": { | Statement / continuation | Contributes "data": { to the surrounding expression, declaration or configuration. | Interpreted in telemetry; effects depend on adjacent lines. | Enclosing construct |
| 37 | "schema_version": SCHEMA_VERSION, | Statement / continuation | Contributes "schema_version": SCHEMA_VERSION, to the surrounding expression, declaration or configuration. | Interpreted in telemetry; effects depend on adjacent lines. | Enclosing construct |
| 38 | "source": services.status.source.value, | Statement / continuation | Contributes "source": services.status.source.value, to the surrounding expression, declaration or configuration. | Interpreted in telemetry; effects depend on adjacent lines. | Enclosing construct |
| 39 | # Robot the feed serves (source identity), not the active selection. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | "robot_id": services.status.robot_id, | Statement / continuation | Contributes "robot_id": services.status.robot_id, to the surrounding expression, declaration or configuration. | Interpreted in telemetry; effects depend on adjacent lines. | Enclosing construct |
| 41 | }} | Statement / continuation | Contributes }} to the surrounding expression, declaration or configuration. | Interpreted in telemetry; effects depend on adjacent lines. | Enclosing construct |
| 42 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | backfill = services.logs.query(limit=LOG_BACKFILL) | Assignment / annotation | Updates backfill from services.logs.query(limit=LOG_BACKFILL). | Evaluated in telemetry; state changes may affect later calls. | backfill |
| 44 | last_seq = services.logs.last_seq | Assignment / annotation | Updates last_seq from services.logs.last_seq. | Evaluated in telemetry; state changes may affect later calls. | last_seq |
| 45 | if backfill: | Conditional | Checks backfill. | Only the matching branch executes in telemetry. | Branch body |
| 46 | await websocket.send_json( | Function or method call | Applies websocket.send_json to {'type': 'logs', 'data': [e.model_dump(mode='json') for e in backfill]}. | Runs when telemetry reaches the expression. | websocket.send_json |
| 47 | {"type": "logs", "data": [e.model_dump(mode="json") for e in backfill]} | Function or method call | Applies e.model_dump to the configured arguments. | Runs when telemetry reaches the expression. | e.model_dump |
| 48 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | while True: | Conditional loop | Repeats while True is true. | Runs until the guard changes or control exits. | Loop body |
| 50 | snap = await queue.get() | Assignment / annotation | Updates snap from await queue.get(). | Evaluated in telemetry; state changes may affect later calls. | snap |
| 51 | await websocket.send_json({"type": "snapshot", "data": snap.model_dump(mode="json")}) | Function or method call | Applies websocket.send_json to {'type': 'snapshot', 'data': snap.model_dump(mode='json')}. | Runs when telemetry reaches the expression. | websocket.send_json |
| 52 | new_logs = services.logs.query(limit=500, after_seq=last_seq) | Assignment / annotation | Updates new_logs from services.logs.query(limit=500, after_seq=last_seq). | Evaluated in telemetry; state changes may affect later calls. | new_logs |
| 53 | if new_logs: | Conditional | Checks new_logs. | Only the matching branch executes in telemetry. | Branch body |
| 54 | last_seq = new_logs[-1].seq | Assignment / annotation | Updates last_seq from new_logs[-1].seq. | Evaluated in telemetry; state changes may affect later calls. | last_seq |
| 55 | await websocket.send_json( | Function or method call | Applies websocket.send_json to {'type': 'logs', 'data': [e.model_dump(mode='json') for e in new_logs]}. | Runs when telemetry reaches the expression. | websocket.send_json |
| 56 | {"type": "logs", "data": [e.model_dump(mode="json") for e in new_logs]} | Function or method call | Applies e.model_dump to the configured arguments. | Runs when telemetry reaches the expression. | e.model_dump |
| 57 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | except (WebSocketDisconnect, asyncio.CancelledError): | Statement / continuation | Contributes except (WebSocketDisconnect, asyncio.CancelledError): to the surrounding expression, declaration or configuration. | Interpreted in telemetry; effects depend on adjacent lines. | Enclosing construct |
| 59 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | except Exception:  # noqa: BLE001 - one bad client must not affect others | Statement / continuation | Contributes except Exception: # noqa: BLE001 - one bad client must not affect others to the surrounding expression, declaration or configuration. | Interpreted in telemetry; effects depend on adjacent lines. | Enclosing construct |
| 61 | logger.exception("Telemetry WebSocket error") | Function or method call | Applies logger.exception to 'Telemetry WebSocket error'. | Runs when telemetry reaches the expression. | logger.exception |
| 62 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in telemetry; effects depend on adjacent lines. | Enclosing construct |
| 63 | services.hub.unsubscribe(queue) | Function or method call | Applies services.hub.unsubscribe to queue. | Runs when telemetry reaches the expression. | services.hub.unsubscribe |

<a id="f-6077e326fe2223"></a>

#### 10.368 Booster_T2/dashboard/backend/mapping/__init__.py

- Package and format — · python · dashboard Python service. 15 lines.
- Role RTAB-Map mapping of the Booster T2 (Navigation page): the ROS 2 side..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```python
    1  """RTAB-Map mapping of the Booster T2 (Navigation page): the ROS 2 side.
    2  
    3  Started by the dashboard backend (``app/services/mapping_runtime.py``) with
    4  ``ros2 launch mapping/t2_rtabmap.launch.py``, and stopped when mapping stops:
    5  nothing here runs while the Navigation page is not mapping.
    6  
    7      head colour + depth --rgbd_sync--> rgbd_image --rgbd_odometry (+ IMU)--> odom
    8                                                    --rtabmap (+ IMU)--------> map, info, mapPath
    9      /low_state (IMU, joints) --t2_mapping_node--> IMU (when the robot has no /imu/data),
   10                                                    head camera TF (when the robot's /tf lacks it),
   11                                                    ground frame under the trunk, status JSON
   12  
   13  Only the standard library is used outside the ROS node, so the backend's tests
   14  import ``mapping.kinematics`` and ``mapping.planning`` without ROS 2.
   15  """
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """RTAB-Map mapping of the Booster T2 (Navigation page): the ROS 2 side. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Started by the dashboard backend (``app/services/mapping_runtime.py``) with | Statement / continuation | Contributes Started by the dashboard backend (``app/services/mapping_runtime.py``) with to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | ``ros2 launch mapping/t2_rtabmap.launch.py``, and stopped when mapping stops: | Statement / continuation | Contributes ``ros2 launch mapping/t2_rtabmap.launch.py``, and stopped when mapping stops: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | nothing here runs while the Navigation page is not mapping. | Statement / continuation | Contributes nothing here runs while the Navigation page is not mapping. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | head colour + depth --rgbd_sync--&gt; rgbd_image --rgbd_odometry (+ IMU)--&gt; odom | Statement / continuation | Contributes head colour + depth --rgbd_sync--&gt; rgbd_image --rgbd_odometry (+ IMU)--&gt; odom to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | --rtabmap (+ IMU)--------&gt; map, info, mapPath | Statement / continuation | Contributes --rtabmap (+ IMU)--------&gt; map, info, mapPath to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | /low_state (IMU, joints) --t2_mapping_node--&gt; IMU (when the robot has no /imu/data), | Statement / continuation | Contributes /low_state (IMU, joints) --t2_mapping_node--&gt; IMU (when the robot has no /imu/data), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | head camera TF (when the robot's /tf lacks it), | Statement / continuation | Contributes head camera TF (when the robot's /tf lacks it), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | ground frame under the trunk, status JSON | Statement / continuation | Contributes ground frame under the trunk, status JSON to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | Only the standard library is used outside the ROS node, so the backend's tests | Statement / continuation | Contributes Only the standard library is used outside the ROS node, so the backend's tests to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | import ``mapping.kinematics`` and ``mapping.planning`` without ROS 2. | Statement / continuation | Contributes import ``mapping.kinematics`` and ``mapping.planning`` without ROS 2. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-38f82adbfa38f9"></a>

#### 10.369 Booster_T2/dashboard/backend/mapping/kinematics.py

- Package and format — · python · dashboard Python service. 283 lines.
- Role Booster T2 kinematics for mapping: the head camera mount and the ground under the trunk..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/dashboard/backend/mapping/planning.py](#f-e4de8119e1876e), [Booster_T2/dashboard/backend/mapping/t2_mapping_node.py](#f-96efe385202f5a), [Booster_T2/dashboard/backend/tests/sim_t2_room.py](part_044.md#f-f55e421e0ce163), [Booster_T2/dashboard/backend/tests/test_mapping_planning.py](part_046.md#f-4aaa7e5f1b205e).
- Definitions mat_mul L62, mat_vec L66, transpose L70, rot_x L74, rot_y L79, rot_z L84, rpy_matrix L89, axis_rotation L94, quaternion L108, quaternion_matrix L124, yaw_of L132, roll_pitch_of L136, Transform L142, Joint L167, _floats L182, load_joints L191, chain L207, chain_transform L220, Link L231, T2Kinematics L239, __mul__ L148, inverse L153, quaternion L159, transform L175, __init__ L240, angles L253, head_links L259, camera_link L264, camera_in_body L268, height L272, ground L278.

**Original source with line numbers**

```python
    1  """Booster T2 kinematics for mapping: the head camera mount and the ground under the trunk.
    2  
    3  Read from the robot's own URDF (``assets/booster_assets/robots/T2/T2_31dof``),
    4  standard library only. Two things are computed from ``/low_state``:
    5  
    6  * the head camera chain ``trunk -> head_yaw_link -> head_pitch_link ->
    7    head_booster_stereo_rgb_link`` (an optical frame: z forward, x right, y down),
    8    moved by the head yaw / pitch joints;
    9  * the ground frame under the trunk: gravity-aligned (the IMU's roll / pitch
   10    removed), on the floor below the lower foot (leg joint angles), so RTAB-Map's
   11    obstacle heights are heights above the floor.
   12  
   13  The SDK's T2 joint layout (``JointIndexWith7DofArm``, 29 joints) has one waist
   14  joint (yaw) and drives each ankle through two cranks; the URDF's waist pitch /
   15  roll stay at zero and the feet are taken as flat on the floor.
   16  """
   17  
   18  from __future__ import annotations
   19  
   20  import math
   21  import xml.etree.ElementTree as ET
   22  from dataclasses import dataclass
   23  from pathlib import Path
   24  from typing import Iterable, Mapping, Optional, Sequence
   25  
   26  Vec = tuple[float, float, float]
   27  Mat = tuple[Vec, Vec, Vec]
   28  
   29  IDENTITY: Mat = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))
   30  
   31  # dashboard/backend/mapping/kinematics.py -> booster_t2/assets/...
   32  DEFAULT_URDF = Path(__file__).resolve().parents[3] / "assets" / "booster_assets" / "robots" / "T2" / "T2_31dof" / "T2_31dof.urdf"
   33  # Trunk origin above the floor with straight legs (the robot's MuJoCo model: <body name="trunk" pos="0 0 0.979">).
   34  STAND_HEIGHT_M = 0.979
   35  
   36  BODY_LINK = "trunk"
   37  HEAD_YAW_LINK = "head_yaw_link"
   38  HEAD_PITCH_LINK = "head_pitch_link"
   39  CAMERA_LINK = "head_booster_stereo_rgb_link"
   40  ANKLE_LINKS = {"left": "left_ankle_roll_link", "right": "right_ankle_roll_link"}
   41  
   42  # SDK joint index (JointIndexWith7DofArm) -> URDF joint. Cranks (21, 22, 27, 28) have no URDF joint.
   43  SDK_JOINTS = {
   44      0: "aa_head_yaw_joint",
   45      1: "head_pitch_joint",
   46      16: "waist_yaw_joint",
   47      17: "left_hip_pitch_joint",
   48      18: "left_hip_roll_joint",
   49      19: "left_hip_yaw_joint",
   50      20: "left_knee_pitch_joint",
   51      23: "right_hip_pitch_joint",
   52      24: "right_hip_roll_joint",
   53      25: "right_hip_yaw_joint",
   54      26: "right_knee_pitch_joint",
   55  }
   56  T2_JOINT_COUNT = 29
   57  
   58  
   59  # ---- rotations ---------------------------------------------------------------------------------
   60  
   61  
   62  def mat_mul(a: Mat, b: Mat) -> Mat:
   63      return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)) for i in range(3))  # type: ignore[return-value]
   64  
   65  
   66  def mat_vec(a: Mat, v: Sequence[float]) -> Vec:
   67      return tuple(a[i][0] * v[0] + a[i][1] * v[1] + a[i][2] * v[2] for i in range(3))  # type: ignore[return-value]
   68  
   69  
   70  def transpose(a: Mat) -> Mat:
   71      return tuple(tuple(a[j][i] for j in range(3)) for i in range(3))  # type: ignore[return-value]
   72  
   73  
   74  def rot_x(angle: float) -> Mat:
   75      c, s = math.cos(angle), math.sin(angle)
   76      return ((1.0, 0.0, 0.0), (0.0, c, -s), (0.0, s, c))
   77  
   78  
   79  def rot_y(angle: float) -> Mat:
   80      c, s = math.cos(angle), math.sin(angle)
   81      return ((c, 0.0, s), (0.0, 1.0, 0.0), (-s, 0.0, c))
   82  
   83  
   84  def rot_z(angle: float) -> Mat:
   85      c, s = math.cos(angle), math.sin(angle)
   86      return ((c, -s, 0.0), (s, c, 0.0), (0.0, 0.0, 1.0))
   87  
   88  
   89  def rpy_matrix(roll: float, pitch: float, yaw: float) -> Mat:
   90      """URDF / ROS convention: R = Rz(yaw) Ry(pitch) Rx(roll)."""
   91      return mat_mul(rot_z(yaw), mat_mul(rot_y(pitch), rot_x(roll)))
   92  
   93  
   94  def axis_rotation(axis: Vec, angle: float) -> Mat:
   95      """Rodrigues: rotation of ``angle`` about the unit ``axis``."""
   96      x, y, z = axis
   97      n = math.sqrt(x * x + y * y + z * z)
   98      if n == 0.0 or angle == 0.0:
   99          return IDENTITY
  100      x, y, z = x / n, y / n, z / n
  101      c, s = math.cos(angle), math.sin(angle)
  102      t = 1.0 - c
  103      return ((t * x * x + c, t * x * y - s * z, t * x * z + s * y),
  104              (t * x * y + s * z, t * y * y + c, t * y * z - s * x),
  105              (t * x * z - s * y, t * y * z + s * x, t * z * z + c))
  106  
  107  
  108  def quaternion(m: Mat) -> tuple[float, float, float, float]:
  109      """(x, y, z, w) of a rotation matrix."""
  110      trace = m[0][0] + m[1][1] + m[2][2]
  111      if trace > 0.0:
  112          s = 2.0 * math.sqrt(trace + 1.0)
  113          return ((m[2][1] - m[1][2]) / s, (m[0][2] - m[2][0]) / s, (m[1][0] - m[0][1]) / s, 0.25 * s)
  114      if m[0][0] > m[1][1] and m[0][0] > m[2][2]:
  115          s = 2.0 * math.sqrt(1.0 + m[0][0] - m[1][1] - m[2][2])
  116          return (0.25 * s, (m[0][1] + m[1][0]) / s, (m[0][2] + m[2][0]) / s, (m[2][1] - m[1][2]) / s)
  117      if m[1][1] > m[2][2]:
  118          s = 2.0 * math.sqrt(1.0 + m[1][1] - m[0][0] - m[2][2])
  119          return ((m[0][1] + m[1][0]) / s, 0.25 * s, (m[1][2] + m[2][1]) / s, (m[0][2] - m[2][0]) / s)
  120      s = 2.0 * math.sqrt(1.0 + m[2][2] - m[0][0] - m[1][1])
  121      return ((m[0][2] + m[2][0]) / s, (m[1][2] + m[2][1]) / s, 0.25 * s, (m[1][0] - m[0][1]) / s)
  122  
  123  
  124  def quaternion_matrix(x: float, y: float, z: float, w: float) -> Mat:
  125      n = math.sqrt(x * x + y * y + z * z + w * w) or 1.0
  126      x, y, z, w = x / n, y / n, z / n, w / n
  127      return ((1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)),
  128              (2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)),
  129              (2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)))
  130  
  131  
  132  def yaw_of(m: Mat) -> float:
  133      return math.atan2(m[1][0], m[0][0])
  134  
  135  
  136  def roll_pitch_of(m: Mat) -> tuple[float, float]:
  137      """Roll and pitch of R = Rz(yaw) Ry(pitch) Rx(roll)."""
  138      return math.atan2(m[2][1], m[2][2]), math.asin(max(-1.0, min(1.0, -m[2][0])))
  139  
  140  
  141  @dataclass(frozen=True)
  142  class Transform:
  143      """parent <- child: a point p in the child frame is ``rotation * p + translation`` in the parent."""
  144  
  145      rotation: Mat = IDENTITY
  146      translation: Vec = (0.0, 0.0, 0.0)
  147  
  148      def __mul__(self, other: "Transform") -> "Transform":
  149          t = mat_vec(self.rotation, other.translation)
  150          return Transform(mat_mul(self.rotation, other.rotation),
  151                           (t[0] + self.translation[0], t[1] + self.translation[1], t[2] + self.translation[2]))
  152  
  153      def inverse(self) -> "Transform":
  154          r = transpose(self.rotation)
  155          t = mat_vec(r, self.translation)
  156          return Transform(r, (-t[0], -t[1], -t[2]))
  157  
  158      @property
  159      def quaternion(self) -> tuple[float, float, float, float]:
  160          return quaternion(self.rotation)
  161  
  162  
  163  # ---- URDF --------------------------------------------------------------------------------------
  164  
  165  
  166  @dataclass(frozen=True)
  167  class Joint:
  168      name: str
  169      type: str
  170      parent: str
  171      child: str
  172      origin: Transform
  173      axis: Vec
  174  
  175      def transform(self, angle: float = 0.0) -> Transform:
  176          """parent <- child at this joint angle (fixed joints ignore it)."""
  177          if self.type in ("revolute", "continuous") and angle:
  178              return self.origin * Transform(axis_rotation(self.axis, angle))
  179          return self.origin
  180  
  181  
  182  def _floats(text: Optional[str], default: Vec) -> Vec:
  183      if not text:
  184          return default
  185      values = tuple(float(v) for v in text.split())
  186      if len(values) != 3:
  187          raise ValueError(f"expected 3 numbers, got '{text}'")
  188      return values  # type: ignore[return-value]
  189  
  190  
  191  def load_joints(path: Path | str = DEFAULT_URDF) -> dict[str, Joint]:
  192      """Every URDF joint, by child link (each link has one parent joint)."""
  193      root = ET.parse(str(path)).getroot()
  194      joints: dict[str, Joint] = {}
  195      for el in root.findall("joint"):
  196          origin = el.find("origin")
  197          axis = el.find("axis")
  198          xyz = _floats(origin.get("xyz") if origin is not None else None, (0.0, 0.0, 0.0))
  199          rpy = _floats(origin.get("rpy") if origin is not None else None, (0.0, 0.0, 0.0))
  200          joint = Joint(name=el.get("name", ""), type=el.get("type", "fixed"), parent=el.find("parent").get("link"),  # type: ignore[union-attr]
  201                        child=el.find("child").get("link"), origin=Transform(rpy_matrix(*rpy), xyz),  # type: ignore[union-attr]
  202                        axis=_floats(axis.get("xyz") if axis is not None else None, (1.0, 0.0, 0.0)))
  203          joints[joint.child] = joint
  204      return joints
  205  
  206  
  207  def chain(joints: Mapping[str, Joint], base: str, tip: str) -> list[Joint]:
  208      """Joints from ``base`` down to ``tip``."""
  209      out: list[Joint] = []
  210      link = tip
  211      while link != base:
  212          joint = joints.get(link)
  213          if joint is None:
  214              raise ValueError(f"{tip} is not below {base} in the URDF")
  215          out.append(joint)
  216          link = joint.parent
  217      return out[::-1]
  218  
  219  
  220  def chain_transform(joints: Iterable[Joint], angles: Mapping[str, float]) -> Transform:
  221      t = Transform()
  222      for joint in joints:
  223          t = t * joint.transform(angles.get(joint.name, 0.0))
  224      return t
  225  
  226  
  227  # ---- the T2 ------------------------------------------------------------------------------------
  228  
  229  
  230  @dataclass(frozen=True)
  231  class Link:
  232      """One TF edge to publish: parent <- child."""
  233  
  234      parent: str
  235      child: str
  236      transform: Transform
  237  
  238  
  239  class T2Kinematics:
  240      def __init__(self, urdf: Path | str = DEFAULT_URDF, stand_height_m: float = STAND_HEIGHT_M) -> None:
  241          self.joints = load_joints(urdf)
  242          self.head_yaw = self.joints[HEAD_YAW_LINK]
  243          self.head_pitch = self.joints[HEAD_PITCH_LINK]
  244          self.camera_mount = self.joints[CAMERA_LINK]
  245          if self.head_yaw.parent != BODY_LINK or self.head_pitch.parent != HEAD_YAW_LINK or self.camera_mount.parent != HEAD_PITCH_LINK:
  246              raise ValueError("unexpected T2 head chain in the URDF")
  247          self.legs = {side: chain(self.joints, BODY_LINK, link) for side, link in ANKLE_LINKS.items()}
  248          # Sole below the ankle roll joint: straight legs put the trunk at the stand height.
  249          lowest = min(chain_transform(c, {}).translation[2] for c in self.legs.values())
  250          self.sole_below_ankle_m = stand_height_m + lowest
  251  
  252      @staticmethod
  253      def angles(positions: Sequence[float]) -> dict[str, float]:
  254          """URDF joint angles from the SDK's 29 joint positions (other layouts: none)."""
  255          if len(positions) != T2_JOINT_COUNT:
  256              return {}
  257          return {name: float(positions[i]) for i, name in SDK_JOINTS.items() if math.isfinite(positions[i])}
  258  
  259      def head_links(self, angles: Mapping[str, float]) -> list[Link]:
  260          """The moving head joints: trunk <- head_yaw_link <- head_pitch_link."""
  261          return [Link(BODY_LINK, HEAD_YAW_LINK, self.head_yaw.transform(angles.get(self.head_yaw.name, 0.0))),
  262                  Link(HEAD_YAW_LINK, HEAD_PITCH_LINK, self.head_pitch.transform(angles.get(self.head_pitch.name, 0.0)))]
  263  
  264      def camera_link(self) -> Link:
  265          """head_pitch_link <- head_booster_stereo_rgb_link (fixed)."""
  266          return Link(HEAD_PITCH_LINK, CAMERA_LINK, self.camera_mount.origin)
  267  
  268      def camera_in_body(self, angles: Mapping[str, float]) -> Transform:
  269          a, b = self.head_links(angles)
  270          return a.transform * b.transform * self.camera_link().transform
  271  
  272      def height(self, angles: Mapping[str, float], roll: float, pitch: float) -> float:
  273          """Trunk origin above the floor: the lower foot, with the trunk tilted by the IMU's roll / pitch."""
  274          tilt = mat_mul(rot_y(pitch), rot_x(roll))
  275          lowest = min(mat_vec(tilt, chain_transform(c, angles).translation)[2] for c in self.legs.values())
  276          return self.sole_below_ankle_m - lowest
  277  
  278      def ground(self, angles: Mapping[str, float], roll: float, pitch: float) -> Transform:
  279          """trunk <- ground frame: on the floor below the trunk, z up (gravity), x along the trunk's heading."""
  280          tilt = mat_mul(rot_y(pitch), rot_x(roll))
  281          down = (0.0, 0.0, -self.height(angles, roll, pitch))
  282          back = transpose(tilt)
  283          return Transform(back, mat_vec(back, down))
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Booster T2 kinematics for mapping: the head camera mount and the ground under the trunk. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Read from the robot's own URDF (``assets/booster_assets/robots/T2/T2_31dof``), | Statement / continuation | Contributes Read from the robot's own URDF (``assets/booster_assets/robots/T2/T2_31dof``), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | standard library only. Two things are computed from ``/low_state``: | Statement / continuation | Contributes standard library only. Two things are computed from ``/low_state``: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | * the head camera chain ``trunk -&gt; head_yaw_link -&gt; head_pitch_link -&gt; | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | head_booster_stereo_rgb_link`` (an optical frame: z forward, x right, y down), | Statement / continuation | Contributes head_booster_stereo_rgb_link`` (an optical frame: z forward, x right, y down), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | moved by the head yaw / pitch joints; | Statement / continuation | Contributes moved by the head yaw / pitch joints; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | * the ground frame under the trunk: gravity-aligned (the IMU's roll / pitch | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | removed), on the floor below the lower foot (leg joint angles), so RTAB-Map's | Statement / continuation | Contributes removed), on the floor below the lower foot (leg joint angles), so RTAB-Map's to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | obstacle heights are heights above the floor. | Statement / continuation | Contributes obstacle heights are heights above the floor. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | The SDK's T2 joint layout (``JointIndexWith7DofArm``, 29 joints) has one waist | Statement / continuation | Contributes The SDK's T2 joint layout (``JointIndexWith7DofArm``, 29 joints) has one waist to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | joint (yaw) and drives each ankle through two cranks; the URDF's waist pitch / | Statement / continuation | Contributes joint (yaw) and drives each ankle through two cranks; the URDF's waist pitch / to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | roll stay at zero and the feet are taken as flat on the floor. | Statement / continuation | Contributes roll stay at zero and the feet are taken as flat on the floor. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | import xml.etree.ElementTree as ET | Python import | import xml.etree.ElementTree as ET | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from dataclasses import dataclass | Python import | from dataclasses import dataclass | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from typing import Iterable, Mapping, Optional, Sequence | Python import | from typing import Iterable, Mapping, Optional, Sequence | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | Vec = tuple[float, float, float] | Assignment / annotation | Updates Vec from tuple[float, float, float]. | Evaluated in module / file scope; state changes may affect later calls. | Vec |
| 27 | Mat = tuple[Vec, Vec, Vec] | Assignment / annotation | Updates Mat from tuple[Vec, Vec, Vec]. | Evaluated in module / file scope; state changes may affect later calls. | Mat |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | IDENTITY: Mat = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)) | Assignment / annotation | Updates IDENTITY from ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)). | Evaluated in module / file scope; state changes may affect later calls. | IDENTITY |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | # dashboard/backend/mapping/kinematics.py -&gt; booster_t2/assets/... | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | DEFAULT_URDF = Path(__file__).resolve().parents[3] / "assets" / "booster_assets" / "robots" / "T2" / "T2_31dof" / "T2_31dof.urdf" | Assignment / annotation | Updates DEFAULT_URDF from Path(__file__).resolve().parents[3] / 'assets' / 'booster_assets' / 'robots' / 'T2' / 'T2_31dof' / 'T2_31dof.urdf'. | Evaluated in module / file scope; state changes may affect later calls. | DEFAULT_URDF |
| 33 | # Trunk origin above the floor with straight legs (the robot's MuJoCo model: &lt;body name="trunk" pos="0 0 0.979"&gt;). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 34 | STAND_HEIGHT_M = 0.979 | Assignment / annotation | Updates STAND_HEIGHT_M from 0.979. | Evaluated in module / file scope; state changes may affect later calls. | STAND_HEIGHT_M |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | BODY_LINK = "trunk" | Assignment / annotation | Updates BODY_LINK from 'trunk'. | Evaluated in module / file scope; state changes may affect later calls. | BODY_LINK |
| 37 | HEAD_YAW_LINK = "head_yaw_link" | Assignment / annotation | Updates HEAD_YAW_LINK from 'head_yaw_link'. | Evaluated in module / file scope; state changes may affect later calls. | HEAD_YAW_LINK |
| 38 | HEAD_PITCH_LINK = "head_pitch_link" | Assignment / annotation | Updates HEAD_PITCH_LINK from 'head_pitch_link'. | Evaluated in module / file scope; state changes may affect later calls. | HEAD_PITCH_LINK |
| 39 | CAMERA_LINK = "head_booster_stereo_rgb_link" | Assignment / annotation | Updates CAMERA_LINK from 'head_booster_stereo_rgb_link'. | Evaluated in module / file scope; state changes may affect later calls. | CAMERA_LINK |
| 40 | ANKLE_LINKS = {"left": "left_ankle_roll_link", "right": "right_ankle_roll_link"} | Assignment / annotation | Updates ANKLE_LINKS from {'left': 'left_ankle_roll_link', 'right': 'right_ankle_roll_link'}. | Evaluated in module / file scope; state changes may affect later calls. | ANKLE_LINKS |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | # SDK joint index (JointIndexWith7DofArm) -&gt; URDF joint. Cranks (21, 22, 27, 28) have no URDF joint. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | SDK_JOINTS = { | Assignment / annotation | Updates SDK_JOINTS from {0: 'aa_head_yaw_joint', 1: 'head_pitch_joint', 16: 'waist_yaw_joint', 17: 'left_hip_pitch_joint', 18: 'left_hip_roll_joint', 19: 'left_hip_yaw_joint', 20: 'le…. | Evaluated in module / file scope; state changes may affect later calls. | SDK_JOINTS |
| 44 | 0: "aa_head_yaw_joint", | Statement / continuation | Contributes 0: "aa_head_yaw_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | 1: "head_pitch_joint", | Statement / continuation | Contributes 1: "head_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | 16: "waist_yaw_joint", | Statement / continuation | Contributes 16: "waist_yaw_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | 17: "left_hip_pitch_joint", | Statement / continuation | Contributes 17: "left_hip_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | 18: "left_hip_roll_joint", | Statement / continuation | Contributes 18: "left_hip_roll_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | 19: "left_hip_yaw_joint", | Statement / continuation | Contributes 19: "left_hip_yaw_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | 20: "left_knee_pitch_joint", | Statement / continuation | Contributes 20: "left_knee_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | 23: "right_hip_pitch_joint", | Statement / continuation | Contributes 23: "right_hip_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | 24: "right_hip_roll_joint", | Statement / continuation | Contributes 24: "right_hip_roll_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | 25: "right_hip_yaw_joint", | Statement / continuation | Contributes 25: "right_hip_yaw_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | 26: "right_knee_pitch_joint", | Statement / continuation | Contributes 26: "right_knee_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | T2_JOINT_COUNT = 29 | Assignment / annotation | Updates T2_JOINT_COUNT from 29. | Evaluated in module / file scope; state changes may affect later calls. | T2_JOINT_COUNT |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | # ---- rotations --------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | def mat_mul(a: Mat, b: Mat) -&gt; Mat: | Function definition | Binds mat_mul with arguments a: Mat, b: Mat . | Defines the callable during module or class initialization; body runs on invocation. | mat_mul |
| 63 | return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)) for i in range(3))  # type: ignore[return-value] | Return | Exits with tuple((tuple((sum((a[i][k] * b[k][j] for k in range(3))) for j in range(3))) for i in range(3))). | Control and any result return to the caller. | Caller |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | def mat_vec(a: Mat, v: Sequence[float]) -&gt; Vec: | Function definition | Binds mat_vec with arguments a: Mat, v: Sequence[float] . | Defines the callable during module or class initialization; body runs on invocation. | mat_vec |
| 67 | return tuple(a[i][0] * v[0] + a[i][1] * v[1] + a[i][2] * v[2] for i in range(3))  # type: ignore[return-value] | Return | Exits with tuple((a[i][0] * v[0] + a[i][1] * v[1] + a[i][2] * v[2] for i in range(3))). | Control and any result return to the caller. | Caller |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | def transpose(a: Mat) -&gt; Mat: | Function definition | Binds transpose with arguments a: Mat . | Defines the callable during module or class initialization; body runs on invocation. | transpose |
| 71 | return tuple(tuple(a[j][i] for j in range(3)) for i in range(3))  # type: ignore[return-value] | Return | Exits with tuple((tuple((a[j][i] for j in range(3))) for i in range(3))). | Control and any result return to the caller. | Caller |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | def rot_x(angle: float) -&gt; Mat: | Function definition | Binds rot_x with arguments angle: float . | Defines the callable during module or class initialization; body runs on invocation. | rot_x |
| 75 | c, s = math.cos(angle), math.sin(angle) | Assignment / annotation | Updates (c, s) from (math.cos(angle), math.sin(angle)). | Evaluated in rot_x; state changes may affect later calls. | (c, s) |
| 76 | return ((1.0, 0.0, 0.0), (0.0, c, -s), (0.0, s, c)) | Return | Exits with ((1.0, 0.0, 0.0), (0.0, c, -s), (0.0, s, c)). | Control and any result return to the caller. | Caller |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | def rot_y(angle: float) -&gt; Mat: | Function definition | Binds rot_y with arguments angle: float . | Defines the callable during module or class initialization; body runs on invocation. | rot_y |
| 80 | c, s = math.cos(angle), math.sin(angle) | Assignment / annotation | Updates (c, s) from (math.cos(angle), math.sin(angle)). | Evaluated in rot_y; state changes may affect later calls. | (c, s) |
| 81 | return ((c, 0.0, s), (0.0, 1.0, 0.0), (-s, 0.0, c)) | Return | Exits with ((c, 0.0, s), (0.0, 1.0, 0.0), (-s, 0.0, c)). | Control and any result return to the caller. | Caller |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | def rot_z(angle: float) -&gt; Mat: | Function definition | Binds rot_z with arguments angle: float . | Defines the callable during module or class initialization; body runs on invocation. | rot_z |
| 85 | c, s = math.cos(angle), math.sin(angle) | Assignment / annotation | Updates (c, s) from (math.cos(angle), math.sin(angle)). | Evaluated in rot_z; state changes may affect later calls. | (c, s) |
| 86 | return ((c, -s, 0.0), (s, c, 0.0), (0.0, 0.0, 1.0)) | Return | Exits with ((c, -s, 0.0), (s, c, 0.0), (0.0, 0.0, 1.0)). | Control and any result return to the caller. | Caller |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | def rpy_matrix(roll: float, pitch: float, yaw: float) -&gt; Mat: | Function definition | Binds rpy_matrix with arguments roll: float, pitch: float, yaw: float . | Defines the callable during module or class initialization; body runs on invocation. | rpy_matrix |
| 90 | """URDF / ROS convention: R = Rz(yaw) Ry(pitch) Rx(roll).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 91 | return mat_mul(rot_z(yaw), mat_mul(rot_y(pitch), rot_x(roll))) | Return | Exits with mat_mul(rot_z(yaw), mat_mul(rot_y(pitch), rot_x(roll))). | Control and any result return to the caller. | Caller |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | def axis_rotation(axis: Vec, angle: float) -&gt; Mat: | Function definition | Binds axis_rotation with arguments axis: Vec, angle: float . | Defines the callable during module or class initialization; body runs on invocation. | axis_rotation |
| 95 | """Rodrigues: rotation of ``angle`` about the unit ``axis``.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 96 | x, y, z = axis | Assignment / annotation | Updates (x, y, z) from axis. | Evaluated in axis_rotation; state changes may affect later calls. | (x, y, z) |
| 97 | n = math.sqrt(x * x + y * y + z * z) | Assignment / annotation | Updates n from math.sqrt(x * x + y * y + z * z). | Evaluated in axis_rotation; state changes may affect later calls. | n |
| 98 | if n == 0.0 or angle == 0.0: | Conditional | Checks n == 0.0 or angle == 0.0. | Only the matching branch executes in axis_rotation. | Branch body |
| 99 | return IDENTITY | Return | Exits with IDENTITY. | Control and any result return to the caller. | Caller |
| 100 | x, y, z = x / n, y / n, z / n | Assignment / annotation | Updates (x, y, z) from (x / n, y / n, z / n). | Evaluated in axis_rotation; state changes may affect later calls. | (x, y, z) |
| 101 | c, s = math.cos(angle), math.sin(angle) | Assignment / annotation | Updates (c, s) from (math.cos(angle), math.sin(angle)). | Evaluated in axis_rotation; state changes may affect later calls. | (c, s) |
| 102 | t = 1.0 - c | Assignment / annotation | Updates t from 1.0 - c. | Evaluated in axis_rotation; state changes may affect later calls. | t |
| 103 | return ((t * x * x + c, t * x * y - s * z, t * x * z + s * y), | Return | Exits with ((t * x * x + c, t * x * y - s * z, t * x * z + s * y), (t * x * y + s * z, t * y * y + c, t * y * z - s * x), (t * x * z - s * y, t * y * z + s…. | Control and any result return to the caller. | Caller |
| 104 | (t * x * y + s * z, t * y * y + c, t * y * z - s * x), | Statement / continuation | Contributes (t * x * y + s * z, t * y * y + c, t * y * z - s * x), to the surrounding expression, declaration or configuration. | Interpreted in axis_rotation; effects depend on adjacent lines. | Enclosing construct |
| 105 | (t * x * z - s * y, t * y * z + s * x, t * z * z + c)) | Statement / continuation | Contributes (t * x * z - s * y, t * y * z + s * x, t * z * z + c)) to the surrounding expression, declaration or configuration. | Interpreted in axis_rotation; effects depend on adjacent lines. | Enclosing construct |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | def quaternion(m: Mat) -&gt; tuple[float, float, float, float]: | Function definition | Binds quaternion with arguments m: Mat . | Defines the callable during module or class initialization; body runs on invocation. | quaternion |
| 109 | """(x, y, z, w) of a rotation matrix.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 110 | trace = m[0][0] + m[1][1] + m[2][2] | Assignment / annotation | Updates trace from m[0][0] + m[1][1] + m[2][2]. | Evaluated in quaternion; state changes may affect later calls. | trace |
| 111 | if trace &gt; 0.0: | Conditional | Checks trace &gt; 0.0. | Only the matching branch executes in quaternion. | Branch body |
| 112 | s = 2.0 * math.sqrt(trace + 1.0) | Assignment / annotation | Updates s from 2.0 * math.sqrt(trace + 1.0). | Evaluated in quaternion; state changes may affect later calls. | s |
| 113 | return ((m[2][1] - m[1][2]) / s, (m[0][2] - m[2][0]) / s, (m[1][0] - m[0][1]) / s, 0.25 * s) | Return | Exits with ((m[2][1] - m[1][2]) / s, (m[0][2] - m[2][0]) / s, (m[1][0] - m[0][1]) / s, 0.25 * s). | Control and any result return to the caller. | Caller |
| 114 | if m[0][0] &gt; m[1][1] and m[0][0] &gt; m[2][2]: | Conditional | Checks m[0][0] &gt; m[1][1] and m[0][0] &gt; m[2][2]. | Only the matching branch executes in quaternion. | Branch body |
| 115 | s = 2.0 * math.sqrt(1.0 + m[0][0] - m[1][1] - m[2][2]) | Assignment / annotation | Updates s from 2.0 * math.sqrt(1.0 + m[0][0] - m[1][1] - m[2][2]). | Evaluated in quaternion; state changes may affect later calls. | s |
| 116 | return (0.25 * s, (m[0][1] + m[1][0]) / s, (m[0][2] + m[2][0]) / s, (m[2][1] - m[1][2]) / s) | Return | Exits with (0.25 * s, (m[0][1] + m[1][0]) / s, (m[0][2] + m[2][0]) / s, (m[2][1] - m[1][2]) / s). | Control and any result return to the caller. | Caller |
| 117 | if m[1][1] &gt; m[2][2]: | Conditional | Checks m[1][1] &gt; m[2][2]. | Only the matching branch executes in quaternion. | Branch body |
| 118 | s = 2.0 * math.sqrt(1.0 + m[1][1] - m[0][0] - m[2][2]) | Assignment / annotation | Updates s from 2.0 * math.sqrt(1.0 + m[1][1] - m[0][0] - m[2][2]). | Evaluated in quaternion; state changes may affect later calls. | s |
| 119 | return ((m[0][1] + m[1][0]) / s, 0.25 * s, (m[1][2] + m[2][1]) / s, (m[0][2] - m[2][0]) / s) | Return | Exits with ((m[0][1] + m[1][0]) / s, 0.25 * s, (m[1][2] + m[2][1]) / s, (m[0][2] - m[2][0]) / s). | Control and any result return to the caller. | Caller |
| 120 | s = 2.0 * math.sqrt(1.0 + m[2][2] - m[0][0] - m[1][1]) | Assignment / annotation | Updates s from 2.0 * math.sqrt(1.0 + m[2][2] - m[0][0] - m[1][1]). | Evaluated in quaternion; state changes may affect later calls. | s |
| 121 | return ((m[0][2] + m[2][0]) / s, (m[1][2] + m[2][1]) / s, 0.25 * s, (m[1][0] - m[0][1]) / s) | Return | Exits with ((m[0][2] + m[2][0]) / s, (m[1][2] + m[2][1]) / s, 0.25 * s, (m[1][0] - m[0][1]) / s). | Control and any result return to the caller. | Caller |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | def quaternion_matrix(x: float, y: float, z: float, w: float) -&gt; Mat: | Function definition | Binds quaternion_matrix with arguments x: float, y: float, z: float, w: float . | Defines the callable during module or class initialization; body runs on invocation. | quaternion_matrix |
| 125 | n = math.sqrt(x * x + y * y + z * z + w * w) or 1.0 | Assignment / annotation | Updates n from math.sqrt(x * x + y * y + z * z + w * w) or 1.0. | Evaluated in quaternion_matrix; state changes may affect later calls. | n |
| 126 | x, y, z, w = x / n, y / n, z / n, w / n | Assignment / annotation | Updates (x, y, z, w) from (x / n, y / n, z / n, w / n). | Evaluated in quaternion_matrix; state changes may affect later calls. | (x, y, z, w) |
| 127 | return ((1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)), | Return | Exits with ((1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)), (2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)), (2 * …. | Control and any result return to the caller. | Caller |
| 128 | (2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)), | Statement / continuation | Contributes (2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)), to the surrounding expression, declaration or configuration. | Interpreted in quaternion_matrix; effects depend on adjacent lines. | Enclosing construct |
| 129 | (2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y))) | Statement / continuation | Contributes (2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y))) to the surrounding expression, declaration or configuration. | Interpreted in quaternion_matrix; effects depend on adjacent lines. | Enclosing construct |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | def yaw_of(m: Mat) -&gt; float: | Function definition | Binds yaw_of with arguments m: Mat . | Defines the callable during module or class initialization; body runs on invocation. | yaw_of |
| 133 | return math.atan2(m[1][0], m[0][0]) | Return | Exits with math.atan2(m[1][0], m[0][0]). | Control and any result return to the caller. | Caller |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | def roll_pitch_of(m: Mat) -&gt; tuple[float, float]: | Function definition | Binds roll_pitch_of with arguments m: Mat . | Defines the callable during module or class initialization; body runs on invocation. | roll_pitch_of |
| 137 | """Roll and pitch of R = Rz(yaw) Ry(pitch) Rx(roll).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 138 | return math.atan2(m[2][1], m[2][2]), math.asin(max(-1.0, min(1.0, -m[2][0]))) | Return | Exits with (math.atan2(m[2][1], m[2][2]), math.asin(max(-1.0, min(1.0, -m[2][0])))). | Control and any result return to the caller. | Caller |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 142 | class Transform: | Class definition | Binds Transform with bases object. | Class body is evaluated when the definition is reached. | Transform |
| 143 | """parent &lt;- child: a point p in the child frame is ``rotation * p + translation`` in the parent.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | rotation: Mat = IDENTITY | Assignment / annotation | Updates rotation from IDENTITY. | Evaluated in Transform; state changes may affect later calls. | rotation |
| 146 | translation: Vec = (0.0, 0.0, 0.0) | Assignment / annotation | Updates translation from (0.0, 0.0, 0.0). | Evaluated in Transform; state changes may affect later calls. | translation |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | def __mul__(self, other: "Transform") -&gt; "Transform": | Function definition | Binds __mul__ with arguments self, other: 'Transform' . | Defines the callable during module or class initialization; body runs on invocation. | __mul__ |
| 149 | t = mat_vec(self.rotation, other.translation) | Assignment / annotation | Updates t from mat_vec(self.rotation, other.translation). | Evaluated in Transform.__mul__; state changes may affect later calls. | t |
| 150 | return Transform(mat_mul(self.rotation, other.rotation), | Return | Exits with Transform(mat_mul(self.rotation, other.rotation), (t[0] + self.translation[0], t[1] + self.translation[1], t[2] + self.translation[2])). | Control and any result return to the caller. | Caller |
| 151 | (t[0] + self.translation[0], t[1] + self.translation[1], t[2] + self.translation[2])) | Statement / continuation | Contributes (t[0] + self.translation[0], t[1] + self.translation[1], t[2] + self.translation[2])) to the surrounding expression, declaration or configuration. | Interpreted in Transform.__mul__; effects depend on adjacent lines. | Enclosing construct |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | def inverse(self) -&gt; "Transform": | Function definition | Binds inverse with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | inverse |
| 154 | r = transpose(self.rotation) | Assignment / annotation | Updates r from transpose(self.rotation). | Evaluated in Transform.inverse; state changes may affect later calls. | r |
| 155 | t = mat_vec(r, self.translation) | Assignment / annotation | Updates t from mat_vec(r, self.translation). | Evaluated in Transform.inverse; state changes may affect later calls. | t |
| 156 | return Transform(r, (-t[0], -t[1], -t[2])) | Return | Exits with Transform(r, (-t[0], -t[1], -t[2])). | Control and any result return to the caller. | Caller |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in Transform; effects depend on adjacent lines. | Enclosing construct |
| 159 | def quaternion(self) -&gt; tuple[float, float, float, float]: | Function definition | Binds quaternion with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | quaternion |
| 160 | return quaternion(self.rotation) | Return | Exits with quaternion(self.rotation). | Control and any result return to the caller. | Caller |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | # ---- URDF -------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 167 | class Joint: | Class definition | Binds Joint with bases object. | Class body is evaluated when the definition is reached. | Joint |
| 168 | name: str | Assignment / annotation | Updates name from (annotation only). | Evaluated in Joint; state changes may affect later calls. | name |
| 169 | type: str | Assignment / annotation | Updates type from (annotation only). | Evaluated in Joint; state changes may affect later calls. | type |
| 170 | parent: str | Assignment / annotation | Updates parent from (annotation only). | Evaluated in Joint; state changes may affect later calls. | parent |
| 171 | child: str | Assignment / annotation | Updates child from (annotation only). | Evaluated in Joint; state changes may affect later calls. | child |
| 172 | origin: Transform | Assignment / annotation | Updates origin from (annotation only). | Evaluated in Joint; state changes may affect later calls. | origin |
| 173 | axis: Vec | Assignment / annotation | Updates axis from (annotation only). | Evaluated in Joint; state changes may affect later calls. | axis |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | def transform(self, angle: float = 0.0) -&gt; Transform: | Function definition | Binds transform with arguments self, angle: float=0.0 . | Defines the callable during module or class initialization; body runs on invocation. | transform |
| 176 | """parent &lt;- child at this joint angle (fixed joints ignore it).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 177 | if self.type in ("revolute", "continuous") and angle: | Conditional | Checks self.type in ('revolute', 'continuous') and angle. | Only the matching branch executes in Joint.transform. | Branch body |
| 178 | return self.origin * Transform(axis_rotation(self.axis, angle)) | Return | Exits with self.origin * Transform(axis_rotation(self.axis, angle)). | Control and any result return to the caller. | Caller |
| 179 | return self.origin | Return | Exits with self.origin. | Control and any result return to the caller. | Caller |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | def _floats(text: Optional[str], default: Vec) -&gt; Vec: | Function definition | Binds _floats with arguments text: Optional[str], default: Vec . | Defines the callable during module or class initialization; body runs on invocation. | _floats |
| 183 | if not text: | Conditional | Checks not text. | Only the matching branch executes in _floats. | Branch body |
| 184 | return default | Return | Exits with default. | Control and any result return to the caller. | Caller |
| 185 | values = tuple(float(v) for v in text.split()) | Assignment / annotation | Updates values from tuple((float(v) for v in text.split())). | Evaluated in _floats; state changes may affect later calls. | values |
| 186 | if len(values) != 3: | Conditional | Checks len(values) != 3. | Only the matching branch executes in _floats. | Branch body |
| 187 | raise ValueError(f"expected 3 numbers, got '{text}'") | Exception | Raises ValueError(f"expected 3 numbers, got '{text}'"). | Unwinds until a compatible handler catches it. | Exception handlers |
| 188 | return values  # type: ignore[return-value] | Return | Exits with values. | Control and any result return to the caller. | Caller |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 191 | def load_joints(path: Path \| str = DEFAULT_URDF) -&gt; dict[str, Joint]: | Function definition | Binds load_joints with arguments path: Path \| str=DEFAULT_URDF . | Defines the callable during module or class initialization; body runs on invocation. | load_joints |
| 192 | """Every URDF joint, by child link (each link has one parent joint).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 193 | root = ET.parse(str(path)).getroot() | Assignment / annotation | Updates root from ET.parse(str(path)).getroot(). | Evaluated in load_joints; state changes may affect later calls. | root |
| 194 | joints: dict[str, Joint] = {} | Assignment / annotation | Updates joints from {}. | Evaluated in load_joints; state changes may affect later calls. | joints |
| 195 | for el in root.findall("joint"): | Iteration | Binds el for members of root.findall('joint'). | Repeats the enclosed operations in load_joints. | Loop body |
| 196 | origin = el.find("origin") | Assignment / annotation | Updates origin from el.find('origin'). | Evaluated in load_joints; state changes may affect later calls. | origin |
| 197 | axis = el.find("axis") | Assignment / annotation | Updates axis from el.find('axis'). | Evaluated in load_joints; state changes may affect later calls. | axis |
| 198 | xyz = _floats(origin.get("xyz") if origin is not None else None, (0.0, 0.0, 0.0)) | Assignment / annotation | Updates xyz from _floats(origin.get('xyz') if origin is not None else None, (0.0, 0.0, 0.0)). | Evaluated in load_joints; state changes may affect later calls. | xyz |
| 199 | rpy = _floats(origin.get("rpy") if origin is not None else None, (0.0, 0.0, 0.0)) | Assignment / annotation | Updates rpy from _floats(origin.get('rpy') if origin is not None else None, (0.0, 0.0, 0.0)). | Evaluated in load_joints; state changes may affect later calls. | rpy |
| 200 | joint = Joint(name=el.get("name", ""), type=el.get("type", "fixed"), parent=el.find("parent").get("link"),  # type: ignore[union-attr] | Assignment / annotation | Updates joint from Joint(name=el.get('name', ''), type=el.get('type', 'fixed'), parent=el.find('parent').get('link'), child=el.find('child').get('link'), origin=Transform(rpy_mat…. | Evaluated in load_joints; state changes may affect later calls. | joint |
| 201 | child=el.find("child").get("link"), origin=Transform(rpy_matrix(*rpy), xyz),  # type: ignore[union-attr] | Function or method call | Applies el.find('child').get to 'link'. | Runs when load_joints reaches the expression. | el.find('child').get |
| 202 | axis=_floats(axis.get("xyz") if axis is not None else None, (1.0, 0.0, 0.0))) | Function or method call | Applies _floats to axis.get('xyz') if axis is not None else None, (1.0, 0.0, 0.0). | Runs when load_joints reaches the expression. | _floats |
| 203 | joints[joint.child] = joint | Assignment / annotation | Updates joints[joint.child] from joint. | Evaluated in load_joints; state changes may affect later calls. | joints[joint.child] |
| 204 | return joints | Return | Exits with joints. | Control and any result return to the caller. | Caller |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 | def chain(joints: Mapping[str, Joint], base: str, tip: str) -&gt; list[Joint]: | Function definition | Binds chain with arguments joints: Mapping[str, Joint], base: str, tip: str . | Defines the callable during module or class initialization; body runs on invocation. | chain |
| 208 | """Joints from ``base`` down to ``tip``.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 209 | out: list[Joint] = [] | Assignment / annotation | Updates out from []. | Evaluated in chain; state changes may affect later calls. | out |
| 210 | link = tip | Assignment / annotation | Updates link from tip. | Evaluated in chain; state changes may affect later calls. | link |
| 211 | while link != base: | Conditional loop | Repeats while link != base is true. | Runs until the guard changes or control exits. | Loop body |
| 212 | joint = joints.get(link) | Assignment / annotation | Updates joint from joints.get(link). | Evaluated in chain; state changes may affect later calls. | joint |
| 213 | if joint is None: | Conditional | Checks joint is None. | Only the matching branch executes in chain. | Branch body |
| 214 | raise ValueError(f"{tip} is not below {base} in the URDF") | Exception | Raises ValueError(f'{tip} is not below {base} in the URDF'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 215 | out.append(joint) | Function or method call | Applies out.append to joint. | Runs when chain reaches the expression. | out.append |
| 216 | link = joint.parent | Assignment / annotation | Updates link from joint.parent. | Evaluated in chain; state changes may affect later calls. | link |
| 217 | return out[::-1] | Return | Exits with out[::-1]. | Control and any result return to the caller. | Caller |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | def chain_transform(joints: Iterable[Joint], angles: Mapping[str, float]) -&gt; Transform: | Function definition | Binds chain_transform with arguments joints: Iterable[Joint], angles: Mapping[str, float] . | Defines the callable during module or class initialization; body runs on invocation. | chain_transform |
| 221 | t = Transform() | Assignment / annotation | Updates t from Transform(). | Evaluated in chain_transform; state changes may affect later calls. | t |
| 222 | for joint in joints: | Iteration | Binds joint for members of joints. | Repeats the enclosed operations in chain_transform. | Loop body |
| 223 | t = t * joint.transform(angles.get(joint.name, 0.0)) | Assignment / annotation | Updates t from t * joint.transform(angles.get(joint.name, 0.0)). | Evaluated in chain_transform; state changes may affect later calls. | t |
| 224 | return t | Return | Exits with t. | Control and any result return to the caller. | Caller |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 | # ---- the T2 ------------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 228 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 231 | class Link: | Class definition | Binds Link with bases object. | Class body is evaluated when the definition is reached. | Link |
| 232 | """One TF edge to publish: parent &lt;- child.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | parent: str | Assignment / annotation | Updates parent from (annotation only). | Evaluated in Link; state changes may affect later calls. | parent |
| 235 | child: str | Assignment / annotation | Updates child from (annotation only). | Evaluated in Link; state changes may affect later calls. | child |
| 236 | transform: Transform | Assignment / annotation | Updates transform from (annotation only). | Evaluated in Link; state changes may affect later calls. | transform |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | class T2Kinematics: | Class definition | Binds T2Kinematics with bases object. | Class body is evaluated when the definition is reached. | T2Kinematics |
| 240 | def __init__(self, urdf: Path \| str = DEFAULT_URDF, stand_height_m: float = STAND_HEIGHT_M) -&gt; None: | Function definition | Binds __init__ with arguments self, urdf: Path \| str=DEFAULT_URDF, stand_height_m: float=STAND_HEIGHT_M . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 241 | self.joints = load_joints(urdf) | Assignment / annotation | Updates self.joints from load_joints(urdf). | Evaluated in T2Kinematics.__init__; state changes may affect later calls. | self.joints |
| 242 | self.head_yaw = self.joints[HEAD_YAW_LINK] | Assignment / annotation | Updates self.head_yaw from self.joints[HEAD_YAW_LINK]. | Evaluated in T2Kinematics.__init__; state changes may affect later calls. | self.head_yaw |
| 243 | self.head_pitch = self.joints[HEAD_PITCH_LINK] | Assignment / annotation | Updates self.head_pitch from self.joints[HEAD_PITCH_LINK]. | Evaluated in T2Kinematics.__init__; state changes may affect later calls. | self.head_pitch |
| 244 | self.camera_mount = self.joints[CAMERA_LINK] | Assignment / annotation | Updates self.camera_mount from self.joints[CAMERA_LINK]. | Evaluated in T2Kinematics.__init__; state changes may affect later calls. | self.camera_mount |
| 245 | if self.head_yaw.parent != BODY_LINK or self.head_pitch.parent != HEAD_YAW_LINK or self.camera_mount.parent != HEAD_PITCH_LINK: | Conditional | Checks self.head_yaw.parent != BODY_LINK or self.head_pitch.parent != HEAD_YAW_LINK or self.camera_mount.parent != HEAD_PITCH_LINK. | Only the matching branch executes in T2Kinematics.__init__. | Branch body |
| 246 | raise ValueError("unexpected T2 head chain in the URDF") | Exception | Raises ValueError('unexpected T2 head chain in the URDF'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 247 | self.legs = {side: chain(self.joints, BODY_LINK, link) for side, link in ANKLE_LINKS.items()} | Assignment / annotation | Updates self.legs from {side: chain(self.joints, BODY_LINK, link) for side, link in ANKLE_LINKS.items()}. | Evaluated in T2Kinematics.__init__; state changes may affect later calls. | self.legs |
| 248 | # Sole below the ankle roll joint: straight legs put the trunk at the stand height. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 249 | lowest = min(chain_transform(c, {}).translation[2] for c in self.legs.values()) | Assignment / annotation | Updates lowest from min((chain_transform(c, {}).translation[2] for c in self.legs.values())). | Evaluated in T2Kinematics.__init__; state changes may affect later calls. | lowest |
| 250 | self.sole_below_ankle_m = stand_height_m + lowest | Assignment / annotation | Updates self.sole_below_ankle_m from stand_height_m + lowest. | Evaluated in T2Kinematics.__init__; state changes may affect later calls. | self.sole_below_ankle_m |
| 251 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 252 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in T2Kinematics; effects depend on adjacent lines. | Enclosing construct |
| 253 | def angles(positions: Sequence[float]) -&gt; dict[str, float]: | Function definition | Binds angles with arguments positions: Sequence[float] . | Defines the callable during module or class initialization; body runs on invocation. | angles |
| 254 | """URDF joint angles from the SDK's 29 joint positions (other layouts: none).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 255 | if len(positions) != T2_JOINT_COUNT: | Conditional | Checks len(positions) != T2_JOINT_COUNT. | Only the matching branch executes in T2Kinematics.angles. | Branch body |
| 256 | return {} | Return | Exits with {}. | Control and any result return to the caller. | Caller |
| 257 | return {name: float(positions[i]) for i, name in SDK_JOINTS.items() if math.isfinite(positions[i])} | Return | Exits with {name: float(positions[i]) for i, name in SDK_JOINTS.items() if math.isfinite(positions[i])}. | Control and any result return to the caller. | Caller |
| 258 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 259 | def head_links(self, angles: Mapping[str, float]) -&gt; list[Link]: | Function definition | Binds head_links with arguments self, angles: Mapping[str, float] . | Defines the callable during module or class initialization; body runs on invocation. | head_links |
| 260 | """The moving head joints: trunk &lt;- head_yaw_link &lt;- head_pitch_link.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 261 | return [Link(BODY_LINK, HEAD_YAW_LINK, self.head_yaw.transform(angles.get(self.head_yaw.name, 0.0))), | Return | Exits with [Link(BODY_LINK, HEAD_YAW_LINK, self.head_yaw.transform(angles.get(self.head_yaw.name, 0.0))), Link(HEAD_YAW_LINK, HEAD_PITCH_LINK, self.head_pi…. | Control and any result return to the caller. | Caller |
| 262 | Link(HEAD_YAW_LINK, HEAD_PITCH_LINK, self.head_pitch.transform(angles.get(self.head_pitch.name, 0.0)))] | Function or method call | Applies Link to HEAD_YAW_LINK, HEAD_PITCH_LINK, self.head_pitch.transform(angles.get(self.head_pitch.name, 0.0)). | Runs when T2Kinematics.head_links reaches the expression. | Link |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 | def camera_link(self) -&gt; Link: | Function definition | Binds camera_link with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | camera_link |
| 265 | """head_pitch_link &lt;- head_booster_stereo_rgb_link (fixed).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 266 | return Link(HEAD_PITCH_LINK, CAMERA_LINK, self.camera_mount.origin) | Return | Exits with Link(HEAD_PITCH_LINK, CAMERA_LINK, self.camera_mount.origin). | Control and any result return to the caller. | Caller |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | def camera_in_body(self, angles: Mapping[str, float]) -&gt; Transform: | Function definition | Binds camera_in_body with arguments self, angles: Mapping[str, float] . | Defines the callable during module or class initialization; body runs on invocation. | camera_in_body |
| 269 | a, b = self.head_links(angles) | Assignment / annotation | Updates (a, b) from self.head_links(angles). | Evaluated in T2Kinematics.camera_in_body; state changes may affect later calls. | (a, b) |
| 270 | return a.transform * b.transform * self.camera_link().transform | Return | Exits with a.transform * b.transform * self.camera_link().transform. | Control and any result return to the caller. | Caller |
| 271 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 272 | def height(self, angles: Mapping[str, float], roll: float, pitch: float) -&gt; float: | Function definition | Binds height with arguments self, angles: Mapping[str, float], roll: float, pitch: float . | Defines the callable during module or class initialization; body runs on invocation. | height |
| 273 | """Trunk origin above the floor: the lower foot, with the trunk tilted by the IMU's roll / pitch.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 274 | tilt = mat_mul(rot_y(pitch), rot_x(roll)) | Assignment / annotation | Updates tilt from mat_mul(rot_y(pitch), rot_x(roll)). | Evaluated in T2Kinematics.height; state changes may affect later calls. | tilt |
| 275 | lowest = min(mat_vec(tilt, chain_transform(c, angles).translation)[2] for c in self.legs.values()) | Assignment / annotation | Updates lowest from min((mat_vec(tilt, chain_transform(c, angles).translation)[2] for c in self.legs.values())). | Evaluated in T2Kinematics.height; state changes may affect later calls. | lowest |
| 276 | return self.sole_below_ankle_m - lowest | Return | Exits with self.sole_below_ankle_m - lowest. | Control and any result return to the caller. | Caller |
| 277 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 278 | def ground(self, angles: Mapping[str, float], roll: float, pitch: float) -&gt; Transform: | Function definition | Binds ground with arguments self, angles: Mapping[str, float], roll: float, pitch: float . | Defines the callable during module or class initialization; body runs on invocation. | ground |
| 279 | """trunk &lt;- ground frame: on the floor below the trunk, z up (gravity), x along the trunk's heading.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 280 | tilt = mat_mul(rot_y(pitch), rot_x(roll)) | Assignment / annotation | Updates tilt from mat_mul(rot_y(pitch), rot_x(roll)). | Evaluated in T2Kinematics.ground; state changes may affect later calls. | tilt |
| 281 | down = (0.0, 0.0, -self.height(angles, roll, pitch)) | Assignment / annotation | Updates down from (0.0, 0.0, -self.height(angles, roll, pitch)). | Evaluated in T2Kinematics.ground; state changes may affect later calls. | down |
| 282 | back = transpose(tilt) | Assignment / annotation | Updates back from transpose(tilt). | Evaluated in T2Kinematics.ground; state changes may affect later calls. | back |
| 283 | return Transform(back, mat_vec(back, down)) | Return | Exits with Transform(back, mat_vec(back, down)). | Control and any result return to the caller. | Caller |

<a id="f-e4de8119e1876e"></a>

#### 10.370 Booster_T2/dashboard/backend/mapping/planning.py

- Package and format — · python · dashboard Python service. 145 lines.
- Role Decisions of the T2 mapping node that need no ROS (unit-tested in tests/test_mapping_planning.py)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/mapping/kinematics.py](#f-38f82adbfa38f9).
- Referenced by [Booster_T2/dashboard/backend/mapping/t2_mapping_node.py](#f-96efe385202f5a), [Booster_T2/dashboard/backend/tests/test_mapping_planning.py](part_046.md#f-4aaa7e5f1b205e).
- Definitions ClockMap L24, ancestors L68, connected L81, TfPlan L86, plan_tf L107, imu_frame_for L135, __init__ L35, observe L39, offset_s L44, robot_time L51, wall_offset_s L55, mode L60.

**Original source with line numbers**

```python
    1  """Decisions of the T2 mapping node that need no ROS (unit-tested in tests/test_mapping_planning.py).
    2  
    3  * ``ClockMap``: ``/low_state`` has no header, so its IMU and joint angles are
    4    stamped from their arrival time in the robot's clock, estimated from the
    5    camera's stamps (the robot and this computer may not share a clock).
    6  * ``plan_tf``: the robot may publish its own ``/tf``. Only what is missing to
    7    connect the camera's frame to the trunk is published, never a second parent
    8    for a frame the robot already places.
    9  * ``imu_frame_for``: the frame the IMU is relayed in.
   10  """
   11  
   12  from __future__ import annotations
   13  
   14  from collections import deque
   15  from dataclasses import dataclass, field
   16  from typing import Mapping, Optional
   17  
   18  from mapping.kinematics import BODY_LINK, CAMERA_LINK, HEAD_PITCH_LINK
   19  
   20  # Clocks closer than this are taken as the same clock (NTP-synchronised robot and computer).
   21  SYNC_TOLERANCE_S = 0.25
   22  
   23  
   24  class ClockMap:
   25      """Robot time of a local arrival time, from (stamp, arrival) pairs of a stamped robot topic.
   26  
   27      Arrivals are on this computer's monotonic clock: its wall clock can step (WSL corrects
   28      its clock by ~0.5 s steps), the monotonic clock never does. ``arrival - stamp`` is
   29      the clock difference plus the transport latency; a low percentile over a recent
   30      window estimates it (the minimum would keep a single outlier for the whole window).
   31      """
   32  
   33      PERCENTILE = 0.1
   34  
   35      def __init__(self, window: int = 60, tolerance_s: float = SYNC_TOLERANCE_S) -> None:
   36          self._diffs: deque[float] = deque(maxlen=window)
   37          self._tolerance = tolerance_s
   38  
   39      def observe(self, stamp_s: float, arrival_s: float) -> None:
   40          if stamp_s > 0.0:
   41              self._diffs.append(arrival_s - stamp_s)
   42  
   43      @property
   44      def offset_s(self) -> Optional[float]:
   45          """Arrival clock minus robot clock (latency included); None before the first stamp."""
   46          if not self._diffs:
   47              return None
   48          ordered = sorted(self._diffs)
   49          return ordered[int(self.PERCENTILE * (len(ordered) - 1))]
   50  
   51      def robot_time(self, arrival_s: float) -> Optional[float]:
   52          offset = self.offset_s
   53          return None if offset is None else arrival_s - offset
   54  
   55      def wall_offset_s(self, wall_minus_arrival_clock: float) -> Optional[float]:
   56          """This computer's wall clock minus the robot's clock (latency included)."""
   57          offset = self.offset_s
   58          return None if offset is None else offset + wall_minus_arrival_clock
   59  
   60      def mode(self, wall_minus_arrival_clock: float) -> str:
   61          """"synced" when the robot's clock agrees with this computer's wall clock, else "offset"."""
   62          offset = self.wall_offset_s(wall_minus_arrival_clock)
   63          if offset is None:
   64              return "unknown"
   65          return "synced" if abs(offset) < self._tolerance else "offset"
   66  
   67  
   68  def ancestors(parents: Mapping[str, str], frame: str) -> list[str]:
   69      """``frame``'s parents up to the root of its tree (cycles stop the walk)."""
   70      out: list[str] = []
   71      seen = {frame}
   72      while frame in parents:
   73          frame = parents[frame]
   74          if frame in seen:
   75              break
   76          out.append(frame)
   77          seen.add(frame)
   78      return out
   79  
   80  
   81  def connected(parents: Mapping[str, str], frame: str, body: str) -> bool:
   82      return frame == body or body in ancestors(parents, frame)
   83  
   84  
   85  @dataclass
   86  class TfPlan:
   87      """What the mapping node publishes so that RTAB-Map finds ground -> trunk -> camera."""
   88  
   89      camera_frame: str
   90      # The ground frame is the trunk's parent (ground <- trunk), so the odometry can be published as
   91      # odom <- ground: only when the robot's /tf gives the trunk no parent. Otherwise it is a leaf
   92      # (trunk <- ground) and RTAB-Map reads the odometry from its topic alone.
   93      ground_parent: bool = True
   94      # trunk <- head_yaw_link <- head_pitch_link from the head joint angles.
   95      head_joints: bool = False
   96      # head_pitch_link <- head_booster_stereo_rgb_link (the URDF's fixed camera mount).
   97      camera_mount: bool = False
   98      # head_booster_stereo_rgb_link <- the camera's own frame: "identity" (the image's frame is the
   99      # URDF camera frame under another name) or "invert" (the image frame hangs under its own root,
  100      # e.g. a camera driver's camera_link: the root is placed so that the image frame lands on the mount).
  101      bridge: Optional[str] = None
  102      bridge_child: Optional[str] = None
  103      detail: str = ""
  104      warnings: list[str] = field(default_factory=list)
  105  
  106  
  107  def plan_tf(parents: Mapping[str, str], camera_frame: str, body: str = BODY_LINK) -> TfPlan:
  108      """``parents``: child -> parent of every transform other nodes (the robot) publish."""
  109      plan = TfPlan(camera_frame=camera_frame, ground_parent=body not in parents)
  110      if not plan.ground_parent:
  111          plan.warnings.append(f"The robot's /tf gives the {body} a parent ({parents[body]}): the ground frame hangs under the "
  112                               f"{body} and the visual odometry is not published as TF")
  113      if connected(parents, camera_frame, body):
  114          plan.detail = f"The robot's /tf places the camera frame {camera_frame} on the {body}"
  115          return plan
  116      plan.head_joints = not connected(parents, HEAD_PITCH_LINK, body)
  117      plan.camera_mount = not connected(parents, CAMERA_LINK, body)
  118      if camera_frame == CAMERA_LINK:
  119          pass
  120      elif camera_frame not in parents:
  121          plan.bridge, plan.bridge_child = "identity", camera_frame
  122      else:
  123          root = ancestors(parents, camera_frame)[-1]
  124          plan.bridge, plan.bridge_child = "invert", root
  125          plan.warnings.append(f"Camera frame {camera_frame} hangs under {root}, which is not on the {body}: "
  126                               f"{root} is placed so that {camera_frame} lands on the URDF head camera mount")
  127      published = [what for what, on in (("head joints from /low_state", plan.head_joints),
  128                                         ("the URDF head camera mount", plan.camera_mount)) if on]
  129      if plan.bridge == "identity":
  130          published.append(f"{camera_frame} as the URDF camera frame")
  131      plan.detail = "Published: " + ", ".join(published) if published else "Nothing missing"
  132      return plan
  133  
  134  
  135  def imu_frame_for(parents: Mapping[str, str], imu_frame: str, body: str = BODY_LINK) -> tuple[str, Optional[str]]:
  136      """The frame the robot's IMU messages are relayed in, and a warning when it had to be assumed.
  137  
  138      The T2's IMU sits at the trunk origin, aligned with it (MuJoCo model, ``<site name="imu">``);
  139      an IMU frame that the robot's /tf does not connect to the trunk is taken as the trunk.
  140      """
  141      if not imu_frame:
  142          return body, f"The robot's IMU messages have no frame: taken as the {body}"
  143      if connected(parents, imu_frame, body):
  144          return imu_frame, None
  145      return body, f"IMU frame {imu_frame} is not on the robot's /tf: taken as the {body} (the T2's IMU is at the trunk origin)"
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Decisions of the T2 mapping node that need no ROS (unit-tested in tests/test_mapping_planning.py). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | * ``ClockMap``: ``/low_state`` has no header, so its IMU and joint angles are | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | stamped from their arrival time in the robot's clock, estimated from the | Statement / continuation | Contributes stamped from their arrival time in the robot's clock, estimated from the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | camera's stamps (the robot and this computer may not share a clock). | Statement / continuation | Contributes camera's stamps (the robot and this computer may not share a clock). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | * ``plan_tf``: the robot may publish its own ``/tf``. Only what is missing to | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | connect the camera's frame to the trunk is published, never a second parent | Statement / continuation | Contributes connect the camera's frame to the trunk is published, never a second parent to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | for a frame the robot already places. | Statement / continuation | Contributes for a frame the robot already places. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | * ``imu_frame_for``: the frame the IMU is relayed in. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from collections import deque | Python import | from collections import deque | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from dataclasses import dataclass, field | Python import | from dataclasses import dataclass, field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from typing import Mapping, Optional | Python import | from typing import Mapping, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from mapping.kinematics import BODY_LINK, CAMERA_LINK, HEAD_PITCH_LINK | Python import | from mapping.kinematics import BODY_LINK, CAMERA_LINK, HEAD_PITCH_LINK | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | # Clocks closer than this are taken as the same clock (NTP-synchronised robot and computer). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 21 | SYNC_TOLERANCE_S = 0.25 | Assignment / annotation | Updates SYNC_TOLERANCE_S from 0.25. | Evaluated in module / file scope; state changes may affect later calls. | SYNC_TOLERANCE_S |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | class ClockMap: | Class definition | Binds ClockMap with bases object. | Class body is evaluated when the definition is reached. | ClockMap |
| 25 | """Robot time of a local arrival time, from (stamp, arrival) pairs of a stamped robot topic. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | Arrivals are on this computer's monotonic clock: its wall clock can step (WSL corrects | Statement / continuation | Contributes Arrivals are on this computer's monotonic clock: its wall clock can step (WSL corrects to the surrounding expression, declaration or configuration. | Interpreted in ClockMap; effects depend on adjacent lines. | Enclosing construct |
| 28 | its clock by ~0.5 s steps), the monotonic clock never does. ``arrival - stamp`` is | Statement / continuation | Contributes its clock by ~0.5 s steps), the monotonic clock never does. ``arrival - stamp`` is to the surrounding expression, declaration or configuration. | Interpreted in ClockMap; effects depend on adjacent lines. | Enclosing construct |
| 29 | the clock difference plus the transport latency; a low percentile over a recent | Statement / continuation | Contributes the clock difference plus the transport latency; a low percentile over a recent to the surrounding expression, declaration or configuration. | Interpreted in ClockMap; effects depend on adjacent lines. | Enclosing construct |
| 30 | window estimates it (the minimum would keep a single outlier for the whole window). | Statement / continuation | Contributes window estimates it (the minimum would keep a single outlier for the whole window). to the surrounding expression, declaration or configuration. | Interpreted in ClockMap; effects depend on adjacent lines. | Enclosing construct |
| 31 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in ClockMap; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | PERCENTILE = 0.1 | Assignment / annotation | Updates PERCENTILE from 0.1. | Evaluated in ClockMap; state changes may affect later calls. | PERCENTILE |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | def __init__(self, window: int = 60, tolerance_s: float = SYNC_TOLERANCE_S) -&gt; None: | Function definition | Binds __init__ with arguments self, window: int=60, tolerance_s: float=SYNC_TOLERANCE_S . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 36 | self._diffs: deque[float] = deque(maxlen=window) | Assignment / annotation | Updates self._diffs from deque(maxlen=window). | Evaluated in ClockMap.__init__; state changes may affect later calls. | self._diffs |
| 37 | self._tolerance = tolerance_s | Assignment / annotation | Updates self._tolerance from tolerance_s. | Evaluated in ClockMap.__init__; state changes may affect later calls. | self._tolerance |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | def observe(self, stamp_s: float, arrival_s: float) -&gt; None: | Function definition | Binds observe with arguments self, stamp_s: float, arrival_s: float . | Defines the callable during module or class initialization; body runs on invocation. | observe |
| 40 | if stamp_s &gt; 0.0: | Conditional | Checks stamp_s &gt; 0.0. | Only the matching branch executes in ClockMap.observe. | Branch body |
| 41 | self._diffs.append(arrival_s - stamp_s) | Function or method call | Applies self._diffs.append to arrival_s - stamp_s. | Runs when ClockMap.observe reaches the expression. | self._diffs.append |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in ClockMap; effects depend on adjacent lines. | Enclosing construct |
| 44 | def offset_s(self) -&gt; Optional[float]: | Function definition | Binds offset_s with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | offset_s |
| 45 | """Arrival clock minus robot clock (latency included); None before the first stamp.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 46 | if not self._diffs: | Conditional | Checks not self._diffs. | Only the matching branch executes in ClockMap.offset_s. | Branch body |
| 47 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 48 | ordered = sorted(self._diffs) | Assignment / annotation | Updates ordered from sorted(self._diffs). | Evaluated in ClockMap.offset_s; state changes may affect later calls. | ordered |
| 49 | return ordered[int(self.PERCENTILE * (len(ordered) - 1))] | Return | Exits with ordered[int(self.PERCENTILE * (len(ordered) - 1))]. | Control and any result return to the caller. | Caller |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | def robot_time(self, arrival_s: float) -&gt; Optional[float]: | Function definition | Binds robot_time with arguments self, arrival_s: float . | Defines the callable during module or class initialization; body runs on invocation. | robot_time |
| 52 | offset = self.offset_s | Assignment / annotation | Updates offset from self.offset_s. | Evaluated in ClockMap.robot_time; state changes may affect later calls. | offset |
| 53 | return None if offset is None else arrival_s - offset | Return | Exits with None if offset is None else arrival_s - offset. | Control and any result return to the caller. | Caller |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | def wall_offset_s(self, wall_minus_arrival_clock: float) -&gt; Optional[float]: | Function definition | Binds wall_offset_s with arguments self, wall_minus_arrival_clock: float . | Defines the callable during module or class initialization; body runs on invocation. | wall_offset_s |
| 56 | """This computer's wall clock minus the robot's clock (latency included).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 57 | offset = self.offset_s | Assignment / annotation | Updates offset from self.offset_s. | Evaluated in ClockMap.wall_offset_s; state changes may affect later calls. | offset |
| 58 | return None if offset is None else offset + wall_minus_arrival_clock | Return | Exits with None if offset is None else offset + wall_minus_arrival_clock. | Control and any result return to the caller. | Caller |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | def mode(self, wall_minus_arrival_clock: float) -&gt; str: | Function definition | Binds mode with arguments self, wall_minus_arrival_clock: float . | Defines the callable during module or class initialization; body runs on invocation. | mode |
| 61 | """"synced" when the robot's clock agrees with this computer's wall clock, else "offset".""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 62 | offset = self.wall_offset_s(wall_minus_arrival_clock) | Assignment / annotation | Updates offset from self.wall_offset_s(wall_minus_arrival_clock). | Evaluated in ClockMap.mode; state changes may affect later calls. | offset |
| 63 | if offset is None: | Conditional | Checks offset is None. | Only the matching branch executes in ClockMap.mode. | Branch body |
| 64 | return "unknown" | Return | Exits with 'unknown'. | Control and any result return to the caller. | Caller |
| 65 | return "synced" if abs(offset) &lt; self._tolerance else "offset" | Return | Exits with 'synced' if abs(offset) &lt; self._tolerance else 'offset'. | Control and any result return to the caller. | Caller |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | def ancestors(parents: Mapping[str, str], frame: str) -&gt; list[str]: | Function definition | Binds ancestors with arguments parents: Mapping[str, str], frame: str . | Defines the callable during module or class initialization; body runs on invocation. | ancestors |
| 69 | """``frame``'s parents up to the root of its tree (cycles stop the walk).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 70 | out: list[str] = [] | Assignment / annotation | Updates out from []. | Evaluated in ancestors; state changes may affect later calls. | out |
| 71 | seen = {frame} | Assignment / annotation | Updates seen from {frame}. | Evaluated in ancestors; state changes may affect later calls. | seen |
| 72 | while frame in parents: | Conditional loop | Repeats while frame in parents is true. | Runs until the guard changes or control exits. | Loop body |
| 73 | frame = parents[frame] | Assignment / annotation | Updates frame from parents[frame]. | Evaluated in ancestors; state changes may affect later calls. | frame |
| 74 | if frame in seen: | Conditional | Checks frame in seen. | Only the matching branch executes in ancestors. | Branch body |
| 75 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in ancestors; effects depend on adjacent lines. | Enclosing construct |
| 76 | out.append(frame) | Function or method call | Applies out.append to frame. | Runs when ancestors reaches the expression. | out.append |
| 77 | seen.add(frame) | Function or method call | Applies seen.add to frame. | Runs when ancestors reaches the expression. | seen.add |
| 78 | return out | Return | Exits with out. | Control and any result return to the caller. | Caller |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | def connected(parents: Mapping[str, str], frame: str, body: str) -&gt; bool: | Function definition | Binds connected with arguments parents: Mapping[str, str], frame: str, body: str . | Defines the callable during module or class initialization; body runs on invocation. | connected |
| 82 | return frame == body or body in ancestors(parents, frame) | Return | Exits with frame == body or body in ancestors(parents, frame). | Control and any result return to the caller. | Caller |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | @dataclass | Statement / continuation | Contributes @dataclass to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | class TfPlan: | Class definition | Binds TfPlan with bases object. | Class body is evaluated when the definition is reached. | TfPlan |
| 87 | """What the mapping node publishes so that RTAB-Map finds ground -&gt; trunk -&gt; camera.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | camera_frame: str | Assignment / annotation | Updates camera_frame from (annotation only). | Evaluated in TfPlan; state changes may affect later calls. | camera_frame |
| 90 | # The ground frame is the trunk's parent (ground &lt;- trunk), so the odometry can be published as | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 91 | # odom &lt;- ground: only when the robot's /tf gives the trunk no parent. Otherwise it is a leaf | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 92 | # (trunk &lt;- ground) and RTAB-Map reads the odometry from its topic alone. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 93 | ground_parent: bool = True | Assignment / annotation | Updates ground_parent from True. | Evaluated in TfPlan; state changes may affect later calls. | ground_parent |
| 94 | # trunk &lt;- head_yaw_link &lt;- head_pitch_link from the head joint angles. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 95 | head_joints: bool = False | Assignment / annotation | Updates head_joints from False. | Evaluated in TfPlan; state changes may affect later calls. | head_joints |
| 96 | # head_pitch_link &lt;- head_booster_stereo_rgb_link (the URDF's fixed camera mount). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 97 | camera_mount: bool = False | Assignment / annotation | Updates camera_mount from False. | Evaluated in TfPlan; state changes may affect later calls. | camera_mount |
| 98 | # head_booster_stereo_rgb_link &lt;- the camera's own frame: "identity" (the image's frame is the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 99 | # URDF camera frame under another name) or "invert" (the image frame hangs under its own root, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 100 | # e.g. a camera driver's camera_link: the root is placed so that the image frame lands on the mount). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 101 | bridge: Optional[str] = None | Assignment / annotation | Updates bridge from None. | Evaluated in TfPlan; state changes may affect later calls. | bridge |
| 102 | bridge_child: Optional[str] = None | Assignment / annotation | Updates bridge_child from None. | Evaluated in TfPlan; state changes may affect later calls. | bridge_child |
| 103 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in TfPlan; state changes may affect later calls. | detail |
| 104 | warnings: list[str] = field(default_factory=list) | Assignment / annotation | Updates warnings from field(default_factory=list). | Evaluated in TfPlan; state changes may affect later calls. | warnings |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | def plan_tf(parents: Mapping[str, str], camera_frame: str, body: str = BODY_LINK) -&gt; TfPlan: | Function definition | Binds plan_tf with arguments parents: Mapping[str, str], camera_frame: str, body: str=BODY_LINK . | Defines the callable during module or class initialization; body runs on invocation. | plan_tf |
| 108 | """``parents``: child -&gt; parent of every transform other nodes (the robot) publish.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 109 | plan = TfPlan(camera_frame=camera_frame, ground_parent=body not in parents) | Assignment / annotation | Updates plan from TfPlan(camera_frame=camera_frame, ground_parent=body not in parents). | Evaluated in plan_tf; state changes may affect later calls. | plan |
| 110 | if not plan.ground_parent: | Conditional | Checks not plan.ground_parent. | Only the matching branch executes in plan_tf. | Branch body |
| 111 | plan.warnings.append(f"The robot's /tf gives the {body} a parent ({parents[body]}): the ground frame hangs under the " | Function or method call | Applies plan.warnings.append to f"The robot's /tf gives the {body} a parent ({parents[body]}): the ground frame hangs under the {body} and the visual odometry is not published …. | Runs when plan_tf reaches the expression. | plan.warnings.append |
| 112 | f"{body} and the visual odometry is not published as TF") | Statement / continuation | Contributes f"{body} and the visual odometry is not published as TF") to the surrounding expression, declaration or configuration. | Interpreted in plan_tf; effects depend on adjacent lines. | Enclosing construct |
| 113 | if connected(parents, camera_frame, body): | Conditional | Checks connected(parents, camera_frame, body). | Only the matching branch executes in plan_tf. | Branch body |
| 114 | plan.detail = f"The robot's /tf places the camera frame {camera_frame} on the {body}" | Assignment / annotation | Updates plan.detail from f"The robot's /tf places the camera frame {camera_frame} on the {body}". | Evaluated in plan_tf; state changes may affect later calls. | plan.detail |
| 115 | return plan | Return | Exits with plan. | Control and any result return to the caller. | Caller |
| 116 | plan.head_joints = not connected(parents, HEAD_PITCH_LINK, body) | Assignment / annotation | Updates plan.head_joints from not connected(parents, HEAD_PITCH_LINK, body). | Evaluated in plan_tf; state changes may affect later calls. | plan.head_joints |
| 117 | plan.camera_mount = not connected(parents, CAMERA_LINK, body) | Assignment / annotation | Updates plan.camera_mount from not connected(parents, CAMERA_LINK, body). | Evaluated in plan_tf; state changes may affect later calls. | plan.camera_mount |
| 118 | if camera_frame == CAMERA_LINK: | Conditional | Checks camera_frame == CAMERA_LINK. | Only the matching branch executes in plan_tf. | Branch body |
| 119 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 | elif camera_frame not in parents: | Conditional | Checks camera_frame not in parents. | Only the matching branch executes in plan_tf. | Branch body |
| 121 | plan.bridge, plan.bridge_child = "identity", camera_frame | Assignment / annotation | Updates (plan.bridge, plan.bridge_child) from ('identity', camera_frame). | Evaluated in plan_tf; state changes may affect later calls. | (plan.bridge, plan.bridge_child) |
| 122 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in plan_tf; effects depend on adjacent lines. | Enclosing construct |
| 123 | root = ancestors(parents, camera_frame)[-1] | Assignment / annotation | Updates root from ancestors(parents, camera_frame)[-1]. | Evaluated in plan_tf; state changes may affect later calls. | root |
| 124 | plan.bridge, plan.bridge_child = "invert", root | Assignment / annotation | Updates (plan.bridge, plan.bridge_child) from ('invert', root). | Evaluated in plan_tf; state changes may affect later calls. | (plan.bridge, plan.bridge_child) |
| 125 | plan.warnings.append(f"Camera frame {camera_frame} hangs under {root}, which is not on the {body}: " | Function or method call | Applies plan.warnings.append to f'Camera frame {camera_frame} hangs under {root}, which is not on the {body}: {root} is placed so that {camera_frame} lands on the URDF head cam…. | Runs when plan_tf reaches the expression. | plan.warnings.append |
| 126 | f"{root} is placed so that {camera_frame} lands on the URDF head camera mount") | Statement / continuation | Contributes f"{root} is placed so that {camera_frame} lands on the URDF head camera mount") to the surrounding expression, declaration or configuration. | Interpreted in plan_tf; effects depend on adjacent lines. | Enclosing construct |
| 127 | published = [what for what, on in (("head joints from /low_state", plan.head_joints), | Assignment / annotation | Updates published from [what for what, on in (('head joints from /low_state', plan.head_joints), ('the URDF head camera mount', plan.camera_mount)) if on]. | Evaluated in plan_tf; state changes may affect later calls. | published |
| 128 | ("the URDF head camera mount", plan.camera_mount)) if on] | Statement / continuation | Contributes ("the URDF head camera mount", plan.camera_mount)) if on] to the surrounding expression, declaration or configuration. | Interpreted in plan_tf; effects depend on adjacent lines. | Enclosing construct |
| 129 | if plan.bridge == "identity": | Conditional | Checks plan.bridge == 'identity'. | Only the matching branch executes in plan_tf. | Branch body |
| 130 | published.append(f"{camera_frame} as the URDF camera frame") | Function or method call | Applies published.append to f'{camera_frame} as the URDF camera frame'. | Runs when plan_tf reaches the expression. | published.append |
| 131 | plan.detail = "Published: " + ", ".join(published) if published else "Nothing missing" | Assignment / annotation | Updates plan.detail from 'Published: ' + ', '.join(published) if published else 'Nothing missing'. | Evaluated in plan_tf; state changes may affect later calls. | plan.detail |
| 132 | return plan | Return | Exits with plan. | Control and any result return to the caller. | Caller |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | def imu_frame_for(parents: Mapping[str, str], imu_frame: str, body: str = BODY_LINK) -&gt; tuple[str, Optional[str]]: | Function definition | Binds imu_frame_for with arguments parents: Mapping[str, str], imu_frame: str, body: str=BODY_LINK . | Defines the callable during module or class initialization; body runs on invocation. | imu_frame_for |
| 136 | """The frame the robot's IMU messages are relayed in, and a warning when it had to be assumed. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | The T2's IMU sits at the trunk origin, aligned with it (MuJoCo model, ``&lt;site name="imu"&gt;``); | Statement / continuation | Contributes The T2's IMU sits at the trunk origin, aligned with it (MuJoCo model, ``&lt;site name="imu"&gt;``); to the surrounding expression, declaration or configuration. | Interpreted in imu_frame_for; effects depend on adjacent lines. | Enclosing construct |
| 139 | an IMU frame that the robot's /tf does not connect to the trunk is taken as the trunk. | Statement / continuation | Contributes an IMU frame that the robot's /tf does not connect to the trunk is taken as the trunk. to the surrounding expression, declaration or configuration. | Interpreted in imu_frame_for; effects depend on adjacent lines. | Enclosing construct |
| 140 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in imu_frame_for; effects depend on adjacent lines. | Enclosing construct |
| 141 | if not imu_frame: | Conditional | Checks not imu_frame. | Only the matching branch executes in imu_frame_for. | Branch body |
| 142 | return body, f"The robot's IMU messages have no frame: taken as the {body}" | Return | Exits with (body, f"The robot's IMU messages have no frame: taken as the {body}"). | Control and any result return to the caller. | Caller |
| 143 | if connected(parents, imu_frame, body): | Conditional | Checks connected(parents, imu_frame, body). | Only the matching branch executes in imu_frame_for. | Branch body |
| 144 | return imu_frame, None | Return | Exits with (imu_frame, None). | Control and any result return to the caller. | Caller |
| 145 | return body, f"IMU frame {imu_frame} is not on the robot's /tf: taken as the {body} (the T2's IMU is at the trunk origin)" | Return | Exits with (body, f"IMU frame {imu_frame} is not on the robot's /tf: taken as the {body} (the T2's IMU is at the trunk origin)"). | Control and any result return to the caller. | Caller |

<a id="f-96efe385202f5a"></a>

#### 10.371 Booster_T2/dashboard/backend/mapping/t2_mapping_node.py

- Package and format — · python · dashboard Python service. 424 lines.
- Role The Booster T2's inputs for RTAB-Map, and the mapping status for the dashboard..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/mapping/kinematics.py](#f-38f82adbfa38f9), [Booster_T2/dashboard/backend/mapping/planning.py](#f-e4de8119e1876e).
- Referenced by No incoming static filename match.
- Definitions Rate L67, stamp_msg L89, stamp_s L94, tf_msg L98, from_tf L108, finite L113, r L117, _int L121, T2MappingNode L125, main L410, __init__ L70, tick L74, hz L80, age L85, __init__ L126, on_tf L207, on_camera_info L221, on_robot_imu L229, on_low_state L241, tick L283, on_odom L323, on_odom_info L333, on_info L342, on_path L357, pose L364, publish_status L375.

**Original source with line numbers**

```python
    1  """The Booster T2's inputs for RTAB-Map, and the mapping status for the dashboard.
    2  
    3  Runs inside the mapping launch (``python3 -m mapping.t2_mapping_node``), in
    4  the namespace of the RTAB-Map nodes (``/booster_t2/mapping``). Reads only:
    5  
    6  * inputs: publishes ``imu`` for RTAB-Map (the robot's ``/imu/data`` relayed, or
    7    ``/low_state``'s IMU converted when the robot has none), and the TF RTAB-Map
    8    needs and the robot's ``/tf`` lacks (``mapping.planning.plan_tf``): the
    9    ground frame, the head joints, the head camera mount, and the visual
   10    odometry (odom <- ground);
   11  * status: ``status`` (std_msgs/String, JSON, 2 Hz) with the inputs, the TF
   12    decisions, odometry, SLAM statistics, the robot's pose in the map and the
   13    optimised trajectory, so the dashboard reads one small topic.
   14  
   15  Nothing is published before the camera's clock and the robot's /tf have been
   16  observed for ``plan_wait_s`` (RTAB-Map's odometry waits for the IMU).
   17  ``/low_state`` (up to 500 Hz on the robot) is received serialised and only the
   18  samples published (``rate_hz``) are decoded.
   19  """
   20  
   21  from __future__ import annotations
   22  
   23  import json
   24  import math
   25  import sys
   26  import time
   27  from collections import deque
   28  from pathlib import Path as FsPath
   29  from typing import Any, Optional
   30  
   31  import rclpy
   32  import rclpy.executors
   33  import tf2_ros
   34  from builtin_interfaces.msg import Time as TimeMsg
   35  from geometry_msgs.msg import TransformStamped
   36  from nav_msgs.msg import Odometry, Path
   37  from rclpy.node import Node
   38  from rclpy.qos import DurabilityPolicy, HistoryPolicy, QoSProfile, ReliabilityPolicy, qos_profile_sensor_data
   39  from rclpy.serialization import deserialize_message
   40  from rclpy.time import Time
   41  from sensor_msgs.msg import CameraInfo, Imu
   42  from std_msgs.msg import String
   43  from tf2_msgs.msg import TFMessage
   44  
   45  from mapping.kinematics import (
   46      BODY_LINK,
   47      CAMERA_LINK,
   48      DEFAULT_URDF,
   49      HEAD_PITCH_LINK,
   50      HEAD_YAW_LINK,
   51      T2Kinematics,
   52      Transform,
   53      quaternion_matrix,
   54      rpy_matrix,
   55      yaw_of,
   56  )
   57  from mapping.planning import ClockMap, TfPlan, imu_frame_for, plan_tf
   58  
   59  PATH_POINTS_MAX = 1500
   60  RATE_WINDOW_S = 2.0
   61  # Robot IMU messages needed in the planning window to use the robot's /imu/data.
   62  ROBOT_IMU_MIN = 5
   63  IDENTITY_COV = [0.01, 0.0, 0.0, 0.0, 0.01, 0.0, 0.0, 0.0, 0.01]
   64  ACC_COV = [0.1, 0.0, 0.0, 0.0, 0.1, 0.0, 0.0, 0.0, 0.1]
   65  
   66  
   67  class Rate:
   68      """Messages per second over the last ``RATE_WINDOW_S`` (monotonic times)."""
   69  
   70      def __init__(self) -> None:
   71          self.times: deque[float] = deque()
   72          self.last: Optional[float] = None
   73  
   74      def tick(self, now: float) -> None:
   75          self.last = now
   76          self.times.append(now)
   77          while self.times and now - self.times[0] > RATE_WINDOW_S:
   78              self.times.popleft()
   79  
   80      def hz(self, now: float) -> Optional[float]:
   81          if self.last is None:
   82              return None
   83          return round(sum(1 for t in self.times if now - t <= RATE_WINDOW_S) / RATE_WINDOW_S, 1)
   84  
   85      def age(self, now: float) -> Optional[float]:
   86          return None if self.last is None else round(now - self.last, 2)
   87  
   88  
   89  def stamp_msg(seconds: float) -> TimeMsg:
   90      sec = math.floor(seconds)
   91      return TimeMsg(sec=int(sec), nanosec=min(999_999_999, int((seconds - sec) * 1e9)))
   92  
   93  
   94  def stamp_s(stamp: Any) -> float:
   95      return stamp.sec + stamp.nanosec * 1e-9
   96  
   97  
   98  def tf_msg(parent: str, child: str, t: Transform, stamp: TimeMsg) -> TransformStamped:
   99      m = TransformStamped()
  100      m.header.stamp = stamp
  101      m.header.frame_id = parent
  102      m.child_frame_id = child
  103      m.transform.translation.x, m.transform.translation.y, m.transform.translation.z = t.translation
  104      m.transform.rotation.x, m.transform.rotation.y, m.transform.rotation.z, m.transform.rotation.w = t.quaternion
  105      return m
  106  
  107  
  108  def from_tf(m: Any) -> Transform:
  109      q, p = m.rotation, m.translation
  110      return Transform(quaternion_matrix(q.x, q.y, q.z, q.w), (p.x, p.y, p.z))
  111  
  112  
  113  def finite(*values: float) -> bool:
  114      return all(math.isfinite(v) for v in values)
  115  
  116  
  117  def r(value: Optional[float], digits: int = 3) -> Optional[float]:
  118      return None if value is None or not math.isfinite(value) else round(value, digits)
  119  
  120  
  121  def _int(value: Optional[float]) -> Optional[int]:
  122      return None if value is None or not math.isfinite(value) else int(value)
  123  
  124  
  125  class T2MappingNode(Node):
  126      def __init__(self) -> None:
  127          super().__init__("t2_mapping")
  128          p = self.declare_parameter
  129          self.camera_info_topic = p("camera_info_topic", "").value
  130          self.low_state_topic = p("low_state_topic", "/low_state").value
  131          self.robot_imu_topic = p("robot_imu_topic", "/imu/data").value
  132          self.imu_source_param = p("imu_source", "auto").value  # auto | robot | low_state
  133          self.body = p("body_frame", BODY_LINK).value
  134          self.ground = p("ground_frame", "t2_ground").value
  135          self.odom_frame = p("odom_frame", "t2_vo_odom").value
  136          self.map_frame = p("map_frame", "map").value
  137          self.rate_hz = float(p("rate_hz", 50.0).value)
  138          self.plan_wait_s = float(p("plan_wait_s", 3.0).value)
  139          self.kin = T2Kinematics(FsPath(p("urdf_path", str(DEFAULT_URDF)).value))
  140  
  141          # Arrival times are monotonic (the wall clock can step); ROS stamps are robot time.
  142          self.clock = ClockMap()
  143          self.started = time.monotonic()
  144          self.errors: list[str] = []
  145          # child -> parent of every transform other nodes (the robot, RTAB-Map) publish.
  146          self.others: dict[str, str] = {}
  147          self.own: set[str] = set()
  148          self.plan: Optional[TfPlan] = None
  149          self.imu_source: Optional[str] = None  # "robot" | "low_state" once decided
  150          self.imu_frame = self.body
  151          self.imu_warning: Optional[str] = None
  152          self.camera: dict[str, Any] = {}
  153          self.first_camera: Optional[float] = None
  154          self.rates = {k: Rate() for k in ("camera_info", "low_state", "robot_imu", "imu_out", "odom", "odom_info", "info")}
  155          self.robot_imu_valid = 0
  156          self.robot_imu_frame = ""
  157          self.last_pub = 0.0
  158          self.body_state: dict[str, Any] = {}
  159          self.odom: Optional[tuple[str, Transform, bool]] = None
  160          self.map_to_odom: Optional[Transform] = None
  161          self.odom_info: dict[str, Any] = {}
  162          self.lost_events = 0
  163          self.was_lost = False
  164          self.slam: dict[str, Any] = {}
  165          self.loop_closures = 0
  166          self.proximity = 0
  167          self.path: list[list[float]] = []
  168  
  169          # Fed from the /tf subscriptions until the plan is made (no Python TransformListener at run time).
  170          self.tf_buffer: Optional[tf2_ros.Buffer] = tf2_ros.Buffer()
  171          self.tf_pub = tf2_ros.TransformBroadcaster(self)
  172          self.static_pub = tf2_ros.StaticTransformBroadcaster(self)
  173  
  174          sensor = qos_profile_sensor_data
  175          latched = QoSProfile(depth=100, history=HistoryPolicy.KEEP_LAST, reliability=ReliabilityPolicy.RELIABLE,
  176                               durability=DurabilityPolicy.TRANSIENT_LOCAL)
  177          self.create_subscription(TFMessage, "/tf", lambda m: self.on_tf(m, False), QoSProfile(depth=100))
  178          self.create_subscription(TFMessage, "/tf_static", lambda m: self.on_tf(m, True), latched)
  179          if self.camera_info_topic:
  180              self.create_subscription(CameraInfo, self.camera_info_topic, self.on_camera_info, sensor)
  181          else:
  182              self.errors.append("No camera_info topic was given")
  183          self.create_subscription(Imu, self.robot_imu_topic, self.on_robot_imu, sensor)
  184          self.low_state_type: Any = None
  185          try:
  186              from booster_interface.msg import LowState  # the robot's state (ros2_ws/install must be sourced)
  187  
  188              self.low_state_type = LowState
  189              self.create_subscription(LowState, self.low_state_topic, self.on_low_state, sensor, raw=True)
  190          except ImportError as exc:
  191              self.errors.append(f"booster_interface not importable ({exc}): no IMU or joints from {self.low_state_topic}")
  192  
  193          from rtabmap_msgs.msg import Info, OdomInfo
  194  
  195          self.create_subscription(Odometry, "odom", self.on_odom, 10)
  196          self.create_subscription(OdomInfo, "odom_info_lite", self.on_odom_info, 10)
  197          self.create_subscription(Info, "info", self.on_info, 10)
  198          self.create_subscription(Path, "mapPath", self.on_path, QoSProfile(depth=1, reliability=ReliabilityPolicy.RELIABLE))
  199  
  200          self.imu_pub = self.create_publisher(Imu, "imu", 50)
  201          self.status_pub = self.create_publisher(String, "status", 1)
  202          self.create_timer(0.1, self.tick)
  203          self.create_timer(1.0 / max(0.5, float(p("status_hz", 2.0).value)), self.publish_status)
  204  
  205      # ---- inputs ----------------------------------------------------------------------------
  206  
  207      def on_tf(self, msg: TFMessage, static: bool) -> None:
  208          for t in msg.transforms:
  209              child, parent = t.child_frame_id.lstrip("/"), t.header.frame_id.lstrip("/")
  210              if child == self.odom_frame and parent == self.map_frame:
  211                  self.map_to_odom = from_tf(t.transform)
  212              if not child or child in self.own:
  213                  continue
  214              self.others[child] = parent
  215              if self.tf_buffer is not None:
  216                  if static:
  217                      self.tf_buffer.set_transform_static(t, "robot")
  218                  else:
  219                      self.tf_buffer.set_transform(t, "robot")
  220  
  221      def on_camera_info(self, msg: CameraInfo) -> None:
  222          now = time.monotonic()
  223          self.clock.observe(stamp_s(msg.header.stamp), now)
  224          self.rates["camera_info"].tick(now)
  225          self.camera = {"frame": msg.header.frame_id.lstrip("/"), "width": int(msg.width), "height": int(msg.height)}
  226          if self.first_camera is None:
  227              self.first_camera = now
  228  
  229      def on_robot_imu(self, msg: Imu) -> None:
  230          now = time.monotonic()
  231          self.rates["robot_imu"].tick(now)
  232          self.robot_imu_frame = msg.header.frame_id.lstrip("/")
  233          q = msg.orientation
  234          if msg.orientation_covariance[0] >= 0.0 and finite(q.x, q.y, q.z, q.w) and (q.x or q.y or q.z or q.w):
  235              self.robot_imu_valid += 1
  236          if self.imu_source == "robot":
  237              msg.header.frame_id = self.imu_frame
  238              self.imu_pub.publish(msg)
  239              self.rates["imu_out"].tick(now)
  240  
  241      def on_low_state(self, data: bytes) -> None:
  242          now = time.monotonic()
  243          self.rates["low_state"].tick(now)
  244          if now - self.last_pub < 0.9 / self.rate_hz:  # a little early is fine: the robot's rate jitters
  245              return
  246          self.last_pub = now
  247          msg = deserialize_message(data, self.low_state_type)
  248          imu = msg.imu_state
  249          rpy, gyro, acc = [float(v) for v in imu.rpy], [float(v) for v in imu.gyro], [float(v) for v in imu.acc]
  250          if not finite(*rpy):
  251              return
  252          motors = list(msg.motor_state_serial) or list(msg.motor_state_parallel)
  253          angles = self.kin.angles([float(m.q) for m in motors])
  254          roll, pitch = rpy[0], rpy[1]
  255          self.body_state = {"roll": roll, "pitch": pitch, "angles": angles, "joints": len(motors),
  256                             "height": self.kin.height(angles, roll, pitch)}
  257          stamp = self.clock.robot_time(now)
  258          if self.plan is None or stamp is None:
  259              return
  260          st = stamp_msg(stamp)
  261          ground = self.kin.ground(angles, roll, pitch)
  262          links = [tf_msg(self.ground, self.body, ground.inverse(), st) if self.plan.ground_parent
  263                   else tf_msg(self.body, self.ground, ground, st)]
  264          if self.plan.head_joints:
  265              links += [tf_msg(link.parent, link.child, link.transform, st) for link in self.kin.head_links(angles)]
  266          self.tf_pub.sendTransform(links)
  267          if self.imu_source == "low_state" and finite(*gyro, *acc):
  268              out = Imu()
  269              out.header.stamp = st
  270              out.header.frame_id = self.body
  271              q = Transform(rpy_matrix(roll, pitch, rpy[2])).quaternion
  272              out.orientation.x, out.orientation.y, out.orientation.z, out.orientation.w = q
  273              out.angular_velocity.x, out.angular_velocity.y, out.angular_velocity.z = gyro
  274              out.linear_acceleration.x, out.linear_acceleration.y, out.linear_acceleration.z = acc
  275              out.orientation_covariance = IDENTITY_COV
  276              out.angular_velocity_covariance = IDENTITY_COV
  277              out.linear_acceleration_covariance = ACC_COV
  278              self.imu_pub.publish(out)
  279              self.rates["imu_out"].tick(now)
  280  
  281      # ---- the TF plan -------------------------------------------------------------------------
  282  
  283      def tick(self) -> None:
  284          if self.plan is not None or self.first_camera is None or time.monotonic() - self.first_camera < self.plan_wait_s:
  285              return
  286          plan = plan_tf(self.others, self.camera.get("frame") or CAMERA_LINK, self.body)
  287          statics: list[TransformStamped] = []
  288          zero = stamp_msg(0.0)
  289          if plan.camera_mount:
  290              mount = self.kin.camera_link()
  291              statics.append(tf_msg(mount.parent, mount.child, mount.transform, zero))
  292          if plan.bridge == "identity":
  293              statics.append(tf_msg(CAMERA_LINK, plan.bridge_child, Transform(), zero))
  294          elif plan.bridge == "invert":
  295              try:
  296                  t = self.tf_buffer.lookup_transform(plan.bridge_child, plan.camera_frame, Time())  # type: ignore[union-attr]
  297              except tf2_ros.TransformException:
  298                  return  # the robot's camera transforms are not in the buffer yet: try again
  299              statics.append(tf_msg(CAMERA_LINK, plan.bridge_child, from_tf(t.transform).inverse(), zero))
  300          source = self.imu_source_param
  301          if source == "auto":
  302              source = "robot" if self.robot_imu_valid >= ROBOT_IMU_MIN else "low_state"
  303          if source == "robot":
  304              self.imu_frame, self.imu_warning = imu_frame_for(self.others, self.robot_imu_frame, self.body)
  305          self.own = {self.ground} | {m.child_frame_id for m in statics}
  306          if plan.ground_parent:
  307              self.own.add(self.body)
  308          if plan.head_joints:
  309              self.own |= {HEAD_YAW_LINK, HEAD_PITCH_LINK}
  310          for child in self.own:
  311              self.others.pop(child, None)
  312          if statics:
  313              self.static_pub.sendTransform(statics)
  314          self.imu_source = source
  315          self.plan = plan
  316          self.tf_buffer = None
  317          self.get_logger().info(f"TF plan: {plan.detail}; IMU from {source} ({self.imu_frame})")
  318          for warning in plan.warnings + ([self.imu_warning] if self.imu_warning else []):
  319              self.get_logger().warning(warning)
  320  
  321      # ---- monitor ---------------------------------------------------------------------------
  322  
  323      def on_odom(self, msg: Odometry) -> None:
  324          self.rates["odom"].tick(time.monotonic())
  325          lost = msg.pose.covariance[0] >= 9999.0
  326          o, q = msg.pose.pose.position, msg.pose.pose.orientation
  327          pose = Transform(quaternion_matrix(q.x, q.y, q.z, q.w), (o.x, o.y, o.z))
  328          self.odom = (msg.header.frame_id or self.odom_frame, pose, lost)
  329          if not lost and self.plan is not None and self.plan.ground_parent:
  330              # The visual odometry as TF (odom <- ground): rgbd_odometry does not publish it, the robot may own the frames.
  331              self.tf_pub.sendTransform([tf_msg(msg.header.frame_id or self.odom_frame, self.ground, pose, msg.header.stamp)])
  332  
  333      def on_odom_info(self, msg: Any) -> None:
  334          self.rates["odom_info"].tick(time.monotonic())
  335          lost = bool(msg.lost)
  336          if lost and not self.was_lost:
  337              self.lost_events += 1
  338          self.was_lost = lost
  339          self.odom_info = {"lost": lost, "inliers": int(msg.inliers), "matches": int(msg.matches), "features": int(msg.features),
  340                            "time_ms": r(float(msg.time_estimation) * 1000.0, 1)}
  341  
  342      def on_info(self, msg: Any) -> None:
  343          self.rates["info"].tick(time.monotonic())
  344          stats = dict(zip(msg.stats_keys, msg.stats_values))
  345          if msg.loop_closure_id > 0:
  346              self.loop_closures += 1
  347          if msg.proximity_detection_id > 0:
  348              self.proximity += 1
  349          self.slam = {
  350              "node_id": int(msg.ref_id),
  351              "last_loop_id": int(msg.loop_closure_id) if msg.loop_closure_id > 0 else self.slam.get("last_loop_id"),
  352              "working_memory": _int(stats.get("Memory/Working_memory_size/")),
  353              "local_graph": _int(stats.get("Memory/Local_graph_size/")),
  354              "time_ms": r(stats.get("RtabmapROS/TimeTotal/ms", stats.get("Timing/Total/ms")), 1),
  355          }
  356  
  357      def on_path(self, msg: Path) -> None:
  358          points = [[round(ps.pose.position.x, 3), round(ps.pose.position.y, 3)] for ps in msg.poses]
  359          if len(points) > PATH_POINTS_MAX:
  360              step = math.ceil(len(points) / PATH_POINTS_MAX)
  361              points = points[::step] + [points[-1]]
  362          self.path = points
  363  
  364      def pose(self) -> Optional[dict[str, Any]]:
  365          if self.odom is None or self.odom[2]:
  366              return None
  367          frame, odom_pose, _ = self.odom
  368          if self.map_to_odom is not None:
  369              pose, in_frame = self.map_to_odom * odom_pose, self.map_frame
  370          else:
  371              pose, in_frame = odom_pose, frame
  372          x, y, z = pose.translation
  373          return {"frame": in_frame, "x": r(x), "y": r(y), "z": r(z), "yaw": r(yaw_of(pose.rotation), 4)}
  374  
  375      def publish_status(self) -> None:
  376          now = time.monotonic()
  377          wall_minus_mono = time.time() - now
  378          rates = self.rates
  379          cam = self.camera
  380          plan = self.plan
  381          state = self.body_state
  382          angles = state.get("angles", {})
  383          status = {
  384              "stamp": now + wall_minus_mono,
  385              "uptime_s": round(now - self.started, 1),
  386              "errors": self.errors,
  387              "camera_info": {"topic": self.camera_info_topic, "frame": cam.get("frame"), "width": cam.get("width"), "height": cam.get("height"),
  388                              "rate_hz": rates["camera_info"].hz(now), "age_s": rates["camera_info"].age(now)},
  389              "low_state": {"topic": self.low_state_topic, "rate_hz": rates["low_state"].hz(now), "age_s": rates["low_state"].age(now),
  390                            "joints": state.get("joints")},
  391              "imu": {"source": self.imu_source, "robot_topic": self.robot_imu_topic, "frame": self.imu_frame if self.imu_source else None,
  392                      "robot_rate_hz": rates["robot_imu"].hz(now), "rate_hz": rates["imu_out"].hz(now), "age_s": rates["imu_out"].age(now),
  393                      "warning": self.imu_warning},
  394              "clock": {"mode": self.clock.mode(wall_minus_mono), "offset_s": r(self.clock.wall_offset_s(wall_minus_mono), 3)},
  395              "tf": None if plan is None else {"camera_frame": plan.camera_frame, "ground_parent": plan.ground_parent,
  396                                               "head_joints": plan.head_joints, "camera_mount": plan.camera_mount,
  397                                               "bridge": plan.bridge, "detail": plan.detail, "warnings": plan.warnings},
  398              "body": {"height_m": r(state.get("height")), "roll": r(state.get("roll")), "pitch": r(state.get("pitch")),
  399                       "head_yaw": r(angles.get(self.kin.head_yaw.name)), "head_pitch": r(angles.get(self.kin.head_pitch.name))},
  400              "odometry": {**self.odom_info, "rate_hz": rates["odom_info"].hz(now), "age_s": rates["odom_info"].age(now),
  401                           "lost_events": self.lost_events},
  402              "slam": {**self.slam, "rate_hz": rates["info"].hz(now), "age_s": rates["info"].age(now), "loop_closures": self.loop_closures,
  403                       "proximity_links": self.proximity},
  404              "pose": self.pose(),
  405              "path": self.path,
  406          }
  407          self.status_pub.publish(String(data=json.dumps(status, separators=(",", ":"))))
  408  
  409  
  410  def main(argv: Optional[list[str]] = None) -> int:
  411      rclpy.init(args=argv if argv is not None else sys.argv)
  412      node = T2MappingNode()
  413      try:
  414          rclpy.spin(node)
  415      except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException):
  416          pass
  417      finally:
  418          node.destroy_node()
  419          rclpy.try_shutdown()
  420      return 0
  421  
  422  
  423  if __name__ == "__main__":
  424      sys.exit(main())
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """The Booster T2's inputs for RTAB-Map, and the mapping status for the dashboard. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Runs inside the mapping launch (``python3 -m mapping.t2_mapping_node``), in | Statement / continuation | Contributes Runs inside the mapping launch (``python3 -m mapping.t2_mapping_node``), in to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | the namespace of the RTAB-Map nodes (``/booster_t2/mapping``). Reads only: | Statement / continuation | Contributes the namespace of the RTAB-Map nodes (``/booster_t2/mapping``). Reads only: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | * inputs: publishes ``imu`` for RTAB-Map (the robot's ``/imu/data`` relayed, or | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | ``/low_state``'s IMU converted when the robot has none), and the TF RTAB-Map | Statement / continuation | Contributes ``/low_state``'s IMU converted when the robot has none), and the TF RTAB-Map to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | needs and the robot's ``/tf`` lacks (``mapping.planning.plan_tf``): the | Statement / continuation | Contributes needs and the robot's ``/tf`` lacks (``mapping.planning.plan_tf``): the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | ground frame, the head joints, the head camera mount, and the visual | Statement / continuation | Contributes ground frame, the head joints, the head camera mount, and the visual to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | odometry (odom &lt;- ground); | Statement / continuation | Contributes odometry (odom &lt;- ground); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | * status: ``status`` (std_msgs/String, JSON, 2 Hz) with the inputs, the TF | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | decisions, odometry, SLAM statistics, the robot's pose in the map and the | Statement / continuation | Contributes decisions, odometry, SLAM statistics, the robot's pose in the map and the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | optimised trajectory, so the dashboard reads one small topic. | Statement / continuation | Contributes optimised trajectory, so the dashboard reads one small topic. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | Nothing is published before the camera's clock and the robot's /tf have been | Statement / continuation | Contributes Nothing is published before the camera's clock and the robot's /tf have been to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | observed for ``plan_wait_s`` (RTAB-Map's odometry waits for the IMU). | Statement / continuation | Contributes observed for ``plan_wait_s`` (RTAB-Map's odometry waits for the IMU). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | ``/low_state`` (up to 500 Hz on the robot) is received serialised and only the | Statement / continuation | Contributes ``/low_state`` (up to 500 Hz on the robot) is received serialised and only the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | samples published (``rate_hz``) are decoded. | Statement / continuation | Contributes samples published (``rate_hz``) are decoded. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from collections import deque | Python import | from collections import deque | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from pathlib import Path as FsPath | Python import | from pathlib import Path as FsPath | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | import rclpy.executors | Python import | import rclpy.executors | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | import tf2_ros | Python import | import tf2_ros | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 | from builtin_interfaces.msg import Time as TimeMsg | Python import | from builtin_interfaces.msg import Time as TimeMsg | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 | from geometry_msgs.msg import TransformStamped | Python import | from geometry_msgs.msg import TransformStamped | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 36 | from nav_msgs.msg import Odometry, Path | Python import | from nav_msgs.msg import Odometry, Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 37 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 38 | from rclpy.qos import DurabilityPolicy, HistoryPolicy, QoSProfile, ReliabilityPolicy, qos_profile_sensor_data | Python import | from rclpy.qos import DurabilityPolicy, HistoryPolicy, QoSProfile, ReliabilityPolicy, qos_profile_sensor_data | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 39 | from rclpy.serialization import deserialize_message | Python import | from rclpy.serialization import deserialize_message | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 40 | from rclpy.time import Time | Python import | from rclpy.time import Time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 41 | from sensor_msgs.msg import CameraInfo, Imu | Python import | from sensor_msgs.msg import CameraInfo, Imu | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 42 | from std_msgs.msg import String | Python import | from std_msgs.msg import String | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 43 | from tf2_msgs.msg import TFMessage | Python import | from tf2_msgs.msg import TFMessage | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | from mapping.kinematics import ( | Python import | from mapping.kinematics import BODY_LINK, CAMERA_LINK, DEFAULT_URDF, HEAD_PITCH_LINK, HEAD_YAW_LINK, T2Kinematics, Transform, quaternion_matrix, rpy_matrix, yaw_of | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 46 | BODY_LINK, | Statement / continuation | Contributes BODY_LINK, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | CAMERA_LINK, | Statement / continuation | Contributes CAMERA_LINK, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | DEFAULT_URDF, | Statement / continuation | Contributes DEFAULT_URDF, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | HEAD_PITCH_LINK, | Statement / continuation | Contributes HEAD_PITCH_LINK, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | HEAD_YAW_LINK, | Statement / continuation | Contributes HEAD_YAW_LINK, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | T2Kinematics, | Statement / continuation | Contributes T2Kinematics, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | Transform, | Statement / continuation | Contributes Transform, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | quaternion_matrix, | Statement / continuation | Contributes quaternion_matrix, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | rpy_matrix, | Statement / continuation | Contributes rpy_matrix, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | yaw_of, | Statement / continuation | Contributes yaw_of, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | from mapping.planning import ClockMap, TfPlan, imu_frame_for, plan_tf | Python import | from mapping.planning import ClockMap, TfPlan, imu_frame_for, plan_tf | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | PATH_POINTS_MAX = 1500 | Assignment / annotation | Updates PATH_POINTS_MAX from 1500. | Evaluated in module / file scope; state changes may affect later calls. | PATH_POINTS_MAX |
| 60 | RATE_WINDOW_S = 2.0 | Assignment / annotation | Updates RATE_WINDOW_S from 2.0. | Evaluated in module / file scope; state changes may affect later calls. | RATE_WINDOW_S |
| 61 | # Robot IMU messages needed in the planning window to use the robot's /imu/data. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 62 | ROBOT_IMU_MIN = 5 | Assignment / annotation | Updates ROBOT_IMU_MIN from 5. | Evaluated in module / file scope; state changes may affect later calls. | ROBOT_IMU_MIN |
| 63 | IDENTITY_COV = [0.01, 0.0, 0.0, 0.0, 0.01, 0.0, 0.0, 0.0, 0.01] | Assignment / annotation | Updates IDENTITY_COV from [0.01, 0.0, 0.0, 0.0, 0.01, 0.0, 0.0, 0.0, 0.01]. | Evaluated in module / file scope; state changes may affect later calls. | IDENTITY_COV |
| 64 | ACC_COV = [0.1, 0.0, 0.0, 0.0, 0.1, 0.0, 0.0, 0.0, 0.1] | Assignment / annotation | Updates ACC_COV from [0.1, 0.0, 0.0, 0.0, 0.1, 0.0, 0.0, 0.0, 0.1]. | Evaluated in module / file scope; state changes may affect later calls. | ACC_COV |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | class Rate: | Class definition | Binds Rate with bases object. | Class body is evaluated when the definition is reached. | Rate |
| 68 | """Messages per second over the last ``RATE_WINDOW_S`` (monotonic times).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | def __init__(self) -&gt; None: | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 71 | self.times: deque[float] = deque() | Assignment / annotation | Updates self.times from deque(). | Evaluated in Rate.__init__; state changes may affect later calls. | self.times |
| 72 | self.last: Optional[float] = None | Assignment / annotation | Updates self.last from None. | Evaluated in Rate.__init__; state changes may affect later calls. | self.last |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | def tick(self, now: float) -&gt; None: | Function definition | Binds tick with arguments self, now: float . | Defines the callable during module or class initialization; body runs on invocation. | tick |
| 75 | self.last = now | Assignment / annotation | Updates self.last from now. | Evaluated in Rate.tick; state changes may affect later calls. | self.last |
| 76 | self.times.append(now) | Function or method call | Applies self.times.append to now. | Runs when Rate.tick reaches the expression. | self.times.append |
| 77 | while self.times and now - self.times[0] &gt; RATE_WINDOW_S: | Conditional loop | Repeats while self.times and now - self.times[0] &gt; RATE_WINDOW_S is true. | Runs until the guard changes or control exits. | Loop body |
| 78 | self.times.popleft() | Function or method call | Applies self.times.popleft to the configured arguments. | Runs when Rate.tick reaches the expression. | self.times.popleft |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | def hz(self, now: float) -&gt; Optional[float]: | Function definition | Binds hz with arguments self, now: float . | Defines the callable during module or class initialization; body runs on invocation. | hz |
| 81 | if self.last is None: | Conditional | Checks self.last is None. | Only the matching branch executes in Rate.hz. | Branch body |
| 82 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 83 | return round(sum(1 for t in self.times if now - t &lt;= RATE_WINDOW_S) / RATE_WINDOW_S, 1) | Return | Exits with round(sum((1 for t in self.times if now - t &lt;= RATE_WINDOW_S)) / RATE_WINDOW_S, 1). | Control and any result return to the caller. | Caller |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | def age(self, now: float) -&gt; Optional[float]: | Function definition | Binds age with arguments self, now: float . | Defines the callable during module or class initialization; body runs on invocation. | age |
| 86 | return None if self.last is None else round(now - self.last, 2) | Return | Exits with None if self.last is None else round(now - self.last, 2). | Control and any result return to the caller. | Caller |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | def stamp_msg(seconds: float) -&gt; TimeMsg: | Function definition | Binds stamp_msg with arguments seconds: float . | Defines the callable during module or class initialization; body runs on invocation. | stamp_msg |
| 90 | sec = math.floor(seconds) | Assignment / annotation | Updates sec from math.floor(seconds). | Evaluated in stamp_msg; state changes may affect later calls. | sec |
| 91 | return TimeMsg(sec=int(sec), nanosec=min(999_999_999, int((seconds - sec) * 1e9))) | Return | Exits with TimeMsg(sec=int(sec), nanosec=min(999999999, int((seconds - sec) * 1000000000.0))). | Control and any result return to the caller. | Caller |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | def stamp_s(stamp: Any) -&gt; float: | Function definition | Binds stamp_s with arguments stamp: Any . | Defines the callable during module or class initialization; body runs on invocation. | stamp_s |
| 95 | return stamp.sec + stamp.nanosec * 1e-9 | Return | Exits with stamp.sec + stamp.nanosec * 1e-09. | Control and any result return to the caller. | Caller |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | def tf_msg(parent: str, child: str, t: Transform, stamp: TimeMsg) -&gt; TransformStamped: | Function definition | Binds tf_msg with arguments parent: str, child: str, t: Transform, stamp: TimeMsg . | Defines the callable during module or class initialization; body runs on invocation. | tf_msg |
| 99 | m = TransformStamped() | Assignment / annotation | Updates m from TransformStamped(). | Evaluated in tf_msg; state changes may affect later calls. | m |
| 100 | m.header.stamp = stamp | Assignment / annotation | Updates m.header.stamp from stamp. | Evaluated in tf_msg; state changes may affect later calls. | m.header.stamp |
| 101 | m.header.frame_id = parent | Assignment / annotation | Updates m.header.frame_id from parent. | Evaluated in tf_msg; state changes may affect later calls. | m.header.frame_id |
| 102 | m.child_frame_id = child | Assignment / annotation | Updates m.child_frame_id from child. | Evaluated in tf_msg; state changes may affect later calls. | m.child_frame_id |
| 103 | m.transform.translation.x, m.transform.translation.y, m.transform.translation.z = t.translation | Assignment / annotation | Updates (m.transform.translation.x, m.transform.translation.y, m.transform.translation.z) from t.translation. | Evaluated in tf_msg; state changes may affect later calls. | (m.transform.translation.x, m.transform.translation.y, m.transform.translation.z) |
| 104 | m.transform.rotation.x, m.transform.rotation.y, m.transform.rotation.z, m.transform.rotation.w = t.quaternion | Assignment / annotation | Updates (m.transform.rotation.x, m.transform.rotation.y, m.transform.rotation.z, m.transform.rotation.… from t.quaternion. | Evaluated in tf_msg; state changes may affect later calls. | (m.transform.rotation.x, m.transform.rotation.y, m.transform.rotation.z, m.transform.rotation.… |
| 105 | return m | Return | Exits with m. | Control and any result return to the caller. | Caller |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | def from_tf(m: Any) -&gt; Transform: | Function definition | Binds from_tf with arguments m: Any . | Defines the callable during module or class initialization; body runs on invocation. | from_tf |
| 109 | q, p = m.rotation, m.translation | Assignment / annotation | Updates (q, p) from (m.rotation, m.translation). | Evaluated in from_tf; state changes may affect later calls. | (q, p) |
| 110 | return Transform(quaternion_matrix(q.x, q.y, q.z, q.w), (p.x, p.y, p.z)) | Return | Exits with Transform(quaternion_matrix(q.x, q.y, q.z, q.w), (p.x, p.y, p.z)). | Control and any result return to the caller. | Caller |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | def finite(*values: float) -&gt; bool: | Function definition | Binds finite with arguments *values: float . | Defines the callable during module or class initialization; body runs on invocation. | finite |
| 114 | return all(math.isfinite(v) for v in values) | Return | Exits with all((math.isfinite(v) for v in values)). | Control and any result return to the caller. | Caller |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | def r(value: Optional[float], digits: int = 3) -&gt; Optional[float]: | Function definition | Binds r with arguments value: Optional[float], digits: int=3 . | Defines the callable during module or class initialization; body runs on invocation. | r |
| 118 | return None if value is None or not math.isfinite(value) else round(value, digits) | Return | Exits with None if value is None or not math.isfinite(value) else round(value, digits). | Control and any result return to the caller. | Caller |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | def _int(value: Optional[float]) -&gt; Optional[int]: | Function definition | Binds _int with arguments value: Optional[float] . | Defines the callable during module or class initialization; body runs on invocation. | _int |
| 122 | return None if value is None or not math.isfinite(value) else int(value) | Return | Exits with None if value is None or not math.isfinite(value) else int(value). | Control and any result return to the caller. | Caller |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | class T2MappingNode(Node): | Class definition | Binds T2MappingNode with bases Node. | Class body is evaluated when the definition is reached. | T2MappingNode |
| 126 | def __init__(self) -&gt; None: | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 127 | super().__init__("t2_mapping") | Function or method call | Applies super().__init__ to 't2_mapping'. | Runs when T2MappingNode.__init__ reaches the expression. | super().__init__ |
| 128 | p = self.declare_parameter | Assignment / annotation | Updates p from self.declare_parameter. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | p |
| 129 | self.camera_info_topic = p("camera_info_topic", "").value | Assignment / annotation | Updates self.camera_info_topic from p('camera_info_topic', '').value. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.camera_info_topic |
| 130 | self.low_state_topic = p("low_state_topic", "/low_state").value | Assignment / annotation | Updates self.low_state_topic from p('low_state_topic', '/low_state').value. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.low_state_topic |
| 131 | self.robot_imu_topic = p("robot_imu_topic", "/imu/data").value | Assignment / annotation | Updates self.robot_imu_topic from p('robot_imu_topic', '/imu/data').value. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.robot_imu_topic |
| 132 | self.imu_source_param = p("imu_source", "auto").value  # auto \| robot \| low_state | Assignment / annotation | Updates self.imu_source_param from p('imu_source', 'auto').value. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.imu_source_param |
| 133 | self.body = p("body_frame", BODY_LINK).value | Assignment / annotation | Updates self.body from p('body_frame', BODY_LINK).value. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.body |
| 134 | self.ground = p("ground_frame", "t2_ground").value | Assignment / annotation | Updates self.ground from p('ground_frame', 't2_ground').value. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.ground |
| 135 | self.odom_frame = p("odom_frame", "t2_vo_odom").value | Assignment / annotation | Updates self.odom_frame from p('odom_frame', 't2_vo_odom').value. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.odom_frame |
| 136 | self.map_frame = p("map_frame", "map").value | Assignment / annotation | Updates self.map_frame from p('map_frame', 'map').value. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.map_frame |
| 137 | self.rate_hz = float(p("rate_hz", 50.0).value) | Assignment / annotation | Updates self.rate_hz from float(p('rate_hz', 50.0).value). | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.rate_hz |
| 138 | self.plan_wait_s = float(p("plan_wait_s", 3.0).value) | Assignment / annotation | Updates self.plan_wait_s from float(p('plan_wait_s', 3.0).value). | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.plan_wait_s |
| 139 | self.kin = T2Kinematics(FsPath(p("urdf_path", str(DEFAULT_URDF)).value)) | Assignment / annotation | Updates self.kin from T2Kinematics(FsPath(p('urdf_path', str(DEFAULT_URDF)).value)). | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.kin |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | # Arrival times are monotonic (the wall clock can step); ROS stamps are robot time. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 142 | self.clock = ClockMap() | Assignment / annotation | Updates self.clock from ClockMap(). | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.clock |
| 143 | self.started = time.monotonic() | Assignment / annotation | Updates self.started from time.monotonic(). | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.started |
| 144 | self.errors: list[str] = [] | Assignment / annotation | Updates self.errors from []. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.errors |
| 145 | # child -&gt; parent of every transform other nodes (the robot, RTAB-Map) publish. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 146 | self.others: dict[str, str] = {} | Assignment / annotation | Updates self.others from {}. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.others |
| 147 | self.own: set[str] = set() | Assignment / annotation | Updates self.own from set(). | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.own |
| 148 | self.plan: Optional[TfPlan] = None | Assignment / annotation | Updates self.plan from None. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.plan |
| 149 | self.imu_source: Optional[str] = None  # "robot" \| "low_state" once decided | Assignment / annotation | Updates self.imu_source from None. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.imu_source |
| 150 | self.imu_frame = self.body | Assignment / annotation | Updates self.imu_frame from self.body. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.imu_frame |
| 151 | self.imu_warning: Optional[str] = None | Assignment / annotation | Updates self.imu_warning from None. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.imu_warning |
| 152 | self.camera: dict[str, Any] = {} | Assignment / annotation | Updates self.camera from {}. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.camera |
| 153 | self.first_camera: Optional[float] = None | Assignment / annotation | Updates self.first_camera from None. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.first_camera |
| 154 | self.rates = {k: Rate() for k in ("camera_info", "low_state", "robot_imu", "imu_out", "odom", "odom_info", "info")} | Assignment / annotation | Updates self.rates from {k: Rate() for k in ('camera_info', 'low_state', 'robot_imu', 'imu_out', 'odom', 'odom_info', 'info')}. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.rates |
| 155 | self.robot_imu_valid = 0 | Assignment / annotation | Updates self.robot_imu_valid from 0. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.robot_imu_valid |
| 156 | self.robot_imu_frame = "" | Assignment / annotation | Updates self.robot_imu_frame from ''. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.robot_imu_frame |
| 157 | self.last_pub = 0.0 | Assignment / annotation | Updates self.last_pub from 0.0. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.last_pub |
| 158 | self.body_state: dict[str, Any] = {} | Assignment / annotation | Updates self.body_state from {}. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.body_state |
| 159 | self.odom: Optional[tuple[str, Transform, bool]] = None | Assignment / annotation | Updates self.odom from None. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.odom |
| 160 | self.map_to_odom: Optional[Transform] = None | Assignment / annotation | Updates self.map_to_odom from None. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.map_to_odom |
| 161 | self.odom_info: dict[str, Any] = {} | Assignment / annotation | Updates self.odom_info from {}. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.odom_info |
| 162 | self.lost_events = 0 | Assignment / annotation | Updates self.lost_events from 0. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.lost_events |
| 163 | self.was_lost = False | Assignment / annotation | Updates self.was_lost from False. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.was_lost |
| 164 | self.slam: dict[str, Any] = {} | Assignment / annotation | Updates self.slam from {}. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.slam |
| 165 | self.loop_closures = 0 | Assignment / annotation | Updates self.loop_closures from 0. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.loop_closures |
| 166 | self.proximity = 0 | Assignment / annotation | Updates self.proximity from 0. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.proximity |
| 167 | self.path: list[list[float]] = [] | Assignment / annotation | Updates self.path from []. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.path |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | # Fed from the /tf subscriptions until the plan is made (no Python TransformListener at run time). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 170 | self.tf_buffer: Optional[tf2_ros.Buffer] = tf2_ros.Buffer() | Assignment / annotation | Updates self.tf_buffer from tf2_ros.Buffer(). | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.tf_buffer |
| 171 | self.tf_pub = tf2_ros.TransformBroadcaster(self) | Dynamic TF setup | Creates a TF broadcaster. A separate send call transmits transforms. | self. Runs in T2MappingNode.__init__. | tf2_ros.TransformBroadcaster |
| 172 | self.static_pub = tf2_ros.StaticTransformBroadcaster(self) | API call | Invokes tf2_ros.StaticTransformBroadcaster with the resolved arguments. | self. Runs in T2MappingNode.__init__. | tf2_ros.StaticTransformBroadcaster |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | sensor = qos_profile_sensor_data | Assignment / annotation | Updates sensor from qos_profile_sensor_data. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | sensor |
| 175 | latched = QoSProfile(depth=100, history=HistoryPolicy.KEEP_LAST, reliability=ReliabilityPolicy.RELIABLE, | Assignment / annotation | Updates latched from QoSProfile(depth=100, history=HistoryPolicy.KEEP_LAST, reliability=ReliabilityPolicy.RELIABLE, durability=DurabilityPolicy.TRANSIENT_LOCAL). | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | latched |
| 176 | durability=DurabilityPolicy.TRANSIENT_LOCAL) | Statement / continuation | Contributes durability=DurabilityPolicy.TRANSIENT_LOCAL) to the surrounding expression, declaration or configuration. | Interpreted in T2MappingNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 177 | self.create_subscription(TFMessage, "/tf", lambda m: self.on_tf(m, False), QoSProfile(depth=100)) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | TFMessage, '/tf', lambda m: self.on_tf(m, False), QoSProfile(depth=100). Runs in T2MappingNode.__init__. | self.create_subscription |
| 178 | self.create_subscription(TFMessage, "/tf_static", lambda m: self.on_tf(m, True), latched) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | TFMessage, '/tf_static', lambda m: self.on_tf(m, True), latched. Runs in T2MappingNode.__init__. | self.create_subscription |
| 179 | if self.camera_info_topic: | Conditional | Checks self.camera_info_topic. | Only the matching branch executes in T2MappingNode.__init__. | Branch body |
| 180 | self.create_subscription(CameraInfo, self.camera_info_topic, self.on_camera_info, sensor) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | CameraInfo, self.camera_info_topic, self.on_camera_info, sensor. Runs in T2MappingNode.__init__. | self.create_subscription |
| 181 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in T2MappingNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 182 | self.errors.append("No camera_info topic was given") | Function or method call | Applies self.errors.append to 'No camera_info topic was given'. | Runs when T2MappingNode.__init__ reaches the expression. | self.errors.append |
| 183 | self.create_subscription(Imu, self.robot_imu_topic, self.on_robot_imu, sensor) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Imu, self.robot_imu_topic, self.on_robot_imu, sensor. Runs in T2MappingNode.__init__. | self.create_subscription |
| 184 | self.low_state_type: Any = None | Assignment / annotation | Updates self.low_state_type from None. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.low_state_type |
| 185 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in T2MappingNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 186 | from booster_interface.msg import LowState  # the robot's state (ros2_ws/install must be sourced) | Python import | from booster_interface.msg import LowState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | self.low_state_type = LowState | Assignment / annotation | Updates self.low_state_type from LowState. | Evaluated in T2MappingNode.__init__; state changes may affect later calls. | self.low_state_type |
| 189 | self.create_subscription(LowState, self.low_state_topic, self.on_low_state, sensor, raw=True) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | LowState, self.low_state_topic, self.on_low_state, sensor, raw=True. Runs in T2MappingNode.__init__. | self.create_subscription |
| 190 | except ImportError as exc: | Statement / continuation | Contributes except ImportError as exc: to the surrounding expression, declaration or configuration. | Interpreted in T2MappingNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 191 | self.errors.append(f"booster_interface not importable ({exc}): no IMU or joints from {self.low_state_topic}") | Function or method call | Applies self.errors.append to f'booster_interface not importable ({exc}): no IMU or joints from {self.low_state_topic}'. | Runs when T2MappingNode.__init__ reaches the expression. | self.errors.append |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 | from rtabmap_msgs.msg import Info, OdomInfo | Python import | from rtabmap_msgs.msg import Info, OdomInfo | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | self.create_subscription(Odometry, "odom", self.on_odom, 10) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Odometry, 'odom', self.on_odom, 10. Runs in T2MappingNode.__init__. | self.create_subscription |
| 196 | self.create_subscription(OdomInfo, "odom_info_lite", self.on_odom_info, 10) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | OdomInfo, 'odom_info_lite', self.on_odom_info, 10. Runs in T2MappingNode.__init__. | self.create_subscription |
| 197 | self.create_subscription(Info, "info", self.on_info, 10) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Info, 'info', self.on_info, 10. Runs in T2MappingNode.__init__. | self.create_subscription |
| 198 | self.create_subscription(Path, "mapPath", self.on_path, QoSProfile(depth=1, reliability=ReliabilityPolicy.RELIABLE)) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Path, 'mapPath', self.on_path, QoSProfile(depth=1, reliability=ReliabilityPolicy.RELIABLE). Runs in T2MappingNode.__init__. | self.create_subscription |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | self.imu_pub = self.create_publisher(Imu, "imu", 50) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Imu, 'imu', 50. Runs in T2MappingNode.__init__. | self.create_publisher |
| 201 | self.status_pub = self.create_publisher(String, "status", 1) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | String, 'status', 1. Runs in T2MappingNode.__init__. | self.create_publisher |
| 202 | self.create_timer(0.1, self.tick) | Timer registration | Registers repeated execution on the selected clock; the callback runs during executor spinning. | 0.1, self.tick. Runs in T2MappingNode.__init__. | self.create_timer |
| 203 | self.create_timer(1.0 / max(0.5, float(p("status_hz", 2.0).value)), self.publish_status) | Timer registration | Registers repeated execution on the selected clock; the callback runs during executor spinning. | 1.0 / max(0.5, float(p('status_hz', 2.0).value)), self.publish_status. Runs in T2MappingNode.__init__. | self.create_timer |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | # ---- inputs ---------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 | def on_tf(self, msg: TFMessage, static: bool) -&gt; None: | Function definition | Binds on_tf with arguments self, msg: TFMessage, static: bool . | Defines the callable during module or class initialization; body runs on invocation. | on_tf |
| 208 | for t in msg.transforms: | Iteration | Binds t for members of msg.transforms. | Repeats the enclosed operations in T2MappingNode.on_tf. | Loop body |
| 209 | child, parent = t.child_frame_id.lstrip("/"), t.header.frame_id.lstrip("/") | Assignment / annotation | Updates (child, parent) from (t.child_frame_id.lstrip('/'), t.header.frame_id.lstrip('/')). | Evaluated in T2MappingNode.on_tf; state changes may affect later calls. | (child, parent) |
| 210 | if child == self.odom_frame and parent == self.map_frame: | Conditional | Checks child == self.odom_frame and parent == self.map_frame. | Only the matching branch executes in T2MappingNode.on_tf. | Branch body |
| 211 | self.map_to_odom = from_tf(t.transform) | Assignment / annotation | Updates self.map_to_odom from from_tf(t.transform). | Evaluated in T2MappingNode.on_tf; state changes may affect later calls. | self.map_to_odom |
| 212 | if not child or child in self.own: | Conditional | Checks not child or child in self.own. | Only the matching branch executes in T2MappingNode.on_tf. | Branch body |
| 213 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in T2MappingNode.on_tf; effects depend on adjacent lines. | Enclosing construct |
| 214 | self.others[child] = parent | Assignment / annotation | Updates self.others[child] from parent. | Evaluated in T2MappingNode.on_tf; state changes may affect later calls. | self.others[child] |
| 215 | if self.tf_buffer is not None: | Conditional | Checks self.tf_buffer is not None. | Only the matching branch executes in T2MappingNode.on_tf. | Branch body |
| 216 | if static: | Conditional | Checks static. | Only the matching branch executes in T2MappingNode.on_tf. | Branch body |
| 217 | self.tf_buffer.set_transform_static(t, "robot") | Function or method call | Applies self.tf_buffer.set_transform_static to t, 'robot'. | Runs when T2MappingNode.on_tf reaches the expression. | self.tf_buffer.set_transform_static |
| 218 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in T2MappingNode.on_tf; effects depend on adjacent lines. | Enclosing construct |
| 219 | self.tf_buffer.set_transform(t, "robot") | Function or method call | Applies self.tf_buffer.set_transform to t, 'robot'. | Runs when T2MappingNode.on_tf reaches the expression. | self.tf_buffer.set_transform |
| 220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 221 | def on_camera_info(self, msg: CameraInfo) -&gt; None: | Function definition | Binds on_camera_info with arguments self, msg: CameraInfo . | Defines the callable during module or class initialization; body runs on invocation. | on_camera_info |
| 222 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in T2MappingNode.on_camera_info; state changes may affect later calls. | now |
| 223 | self.clock.observe(stamp_s(msg.header.stamp), now) | Function or method call | Applies self.clock.observe to stamp_s(msg.header.stamp), now. | Runs when T2MappingNode.on_camera_info reaches the expression. | self.clock.observe |
| 224 | self.rates["camera_info"].tick(now) | Function or method call | Applies self.rates['camera_info'].tick to now. | Runs when T2MappingNode.on_camera_info reaches the expression. | self.rates['camera_info'].tick |
| 225 | self.camera = {"frame": msg.header.frame_id.lstrip("/"), "width": int(msg.width), "height": int(msg.height)} | Assignment / annotation | Updates self.camera from {'frame': msg.header.frame_id.lstrip('/'), 'width': int(msg.width), 'height': int(msg.height)}. | Evaluated in T2MappingNode.on_camera_info; state changes may affect later calls. | self.camera |
| 226 | if self.first_camera is None: | Conditional | Checks self.first_camera is None. | Only the matching branch executes in T2MappingNode.on_camera_info. | Branch body |
| 227 | self.first_camera = now | Assignment / annotation | Updates self.first_camera from now. | Evaluated in T2MappingNode.on_camera_info; state changes may affect later calls. | self.first_camera |
| 228 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 229 | def on_robot_imu(self, msg: Imu) -&gt; None: | Function definition | Binds on_robot_imu with arguments self, msg: Imu . | Defines the callable during module or class initialization; body runs on invocation. | on_robot_imu |
| 230 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in T2MappingNode.on_robot_imu; state changes may affect later calls. | now |
| 231 | self.rates["robot_imu"].tick(now) | Function or method call | Applies self.rates['robot_imu'].tick to now. | Runs when T2MappingNode.on_robot_imu reaches the expression. | self.rates['robot_imu'].tick |
| 232 | self.robot_imu_frame = msg.header.frame_id.lstrip("/") | Assignment / annotation | Updates self.robot_imu_frame from msg.header.frame_id.lstrip('/'). | Evaluated in T2MappingNode.on_robot_imu; state changes may affect later calls. | self.robot_imu_frame |
| 233 | q = msg.orientation | Assignment / annotation | Updates q from msg.orientation. | Evaluated in T2MappingNode.on_robot_imu; state changes may affect later calls. | q |
| 234 | if msg.orientation_covariance[0] &gt;= 0.0 and finite(q.x, q.y, q.z, q.w) and (q.x or q.y or q.z or q.w): | Conditional | Checks msg.orientation_covariance[0] &gt;= 0.0 and finite(q.x, q.y, q.z, q.w) and (q.x or q.y or q.z or q.w). | Only the matching branch executes in T2MappingNode.on_robot_imu. | Branch body |
| 235 | self.robot_imu_valid += 1 | Assignment / annotation | Updates self.robot_imu_valid from 1. | Evaluated in T2MappingNode.on_robot_imu; state changes may affect later calls. | self.robot_imu_valid |
| 236 | if self.imu_source == "robot": | Conditional | Checks self.imu_source == 'robot'. | Only the matching branch executes in T2MappingNode.on_robot_imu. | Branch body |
| 237 | msg.header.frame_id = self.imu_frame | Assignment / annotation | Updates msg.header.frame_id from self.imu_frame. | Evaluated in T2MappingNode.on_robot_imu; state changes may affect later calls. | msg.header.frame_id |
| 238 | self.imu_pub.publish(msg) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | msg. Runs in T2MappingNode.on_robot_imu. | self.imu_pub.publish |
| 239 | self.rates["imu_out"].tick(now) | Function or method call | Applies self.rates['imu_out'].tick to now. | Runs when T2MappingNode.on_robot_imu reaches the expression. | self.rates['imu_out'].tick |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 | def on_low_state(self, data: bytes) -&gt; None: | Function definition | Binds on_low_state with arguments self, data: bytes . | Defines the callable during module or class initialization; body runs on invocation. | on_low_state |
| 242 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | now |
| 243 | self.rates["low_state"].tick(now) | Function or method call | Applies self.rates['low_state'].tick to now. | Runs when T2MappingNode.on_low_state reaches the expression. | self.rates['low_state'].tick |
| 244 | if now - self.last_pub &lt; 0.9 / self.rate_hz:  # a little early is fine: the robot's rate jitters | Conditional | Checks now - self.last_pub &lt; 0.9 / self.rate_hz. | Only the matching branch executes in T2MappingNode.on_low_state. | Branch body |
| 245 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 246 | self.last_pub = now | Assignment / annotation | Updates self.last_pub from now. | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | self.last_pub |
| 247 | msg = deserialize_message(data, self.low_state_type) | Assignment / annotation | Updates msg from deserialize_message(data, self.low_state_type). | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | msg |
| 248 | imu = msg.imu_state | Assignment / annotation | Updates imu from msg.imu_state. | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | imu |
| 249 | rpy, gyro, acc = [float(v) for v in imu.rpy], [float(v) for v in imu.gyro], [float(v) for v in imu.acc] | Assignment / annotation | Updates (rpy, gyro, acc) from ([float(v) for v in imu.rpy], [float(v) for v in imu.gyro], [float(v) for v in imu.acc]). | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | (rpy, gyro, acc) |
| 250 | if not finite(*rpy): | Conditional | Checks not finite(*rpy). | Only the matching branch executes in T2MappingNode.on_low_state. | Branch body |
| 251 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 252 | motors = list(msg.motor_state_serial) or list(msg.motor_state_parallel) | Assignment / annotation | Updates motors from list(msg.motor_state_serial) or list(msg.motor_state_parallel). | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | motors |
| 253 | angles = self.kin.angles([float(m.q) for m in motors]) | Assignment / annotation | Updates angles from self.kin.angles([float(m.q) for m in motors]). | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | angles |
| 254 | roll, pitch = rpy[0], rpy[1] | Assignment / annotation | Updates (roll, pitch) from (rpy[0], rpy[1]). | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | (roll, pitch) |
| 255 | self.body_state = {"roll": roll, "pitch": pitch, "angles": angles, "joints": len(motors), | Assignment / annotation | Updates self.body_state from {'roll': roll, 'pitch': pitch, 'angles': angles, 'joints': len(motors), 'height': self.kin.height(angles, roll, pitch)}. | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | self.body_state |
| 256 | "height": self.kin.height(angles, roll, pitch)} | Function or method call | Applies self.kin.height to angles, roll, pitch. | Runs when T2MappingNode.on_low_state reaches the expression. | self.kin.height |
| 257 | stamp = self.clock.robot_time(now) | Assignment / annotation | Updates stamp from self.clock.robot_time(now). | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | stamp |
| 258 | if self.plan is None or stamp is None: | Conditional | Checks self.plan is None or stamp is None. | Only the matching branch executes in T2MappingNode.on_low_state. | Branch body |
| 259 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 260 | st = stamp_msg(stamp) | Assignment / annotation | Updates st from stamp_msg(stamp). | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | st |
| 261 | ground = self.kin.ground(angles, roll, pitch) | Assignment / annotation | Updates ground from self.kin.ground(angles, roll, pitch). | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | ground |
| 262 | links = [tf_msg(self.ground, self.body, ground.inverse(), st) if self.plan.ground_parent | Assignment / annotation | Updates links from [tf_msg(self.ground, self.body, ground.inverse(), st) if self.plan.ground_parent else tf_msg(self.body, self.ground, ground, st)]. | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | links |
| 263 | else tf_msg(self.body, self.ground, ground, st)] | Function or method call | Applies tf_msg to self.body, self.ground, ground, st. | Runs when T2MappingNode.on_low_state reaches the expression. | tf_msg |
| 264 | if self.plan.head_joints: | Conditional | Checks self.plan.head_joints. | Only the matching branch executes in T2MappingNode.on_low_state. | Branch body |
| 265 | links += [tf_msg(link.parent, link.child, link.transform, st) for link in self.kin.head_links(angles)] | Assignment / annotation | Updates links from [tf_msg(link.parent, link.child, link.transform, st) for link in self.kin.head_links(angles)]. | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | links |
| 266 | self.tf_pub.sendTransform(links) | Function or method call | Applies self.tf_pub.sendTransform to links. | Runs when T2MappingNode.on_low_state reaches the expression. | self.tf_pub.sendTransform |
| 267 | if self.imu_source == "low_state" and finite(*gyro, *acc): | Conditional | Checks self.imu_source == 'low_state' and finite(*gyro, *acc). | Only the matching branch executes in T2MappingNode.on_low_state. | Branch body |
| 268 | out = Imu() | Assignment / annotation | Updates out from Imu(). | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | out |
| 269 | out.header.stamp = st | Assignment / annotation | Updates out.header.stamp from st. | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | out.header.stamp |
| 270 | out.header.frame_id = self.body | Assignment / annotation | Updates out.header.frame_id from self.body. | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | out.header.frame_id |
| 271 | q = Transform(rpy_matrix(roll, pitch, rpy[2])).quaternion | Assignment / annotation | Updates q from Transform(rpy_matrix(roll, pitch, rpy[2])).quaternion. | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | q |
| 272 | out.orientation.x, out.orientation.y, out.orientation.z, out.orientation.w = q | Assignment / annotation | Updates (out.orientation.x, out.orientation.y, out.orientation.z, out.orientation.w) from q. | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | (out.orientation.x, out.orientation.y, out.orientation.z, out.orientation.w) |
| 273 | out.angular_velocity.x, out.angular_velocity.y, out.angular_velocity.z = gyro | Assignment / annotation | Updates (out.angular_velocity.x, out.angular_velocity.y, out.angular_velocity.z) from gyro. | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | (out.angular_velocity.x, out.angular_velocity.y, out.angular_velocity.z) |
| 274 | out.linear_acceleration.x, out.linear_acceleration.y, out.linear_acceleration.z = acc | Assignment / annotation | Updates (out.linear_acceleration.x, out.linear_acceleration.y, out.linear_acceleration.z) from acc. | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | (out.linear_acceleration.x, out.linear_acceleration.y, out.linear_acceleration.z) |
| 275 | out.orientation_covariance = IDENTITY_COV | Assignment / annotation | Updates out.orientation_covariance from IDENTITY_COV. | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | out.orientation_covariance |
| 276 | out.angular_velocity_covariance = IDENTITY_COV | Assignment / annotation | Updates out.angular_velocity_covariance from IDENTITY_COV. | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | out.angular_velocity_covariance |
| 277 | out.linear_acceleration_covariance = ACC_COV | Assignment / annotation | Updates out.linear_acceleration_covariance from ACC_COV. | Evaluated in T2MappingNode.on_low_state; state changes may affect later calls. | out.linear_acceleration_covariance |
| 278 | self.imu_pub.publish(out) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | out. Runs in T2MappingNode.on_low_state. | self.imu_pub.publish |
| 279 | self.rates["imu_out"].tick(now) | Function or method call | Applies self.rates['imu_out'].tick to now. | Runs when T2MappingNode.on_low_state reaches the expression. | self.rates['imu_out'].tick |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 | # ---- the TF plan ------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 282 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 283 | def tick(self) -&gt; None: | Function definition | Binds tick with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | tick |
| 284 | if self.plan is not None or self.first_camera is None or time.monotonic() - self.first_camera &lt; self.plan_wait_s: | Conditional | Checks self.plan is not None or self.first_camera is None or time.monotonic() - self.first_camera &lt; self.plan_wait_s. | Only the matching branch executes in T2MappingNode.tick. | Branch body |
| 285 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 286 | plan = plan_tf(self.others, self.camera.get("frame") or CAMERA_LINK, self.body) | Assignment / annotation | Updates plan from plan_tf(self.others, self.camera.get('frame') or CAMERA_LINK, self.body). | Evaluated in T2MappingNode.tick; state changes may affect later calls. | plan |
| 287 | statics: list[TransformStamped] = [] | Assignment / annotation | Updates statics from []. | Evaluated in T2MappingNode.tick; state changes may affect later calls. | statics |
| 288 | zero = stamp_msg(0.0) | Assignment / annotation | Updates zero from stamp_msg(0.0). | Evaluated in T2MappingNode.tick; state changes may affect later calls. | zero |
| 289 | if plan.camera_mount: | Conditional | Checks plan.camera_mount. | Only the matching branch executes in T2MappingNode.tick. | Branch body |
| 290 | mount = self.kin.camera_link() | Assignment / annotation | Updates mount from self.kin.camera_link(). | Evaluated in T2MappingNode.tick; state changes may affect later calls. | mount |
| 291 | statics.append(tf_msg(mount.parent, mount.child, mount.transform, zero)) | Function or method call | Applies statics.append to tf_msg(mount.parent, mount.child, mount.transform, zero). | Runs when T2MappingNode.tick reaches the expression. | statics.append |
| 292 | if plan.bridge == "identity": | Conditional | Checks plan.bridge == 'identity'. | Only the matching branch executes in T2MappingNode.tick. | Branch body |
| 293 | statics.append(tf_msg(CAMERA_LINK, plan.bridge_child, Transform(), zero)) | Function or method call | Applies statics.append to tf_msg(CAMERA_LINK, plan.bridge_child, Transform(), zero). | Runs when T2MappingNode.tick reaches the expression. | statics.append |
| 294 | elif plan.bridge == "invert": | Conditional | Checks plan.bridge == 'invert'. | Only the matching branch executes in T2MappingNode.tick. | Branch body |
| 295 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in T2MappingNode.tick; effects depend on adjacent lines. | Enclosing construct |
| 296 | t = self.tf_buffer.lookup_transform(plan.bridge_child, plan.camera_frame, Time())  # type: ignore[union-attr] | Assignment / annotation | Updates t from self.tf_buffer.lookup_transform(plan.bridge_child, plan.camera_frame, Time()). | Evaluated in T2MappingNode.tick; state changes may affect later calls. | t |
| 297 | except tf2_ros.TransformException: | Statement / continuation | Contributes except tf2_ros.TransformException: to the surrounding expression, declaration or configuration. | Interpreted in T2MappingNode.tick; effects depend on adjacent lines. | Enclosing construct |
| 298 | return  # the robot's camera transforms are not in the buffer yet: try again | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 299 | statics.append(tf_msg(CAMERA_LINK, plan.bridge_child, from_tf(t.transform).inverse(), zero)) | Function or method call | Applies statics.append to tf_msg(CAMERA_LINK, plan.bridge_child, from_tf(t.transform).inverse(), zero). | Runs when T2MappingNode.tick reaches the expression. | statics.append |
| 300 | source = self.imu_source_param | Assignment / annotation | Updates source from self.imu_source_param. | Evaluated in T2MappingNode.tick; state changes may affect later calls. | source |
| 301 | if source == "auto": | Conditional | Checks source == 'auto'. | Only the matching branch executes in T2MappingNode.tick. | Branch body |
| 302 | source = "robot" if self.robot_imu_valid &gt;= ROBOT_IMU_MIN else "low_state" | Assignment / annotation | Updates source from 'robot' if self.robot_imu_valid &gt;= ROBOT_IMU_MIN else 'low_state'. | Evaluated in T2MappingNode.tick; state changes may affect later calls. | source |
| 303 | if source == "robot": | Conditional | Checks source == 'robot'. | Only the matching branch executes in T2MappingNode.tick. | Branch body |
| 304 | self.imu_frame, self.imu_warning = imu_frame_for(self.others, self.robot_imu_frame, self.body) | Assignment / annotation | Updates (self.imu_frame, self.imu_warning) from imu_frame_for(self.others, self.robot_imu_frame, self.body). | Evaluated in T2MappingNode.tick; state changes may affect later calls. | (self.imu_frame, self.imu_warning) |
| 305 | self.own = {self.ground} \| {m.child_frame_id for m in statics} | Assignment / annotation | Updates self.own from {self.ground} \| {m.child_frame_id for m in statics}. | Evaluated in T2MappingNode.tick; state changes may affect later calls. | self.own |
| 306 | if plan.ground_parent: | Conditional | Checks plan.ground_parent. | Only the matching branch executes in T2MappingNode.tick. | Branch body |
| 307 | self.own.add(self.body) | Function or method call | Applies self.own.add to self.body. | Runs when T2MappingNode.tick reaches the expression. | self.own.add |
| 308 | if plan.head_joints: | Conditional | Checks plan.head_joints. | Only the matching branch executes in T2MappingNode.tick. | Branch body |
| 309 | self.own \|= {HEAD_YAW_LINK, HEAD_PITCH_LINK} | Assignment / annotation | Updates self.own from {HEAD_YAW_LINK, HEAD_PITCH_LINK}. | Evaluated in T2MappingNode.tick; state changes may affect later calls. | self.own |
| 310 | for child in self.own: | Iteration | Binds child for members of self.own. | Repeats the enclosed operations in T2MappingNode.tick. | Loop body |
| 311 | self.others.pop(child, None) | Function or method call | Applies self.others.pop to child, None. | Runs when T2MappingNode.tick reaches the expression. | self.others.pop |
| 312 | if statics: | Conditional | Checks statics. | Only the matching branch executes in T2MappingNode.tick. | Branch body |
| 313 | self.static_pub.sendTransform(statics) | Function or method call | Applies self.static_pub.sendTransform to statics. | Runs when T2MappingNode.tick reaches the expression. | self.static_pub.sendTransform |
| 314 | self.imu_source = source | Assignment / annotation | Updates self.imu_source from source. | Evaluated in T2MappingNode.tick; state changes may affect later calls. | self.imu_source |
| 315 | self.plan = plan | Assignment / annotation | Updates self.plan from plan. | Evaluated in T2MappingNode.tick; state changes may affect later calls. | self.plan |
| 316 | self.tf_buffer = None | Assignment / annotation | Updates self.tf_buffer from None. | Evaluated in T2MappingNode.tick; state changes may affect later calls. | self.tf_buffer |
| 317 | self.get_logger().info(f"TF plan: {plan.detail}; IMU from {source} ({self.imu_frame})") | Function or method call | Applies self.get_logger().info to f'TF plan: {plan.detail}; IMU from {source} ({self.imu_frame})'. | Runs when T2MappingNode.tick reaches the expression. | self.get_logger().info |
| 318 | for warning in plan.warnings + ([self.imu_warning] if self.imu_warning else []): | Iteration | Binds warning for members of plan.warnings + ([self.imu_warning] if self.imu_warning else []). | Repeats the enclosed operations in T2MappingNode.tick. | Loop body |
| 319 | self.get_logger().warning(warning) | Function or method call | Applies self.get_logger().warning to warning. | Runs when T2MappingNode.tick reaches the expression. | self.get_logger().warning |
| 320 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 321 | # ---- monitor --------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 | def on_odom(self, msg: Odometry) -&gt; None: | Function definition | Binds on_odom with arguments self, msg: Odometry . | Defines the callable during module or class initialization; body runs on invocation. | on_odom |
| 324 | self.rates["odom"].tick(time.monotonic()) | Function or method call | Applies self.rates['odom'].tick to time.monotonic(). | Runs when T2MappingNode.on_odom reaches the expression. | self.rates['odom'].tick |
| 325 | lost = msg.pose.covariance[0] &gt;= 9999.0 | Assignment / annotation | Updates lost from msg.pose.covariance[0] &gt;= 9999.0. | Evaluated in T2MappingNode.on_odom; state changes may affect later calls. | lost |
| 326 | o, q = msg.pose.pose.position, msg.pose.pose.orientation | Assignment / annotation | Updates (o, q) from (msg.pose.pose.position, msg.pose.pose.orientation). | Evaluated in T2MappingNode.on_odom; state changes may affect later calls. | (o, q) |
| 327 | pose = Transform(quaternion_matrix(q.x, q.y, q.z, q.w), (o.x, o.y, o.z)) | Assignment / annotation | Updates pose from Transform(quaternion_matrix(q.x, q.y, q.z, q.w), (o.x, o.y, o.z)). | Evaluated in T2MappingNode.on_odom; state changes may affect later calls. | pose |
| 328 | self.odom = (msg.header.frame_id or self.odom_frame, pose, lost) | Assignment / annotation | Updates self.odom from (msg.header.frame_id or self.odom_frame, pose, lost). | Evaluated in T2MappingNode.on_odom; state changes may affect later calls. | self.odom |
| 329 | if not lost and self.plan is not None and self.plan.ground_parent: | Conditional | Checks not lost and self.plan is not None and self.plan.ground_parent. | Only the matching branch executes in T2MappingNode.on_odom. | Branch body |
| 330 | # The visual odometry as TF (odom &lt;- ground): rgbd_odometry does not publish it, the robot may own the frames. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 331 | self.tf_pub.sendTransform([tf_msg(msg.header.frame_id or self.odom_frame, self.ground, pose, msg.header.stamp)]) | Function or method call | Applies self.tf_pub.sendTransform to [tf_msg(msg.header.frame_id or self.odom_frame, self.ground, pose, msg.header.stamp)]. | Runs when T2MappingNode.on_odom reaches the expression. | self.tf_pub.sendTransform |
| 332 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 333 | def on_odom_info(self, msg: Any) -&gt; None: | Function definition | Binds on_odom_info with arguments self, msg: Any . | Defines the callable during module or class initialization; body runs on invocation. | on_odom_info |
| 334 | self.rates["odom_info"].tick(time.monotonic()) | Function or method call | Applies self.rates['odom_info'].tick to time.monotonic(). | Runs when T2MappingNode.on_odom_info reaches the expression. | self.rates['odom_info'].tick |
| 335 | lost = bool(msg.lost) | Assignment / annotation | Updates lost from bool(msg.lost). | Evaluated in T2MappingNode.on_odom_info; state changes may affect later calls. | lost |
| 336 | if lost and not self.was_lost: | Conditional | Checks lost and (not self.was_lost). | Only the matching branch executes in T2MappingNode.on_odom_info. | Branch body |
| 337 | self.lost_events += 1 | Assignment / annotation | Updates self.lost_events from 1. | Evaluated in T2MappingNode.on_odom_info; state changes may affect later calls. | self.lost_events |
| 338 | self.was_lost = lost | Assignment / annotation | Updates self.was_lost from lost. | Evaluated in T2MappingNode.on_odom_info; state changes may affect later calls. | self.was_lost |
| 339 | self.odom_info = {"lost": lost, "inliers": int(msg.inliers), "matches": int(msg.matches), "features": int(msg.features), | Assignment / annotation | Updates self.odom_info from {'lost': lost, 'inliers': int(msg.inliers), 'matches': int(msg.matches), 'features': int(msg.features), 'time_ms': r(float(msg.time_estimation) * 1000.0, 1)}. | Evaluated in T2MappingNode.on_odom_info; state changes may affect later calls. | self.odom_info |
| 340 | "time_ms": r(float(msg.time_estimation) * 1000.0, 1)} | Function or method call | Applies r to float(msg.time_estimation) * 1000.0, 1. | Runs when T2MappingNode.on_odom_info reaches the expression. | r |
| 341 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 342 | def on_info(self, msg: Any) -&gt; None: | Function definition | Binds on_info with arguments self, msg: Any . | Defines the callable during module or class initialization; body runs on invocation. | on_info |
| 343 | self.rates["info"].tick(time.monotonic()) | Function or method call | Applies self.rates['info'].tick to time.monotonic(). | Runs when T2MappingNode.on_info reaches the expression. | self.rates['info'].tick |
| 344 | stats = dict(zip(msg.stats_keys, msg.stats_values)) | Assignment / annotation | Updates stats from dict(zip(msg.stats_keys, msg.stats_values)). | Evaluated in T2MappingNode.on_info; state changes may affect later calls. | stats |
| 345 | if msg.loop_closure_id &gt; 0: | Conditional | Checks msg.loop_closure_id &gt; 0. | Only the matching branch executes in T2MappingNode.on_info. | Branch body |
| 346 | self.loop_closures += 1 | Assignment / annotation | Updates self.loop_closures from 1. | Evaluated in T2MappingNode.on_info; state changes may affect later calls. | self.loop_closures |
| 347 | if msg.proximity_detection_id &gt; 0: | Conditional | Checks msg.proximity_detection_id &gt; 0. | Only the matching branch executes in T2MappingNode.on_info. | Branch body |
| 348 | self.proximity += 1 | Assignment / annotation | Updates self.proximity from 1. | Evaluated in T2MappingNode.on_info; state changes may affect later calls. | self.proximity |
| 349 | self.slam = { | Assignment / annotation | Updates self.slam from {'node_id': int(msg.ref_id), 'last_loop_id': int(msg.loop_closure_id) if msg.loop_closure_id &gt; 0 else self.slam.get('last_loop_id'), 'working_memory': _int(sta…. | Evaluated in T2MappingNode.on_info; state changes may affect later calls. | self.slam |
| 350 | "node_id": int(msg.ref_id), | Function or method call | Applies int to msg.ref_id. | Runs when T2MappingNode.on_info reaches the expression. | int |
| 351 | "last_loop_id": int(msg.loop_closure_id) if msg.loop_closure_id &gt; 0 else self.slam.get("last_loop_id"), | Function or method call | Applies int to msg.loop_closure_id. | Runs when T2MappingNode.on_info reaches the expression. | int |
| 352 | "working_memory": _int(stats.get("Memory/Working_memory_size/")), | Function or method call | Applies _int to stats.get('Memory/Working_memory_size/'). | Runs when T2MappingNode.on_info reaches the expression. | _int |
| 353 | "local_graph": _int(stats.get("Memory/Local_graph_size/")), | Function or method call | Applies _int to stats.get('Memory/Local_graph_size/'). | Runs when T2MappingNode.on_info reaches the expression. | _int |
| 354 | "time_ms": r(stats.get("RtabmapROS/TimeTotal/ms", stats.get("Timing/Total/ms")), 1), | Function or method call | Applies r to stats.get('RtabmapROS/TimeTotal/ms', stats.get('Timing/Total/ms')), 1. | Runs when T2MappingNode.on_info reaches the expression. | r |
| 355 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 356 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 357 | def on_path(self, msg: Path) -&gt; None: | Function definition | Binds on_path with arguments self, msg: Path . | Defines the callable during module or class initialization; body runs on invocation. | on_path |
| 358 | points = [[round(ps.pose.position.x, 3), round(ps.pose.position.y, 3)] for ps in msg.poses] | Assignment / annotation | Updates points from [[round(ps.pose.position.x, 3), round(ps.pose.position.y, 3)] for ps in msg.poses]. | Evaluated in T2MappingNode.on_path; state changes may affect later calls. | points |
| 359 | if len(points) &gt; PATH_POINTS_MAX: | Conditional | Checks len(points) &gt; PATH_POINTS_MAX. | Only the matching branch executes in T2MappingNode.on_path. | Branch body |
| 360 | step = math.ceil(len(points) / PATH_POINTS_MAX) | Assignment / annotation | Updates step from math.ceil(len(points) / PATH_POINTS_MAX). | Evaluated in T2MappingNode.on_path; state changes may affect later calls. | step |
| 361 | points = points[::step] + [points[-1]] | Assignment / annotation | Updates points from points[::step] + [points[-1]]. | Evaluated in T2MappingNode.on_path; state changes may affect later calls. | points |
| 362 | self.path = points | Assignment / annotation | Updates self.path from points. | Evaluated in T2MappingNode.on_path; state changes may affect later calls. | self.path |
| 363 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 364 | def pose(self) -&gt; Optional[dict[str, Any]]: | Function definition | Binds pose with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | pose |
| 365 | if self.odom is None or self.odom[2]: | Conditional | Checks self.odom is None or self.odom[2]. | Only the matching branch executes in T2MappingNode.pose. | Branch body |
| 366 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 367 | frame, odom_pose, _ = self.odom | Assignment / annotation | Updates (frame, odom_pose, _) from self.odom. | Evaluated in T2MappingNode.pose; state changes may affect later calls. | (frame, odom_pose, _) |
| 368 | if self.map_to_odom is not None: | Conditional | Checks self.map_to_odom is not None. | Only the matching branch executes in T2MappingNode.pose. | Branch body |
| 369 | pose, in_frame = self.map_to_odom * odom_pose, self.map_frame | Assignment / annotation | Updates (pose, in_frame) from (self.map_to_odom * odom_pose, self.map_frame). | Evaluated in T2MappingNode.pose; state changes may affect later calls. | (pose, in_frame) |
| 370 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in T2MappingNode.pose; effects depend on adjacent lines. | Enclosing construct |
| 371 | pose, in_frame = odom_pose, frame | Assignment / annotation | Updates (pose, in_frame) from (odom_pose, frame). | Evaluated in T2MappingNode.pose; state changes may affect later calls. | (pose, in_frame) |
| 372 | x, y, z = pose.translation | Assignment / annotation | Updates (x, y, z) from pose.translation. | Evaluated in T2MappingNode.pose; state changes may affect later calls. | (x, y, z) |
| 373 | return {"frame": in_frame, "x": r(x), "y": r(y), "z": r(z), "yaw": r(yaw_of(pose.rotation), 4)} | Return | Exits with {'frame': in_frame, 'x': r(x), 'y': r(y), 'z': r(z), 'yaw': r(yaw_of(pose.rotation), 4)}. | Control and any result return to the caller. | Caller |
| 374 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 375 | def publish_status(self) -&gt; None: | Function definition | Binds publish_status with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | publish_status |
| 376 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in T2MappingNode.publish_status; state changes may affect later calls. | now |
| 377 | wall_minus_mono = time.time() - now | Assignment / annotation | Updates wall_minus_mono from time.time() - now. | Evaluated in T2MappingNode.publish_status; state changes may affect later calls. | wall_minus_mono |
| 378 | rates = self.rates | Assignment / annotation | Updates rates from self.rates. | Evaluated in T2MappingNode.publish_status; state changes may affect later calls. | rates |
| 379 | cam = self.camera | Assignment / annotation | Updates cam from self.camera. | Evaluated in T2MappingNode.publish_status; state changes may affect later calls. | cam |
| 380 | plan = self.plan | Assignment / annotation | Updates plan from self.plan. | Evaluated in T2MappingNode.publish_status; state changes may affect later calls. | plan |
| 381 | state = self.body_state | Assignment / annotation | Updates state from self.body_state. | Evaluated in T2MappingNode.publish_status; state changes may affect later calls. | state |
| 382 | angles = state.get("angles", {}) | Assignment / annotation | Updates angles from state.get('angles', {}). | Evaluated in T2MappingNode.publish_status; state changes may affect later calls. | angles |
| 383 | status = { | Assignment / annotation | Updates status from {'stamp': now + wall_minus_mono, 'uptime_s': round(now - self.started, 1), 'errors': self.errors, 'camera_info': {'topic': self.camera_info_topic, 'frame': cam…. | Evaluated in T2MappingNode.publish_status; state changes may affect later calls. | status |
| 384 | "stamp": now + wall_minus_mono, | Statement / continuation | Contributes "stamp": now + wall_minus_mono, to the surrounding expression, declaration or configuration. | Interpreted in T2MappingNode.publish_status; effects depend on adjacent lines. | Enclosing construct |
| 385 | "uptime_s": round(now - self.started, 1), | Function or method call | Applies round to now - self.started, 1. | Runs when T2MappingNode.publish_status reaches the expression. | round |
| 386 | "errors": self.errors, | Statement / continuation | Contributes "errors": self.errors, to the surrounding expression, declaration or configuration. | Interpreted in T2MappingNode.publish_status; effects depend on adjacent lines. | Enclosing construct |
| 387 | "camera_info": {"topic": self.camera_info_topic, "frame": cam.get("frame"), "width": cam.get("width"), "height": cam.get("height"), | Function or method call | Applies cam.get to 'frame'. | Runs when T2MappingNode.publish_status reaches the expression. | cam.get |
| 388 | "rate_hz": rates["camera_info"].hz(now), "age_s": rates["camera_info"].age(now)}, | Function or method call | Applies rates['camera_info'].hz to now. | Runs when T2MappingNode.publish_status reaches the expression. | rates['camera_info'].hz |
| 389 | "low_state": {"topic": self.low_state_topic, "rate_hz": rates["low_state"].hz(now), "age_s": rates["low_state"].age(now), | Function or method call | Applies rates['low_state'].hz to now. | Runs when T2MappingNode.publish_status reaches the expression. | rates['low_state'].hz |
| 390 | "joints": state.get("joints")}, | Function or method call | Applies state.get to 'joints'. | Runs when T2MappingNode.publish_status reaches the expression. | state.get |
| 391 | "imu": {"source": self.imu_source, "robot_topic": self.robot_imu_topic, "frame": self.imu_frame if self.imu_source else None, | Statement / continuation | Contributes "imu": {"source": self.imu_source, "robot_topic": self.robot_imu_topic, "frame": self.imu_frame if self.imu_source else None, to the surrounding expression, declaration or configuration. | Interpreted in T2MappingNode.publish_status; effects depend on adjacent lines. | Enclosing construct |
| 392 | "robot_rate_hz": rates["robot_imu"].hz(now), "rate_hz": rates["imu_out"].hz(now), "age_s": rates["imu_out"].age(now), | Function or method call | Applies rates['robot_imu'].hz to now. | Runs when T2MappingNode.publish_status reaches the expression. | rates['robot_imu'].hz |
| 393 | "warning": self.imu_warning}, | Statement / continuation | Contributes "warning": self.imu_warning}, to the surrounding expression, declaration or configuration. | Interpreted in T2MappingNode.publish_status; effects depend on adjacent lines. | Enclosing construct |
| 394 | "clock": {"mode": self.clock.mode(wall_minus_mono), "offset_s": r(self.clock.wall_offset_s(wall_minus_mono), 3)}, | Function or method call | Applies self.clock.mode to wall_minus_mono. | Runs when T2MappingNode.publish_status reaches the expression. | self.clock.mode |
| 395 | "tf": None if plan is None else {"camera_frame": plan.camera_frame, "ground_parent": plan.ground_parent, | Statement / continuation | Contributes "tf": None if plan is None else {"camera_frame": plan.camera_frame, "ground_parent": plan.ground_parent, to the surrounding expression, declaration or configuration. | Interpreted in T2MappingNode.publish_status; effects depend on adjacent lines. | Enclosing construct |
| 396 | "head_joints": plan.head_joints, "camera_mount": plan.camera_mount, | Statement / continuation | Contributes "head_joints": plan.head_joints, "camera_mount": plan.camera_mount, to the surrounding expression, declaration or configuration. | Interpreted in T2MappingNode.publish_status; effects depend on adjacent lines. | Enclosing construct |
| 397 | "bridge": plan.bridge, "detail": plan.detail, "warnings": plan.warnings}, | Statement / continuation | Contributes "bridge": plan.bridge, "detail": plan.detail, "warnings": plan.warnings}, to the surrounding expression, declaration or configuration. | Interpreted in T2MappingNode.publish_status; effects depend on adjacent lines. | Enclosing construct |
| 398 | "body": {"height_m": r(state.get("height")), "roll": r(state.get("roll")), "pitch": r(state.get("pitch")), | Function or method call | Applies r to state.get('height'). | Runs when T2MappingNode.publish_status reaches the expression. | r |
| 399 | "head_yaw": r(angles.get(self.kin.head_yaw.name)), "head_pitch": r(angles.get(self.kin.head_pitch.name))}, | Function or method call | Applies r to angles.get(self.kin.head_yaw.name). | Runs when T2MappingNode.publish_status reaches the expression. | r |
| 400 | "odometry": {**self.odom_info, "rate_hz": rates["odom_info"].hz(now), "age_s": rates["odom_info"].age(now), | Function or method call | Applies rates['odom_info'].hz to now. | Runs when T2MappingNode.publish_status reaches the expression. | rates['odom_info'].hz |
| 401 | "lost_events": self.lost_events}, | Statement / continuation | Contributes "lost_events": self.lost_events}, to the surrounding expression, declaration or configuration. | Interpreted in T2MappingNode.publish_status; effects depend on adjacent lines. | Enclosing construct |
| 402 | "slam": {**self.slam, "rate_hz": rates["info"].hz(now), "age_s": rates["info"].age(now), "loop_closures": self.loop_closures, | Function or method call | Applies rates['info'].hz to now. | Runs when T2MappingNode.publish_status reaches the expression. | rates['info'].hz |
| 403 | "proximity_links": self.proximity}, | Statement / continuation | Contributes "proximity_links": self.proximity}, to the surrounding expression, declaration or configuration. | Interpreted in T2MappingNode.publish_status; effects depend on adjacent lines. | Enclosing construct |
| 404 | "pose": self.pose(), | Function or method call | Applies self.pose to the configured arguments. | Runs when T2MappingNode.publish_status reaches the expression. | self.pose |
| 405 | "path": self.path, | Statement / continuation | Contributes "path": self.path, to the surrounding expression, declaration or configuration. | Interpreted in T2MappingNode.publish_status; effects depend on adjacent lines. | Enclosing construct |
| 406 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 407 | self.status_pub.publish(String(data=json.dumps(status, separators=(",", ":")))) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | String(data=json.dumps(status, separators=(',', ':'))). Runs in T2MappingNode.publish_status. | self.status_pub.publish |
| 408 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 409 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 410 | def main(argv: Optional[list[str]] = None) -&gt; int: | Function definition | Binds main with arguments argv: Optional[list[str]]=None . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 411 | rclpy.init(args=argv if argv is not None else sys.argv) | Function or method call | Applies rclpy.init to the configured arguments. | Runs when main reaches the expression. | rclpy.init |
| 412 | node = T2MappingNode() | Assignment / annotation | Updates node from T2MappingNode(). | Evaluated in main; state changes may affect later calls. | node |
| 413 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 414 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 415 | except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException): | Statement / continuation | Contributes except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 416 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 417 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 418 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |
| 419 | rclpy.try_shutdown() | Function or method call | Applies rclpy.try_shutdown to the configured arguments. | Runs when main reaches the expression. | rclpy.try_shutdown |
| 420 | return 0 | Return | Exits with 0. | Control and any result return to the caller. | Caller |
| 421 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 422 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 423 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 424 | sys.exit(main()) | Function or method call | Applies sys.exit to main(). | Runs when module / file scope reaches the expression. | sys.exit |

<a id="f-fa2923243465b1"></a>

#### 10.372 Booster_T2/dashboard/backend/mapping/t2_rtabmap.launch.py

- Package and format — · python · dashboard Python service. 132 lines.
- Role ROS launch graph for t2 rtabmap.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf).
- Referenced by No incoming static filename match.
- Definitions _bool L73, _nodes L77, generate_launch_description L116.

**Original source with line numbers**

```python
    1  """RTAB-Map mapping of the Booster T2: head RGB-D camera + IMU (ROS 2 Humble, RTAB-Map 0.23).
    2  
    3  The dashboard starts it (Navigation page, ``app/services/mapping_runtime.py``);
    4  by hand, from a shell with ROS 2 and ros2_ws sourced::
    5  
    6      ros2 launch ~/robot_project/booster_t2/dashboard/backend/mapping/t2_rtabmap.launch.py \\
    7          rgb_topic:=/camera/head/color/image_raw \\
    8          depth_topic:=/camera/head/aligned_depth_to_color/image_raw \\
    9          camera_info_topic:=/camera/head/color/camera_info new_map:=true
   10  
   11  Nodes (namespace /booster_t2/mapping; TF map -> t2_vo_odom -> t2_ground -> trunk -> head -> camera):
   12  
   13  * ``rgbd_sync``: colour + depth (registered to colour) + camera info -> ``rgbd_image``;
   14  * ``rgbd_odometry``: visual odometry of the ground frame, initialised and kept
   15    gravity-aligned by the IMU (``wait_imu_to_init``); it publishes ``odom`` only
   16    (``t2_mapping`` publishes it as TF unless the robot's /tf already places the trunk);
   17  * ``rtabmap``: the SLAM graph, loop closures and the 2D occupancy grid ``map``
   18    from the depth image (obstacles 0.08 – 1.9 m above the floor);
   19  * ``t2_mapping``: the IMU, the T2's missing TF and the status for the dashboard.
   20  
   21  Reads the robot's topics only; publishes nothing the robot subscribes to.
   22  """
   23  
   24  import os
   25  
   26  from launch import LaunchDescription
   27  from launch.actions import DeclareLaunchArgument, ExecuteProcess, OpaqueFunction
   28  from launch.substitutions import LaunchConfiguration
   29  from launch_ros.actions import Node
   30  
   31  BACKEND_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
   32  NAMESPACE = "/booster_t2/mapping"
   33  GROUND_FRAME = "t2_ground"
   34  ODOM_FRAME = "t2_vo_odom"
   35  MAP_FRAME = "map"
   36  BEST_EFFORT = 2  # RTAB-Map QoS: matches both best-effort and reliable publishers
   37  QUIET = ["--log-level", "warn"]  # RTAB-Map logs every frame at info; the dashboard keeps warnings and errors
   38  
   39  # RTAB-Map parameters (strings, as RTAB-Map expects them).
   40  SLAM_PARAMETERS = {
   41      "Rtabmap/DetectionRate": "1",
   42      "RGBD/CreateOccupancyGrid": "true",
   43      "RGBD/LinearUpdate": "0.1",
   44      "RGBD/AngularUpdate": "0.1",
   45      "Mem/IncrementalMemory": "true",
   46      "Mem/InitWMWithAllNodes": "false",
   47      "Reg/Force3DoF": "false",
   48      "Optimizer/GravitySigma": "0.3",
   49      "Vis/MinInliers": "15",
   50      # 2D occupancy grid from the depth image, heights above the ground frame (the floor).
   51      "Grid/Sensor": "1",
   52      "Grid/3D": "false",
   53      "Grid/CellSize": "0.05",
   54      "Grid/RangeMax": "4.0",
   55      "Grid/RayTracing": "true",
   56      "Grid/NormalsSegmentation": "false",
   57      "Grid/MaxGroundHeight": "0.08",
   58      "Grid/MaxObstacleHeight": "1.9",
   59      # The robot's own arms in front of the camera are not obstacles.
   60      "Grid/FootprintLength": "0.5",
   61      "Grid/FootprintWidth": "0.7",
   62      "Grid/FootprintHeight": "2.0",
   63  }
   64  ODOM_PARAMETERS = {
   65      "Odom/Strategy": "0",
   66      # A lost frame restarts odometry from its last pose (RTAB-Map links the new session when it recognises a place).
   67      "Odom/ResetCountdown": "1",
   68      "Vis/MinInliers": "15",
   69      "Reg/Force3DoF": "false",
   70  }
   71  
   72  
   73  def _bool(context, name):
   74      return LaunchConfiguration(name).perform(context).strip().lower() in ("1", "true", "yes")
   75  
   76  
   77  def _nodes(context, *_args, **_kwargs):
   78      arg = lambda name: LaunchConfiguration(name).perform(context)  # noqa: E731
   79      imu = f"{NAMESPACE}/imu"
   80      common = {"frame_id": GROUND_FRAME, "wait_for_transform": 0.2, "qos_imu": BEST_EFFORT}
   81      env = {"PYTHONPATH": os.pathsep.join(p for p in (BACKEND_DIR, os.environ.get("PYTHONPATH", "")) if p)}
   82      t2_node = ExecuteProcess(
   83          cmd=["python3", "-m", "mapping.t2_mapping_node", "--ros-args", "-r", f"__ns:={NAMESPACE}",
   84               "-p", f"camera_info_topic:={arg('camera_info_topic')}",
   85               "-p", f"low_state_topic:={arg('low_state_topic')}",
   86               "-p", f"robot_imu_topic:={arg('robot_imu_topic')}",
   87               "-p", f"imu_source:={arg('imu_source')}",
   88               "-p", f"ground_frame:={GROUND_FRAME}", "-p", f"odom_frame:={ODOM_FRAME}", "-p", f"map_frame:={MAP_FRAME}",
   89               *(["-p", f"urdf_path:={arg('urdf_path')}"] if arg("urdf_path") else [])],
   90          cwd=BACKEND_DIR, additional_env=env, output="screen", name="t2_mapping",
   91      )
   92      rgbd_sync = Node(
   93          package="rtabmap_sync", executable="rgbd_sync", name="rgbd_sync", namespace=NAMESPACE, output="screen", ros_arguments=QUIET,
   94          parameters=[{"approx_sync": True, "approx_sync_max_interval": 0.05, "qos": BEST_EFFORT, "qos_camera_info": BEST_EFFORT,
   95                       "decimation": int(arg("decimation")), "topic_queue_size": 2, "sync_queue_size": 10,
   96                       "image_transport": arg("image_transport"), "depth_transport": arg("depth_transport")}],
   97          remappings=[("rgb/image", arg("rgb_topic")), ("depth/image", arg("depth_topic")), ("rgb/camera_info", arg("camera_info_topic"))],
   98      )
   99      odometry = Node(
  100          package="rtabmap_odom", executable="rgbd_odometry", name="rgbd_odometry", namespace=NAMESPACE, output="screen", ros_arguments=QUIET,
  101          parameters=[{**common, **ODOM_PARAMETERS, "odom_frame_id": ODOM_FRAME, "publish_tf": False, "subscribe_rgbd": True,
  102                       "wait_imu_to_init": True, "max_update_rate": float(arg("odom_max_hz"))}],
  103          remappings=[("imu", imu)],
  104      )
  105      slam = Node(
  106          package="rtabmap_slam", executable="rtabmap", name="rtabmap", namespace=NAMESPACE, output="screen", ros_arguments=QUIET,
  107          parameters=[{**common, **SLAM_PARAMETERS, "map_frame_id": MAP_FRAME, "odom_frame_id": "", "publish_tf": True,
  108                       "subscribe_depth": False, "subscribe_rgb": False, "subscribe_rgbd": True, "subscribe_odom_info": True,
  109                       "approx_sync": False, "database_path": arg("database_path")}],
  110          remappings=[("imu", imu)],
  111          arguments=["--delete_db_on_start"] if _bool(context, "new_map") else [],
  112      )
  113      return [t2_node, rgbd_sync, odometry, slam]
  114  
  115  
  116  def generate_launch_description():
  117      return LaunchDescription([
  118          DeclareLaunchArgument("rgb_topic", description="Head colour image (sensor_msgs/Image)"),
  119          DeclareLaunchArgument("depth_topic", description="Head depth image registered to the colour image"),
  120          DeclareLaunchArgument("camera_info_topic", description="Camera info of the colour image"),
  121          DeclareLaunchArgument("database_path", default_value=os.path.expanduser("~/.local/share/robot_dashboard/mapping/rtabmap.db")),
  122          DeclareLaunchArgument("new_map", default_value="true", description="true: start a new map; false: continue the database"),
  123          DeclareLaunchArgument("decimation", default_value="1", description="Image decimation in rgbd_sync (2 halves the resolution)"),
  124          DeclareLaunchArgument("image_transport", default_value="raw", description="raw | compressed (rgb_topic is then the base topic)"),
  125          DeclareLaunchArgument("depth_transport", default_value="raw", description="raw | compressedDepth"),
  126          DeclareLaunchArgument("odom_max_hz", default_value="15.0", description="Odometry processing rate limit"),
  127          DeclareLaunchArgument("low_state_topic", default_value="/low_state"),
  128          DeclareLaunchArgument("robot_imu_topic", default_value="/imu/data"),
  129          DeclareLaunchArgument("imu_source", default_value="auto", description="auto | robot (/imu/data) | low_state"),
  130          DeclareLaunchArgument("urdf_path", default_value="", description="T2 URDF (default: the project's T2_31dof)"),
  131          OpaqueFunction(function=_nodes),
  132      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """RTAB-Map mapping of the Booster T2: head RGB-D camera + IMU (ROS 2 Humble, RTAB-Map 0.23). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The dashboard starts it (Navigation page, ``app/services/mapping_runtime.py``); | Statement / continuation | Contributes The dashboard starts it (Navigation page, ``app/services/mapping_runtime.py``); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | by hand, from a shell with ROS 2 and ros2_ws sourced:: | Statement / continuation | Contributes by hand, from a shell with ROS 2 and ros2_ws sourced:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | ros2 launch ~/robot_project/booster_t2/dashboard/backend/mapping/t2_rtabmap.launch.py \\\\ | Statement / continuation | Contributes ros2 launch ~/robot_project/booster_t2/dashboard/backend/mapping/t2_rtabmap.launch.py \\\\ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | rgb_topic:=/camera/head/color/image_raw \\\\ | Statement / continuation | Contributes rgb_topic:=/camera/head/color/image_raw \\\\ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | depth_topic:=/camera/head/aligned_depth_to_color/image_raw \\\\ | Statement / continuation | Contributes depth_topic:=/camera/head/aligned_depth_to_color/image_raw \\\\ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | camera_info_topic:=/camera/head/color/camera_info new_map:=true | Statement / continuation | Contributes camera_info_topic:=/camera/head/color/camera_info new_map:=true to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | Nodes (namespace /booster_t2/mapping; TF map -&gt; t2_vo_odom -&gt; t2_ground -&gt; trunk -&gt; head -&gt; camera): | Statement / continuation | Contributes Nodes (namespace /booster_t2/mapping; TF map -&gt; t2_vo_odom -&gt; t2_ground -&gt; trunk -&gt; head -&gt; camera): to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | * ``rgbd_sync``: colour + depth (registered to colour) + camera info -&gt; ``rgbd_image``; | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | * ``rgbd_odometry``: visual odometry of the ground frame, initialised and kept | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | gravity-aligned by the IMU (``wait_imu_to_init``); it publishes ``odom`` only | Statement / continuation | Contributes gravity-aligned by the IMU (``wait_imu_to_init``); it publishes ``odom`` only to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | (``t2_mapping`` publishes it as TF unless the robot's /tf already places the trunk); | Statement / continuation | Contributes (``t2_mapping`` publishes it as TF unless the robot's /tf already places the trunk); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | * ``rtabmap``: the SLAM graph, loop closures and the 2D occupancy grid ``map`` | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | from the depth image (obstacles 0.08 – 1.9 m above the floor); | Statement / continuation | Contributes from the depth image (obstacles 0.08 – 1.9 m above the floor); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | * ``t2_mapping``: the IMU, the T2's missing TF and the status for the dashboard. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | Reads the robot's topics only; publishes nothing the robot subscribes to. | Statement / continuation | Contributes Reads the robot's topics only; publishes nothing the robot subscribes to. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from launch.actions import DeclareLaunchArgument, ExecuteProcess, OpaqueFunction | Python import | from launch.actions import DeclareLaunchArgument, ExecuteProcess, OpaqueFunction | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from launch.substitutions import LaunchConfiguration | Python import | from launch.substitutions import LaunchConfiguration | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | BACKEND_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) | Assignment / annotation | Updates BACKEND_DIR from os.path.dirname(os.path.dirname(os.path.abspath(__file__))). | Evaluated in module / file scope; state changes may affect later calls. | BACKEND_DIR |
| 32 | NAMESPACE = "/booster_t2/mapping" | Assignment / annotation | Updates NAMESPACE from '/booster_t2/mapping'. | Evaluated in module / file scope; state changes may affect later calls. | NAMESPACE |
| 33 | GROUND_FRAME = "t2_ground" | Assignment / annotation | Updates GROUND_FRAME from 't2_ground'. | Evaluated in module / file scope; state changes may affect later calls. | GROUND_FRAME |
| 34 | ODOM_FRAME = "t2_vo_odom" | Assignment / annotation | Updates ODOM_FRAME from 't2_vo_odom'. | Evaluated in module / file scope; state changes may affect later calls. | ODOM_FRAME |
| 35 | MAP_FRAME = "map" | Assignment / annotation | Updates MAP_FRAME from 'map'. | Evaluated in module / file scope; state changes may affect later calls. | MAP_FRAME |
| 36 | BEST_EFFORT = 2  # RTAB-Map QoS: matches both best-effort and reliable publishers | Assignment / annotation | Updates BEST_EFFORT from 2. | Evaluated in module / file scope; state changes may affect later calls. | BEST_EFFORT |
| 37 | QUIET = ["--log-level", "warn"]  # RTAB-Map logs every frame at info; the dashboard keeps warnings and errors | Assignment / annotation | Updates QUIET from ['--log-level', 'warn']. | Evaluated in module / file scope; state changes may affect later calls. | QUIET |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | # RTAB-Map parameters (strings, as RTAB-Map expects them). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | SLAM_PARAMETERS = { | Assignment / annotation | Updates SLAM_PARAMETERS from {'Rtabmap/DetectionRate': '1', 'RGBD/CreateOccupancyGrid': 'true', 'RGBD/LinearUpdate': '0.1', 'RGBD/AngularUpdate': '0.1', 'Mem/IncrementalMemory': 'true', 'M…. | Evaluated in module / file scope; state changes may affect later calls. | SLAM_PARAMETERS |
| 41 | "Rtabmap/DetectionRate": "1", | Statement / continuation | Contributes "Rtabmap/DetectionRate": "1", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | "RGBD/CreateOccupancyGrid": "true", | Statement / continuation | Contributes "RGBD/CreateOccupancyGrid": "true", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | "RGBD/LinearUpdate": "0.1", | Statement / continuation | Contributes "RGBD/LinearUpdate": "0.1", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | "RGBD/AngularUpdate": "0.1", | Statement / continuation | Contributes "RGBD/AngularUpdate": "0.1", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | "Mem/IncrementalMemory": "true", | Statement / continuation | Contributes "Mem/IncrementalMemory": "true", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | "Mem/InitWMWithAllNodes": "false", | Statement / continuation | Contributes "Mem/InitWMWithAllNodes": "false", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | "Reg/Force3DoF": "false", | Statement / continuation | Contributes "Reg/Force3DoF": "false", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | "Optimizer/GravitySigma": "0.3", | Statement / continuation | Contributes "Optimizer/GravitySigma": "0.3", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | "Vis/MinInliers": "15", | Statement / continuation | Contributes "Vis/MinInliers": "15", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | # 2D occupancy grid from the depth image, heights above the ground frame (the floor). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 51 | "Grid/Sensor": "1", | Statement / continuation | Contributes "Grid/Sensor": "1", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | "Grid/3D": "false", | Statement / continuation | Contributes "Grid/3D": "false", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | "Grid/CellSize": "0.05", | Statement / continuation | Contributes "Grid/CellSize": "0.05", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | "Grid/RangeMax": "4.0", | Statement / continuation | Contributes "Grid/RangeMax": "4.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | "Grid/RayTracing": "true", | Statement / continuation | Contributes "Grid/RayTracing": "true", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | "Grid/NormalsSegmentation": "false", | Statement / continuation | Contributes "Grid/NormalsSegmentation": "false", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | "Grid/MaxGroundHeight": "0.08", | Statement / continuation | Contributes "Grid/MaxGroundHeight": "0.08", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | "Grid/MaxObstacleHeight": "1.9", | Statement / continuation | Contributes "Grid/MaxObstacleHeight": "1.9", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | # The robot's own arms in front of the camera are not obstacles. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | "Grid/FootprintLength": "0.5", | Statement / continuation | Contributes "Grid/FootprintLength": "0.5", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | "Grid/FootprintWidth": "0.7", | Statement / continuation | Contributes "Grid/FootprintWidth": "0.7", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | "Grid/FootprintHeight": "2.0", | Statement / continuation | Contributes "Grid/FootprintHeight": "2.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | ODOM_PARAMETERS = { | Assignment / annotation | Updates ODOM_PARAMETERS from {'Odom/Strategy': '0', 'Odom/ResetCountdown': '1', 'Vis/MinInliers': '15', 'Reg/Force3DoF': 'false'}. | Evaluated in module / file scope; state changes may affect later calls. | ODOM_PARAMETERS |
| 65 | "Odom/Strategy": "0", | Statement / continuation | Contributes "Odom/Strategy": "0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | # A lost frame restarts odometry from its last pose (RTAB-Map links the new session when it recognises a place). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 67 | "Odom/ResetCountdown": "1", | Statement / continuation | Contributes "Odom/ResetCountdown": "1", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | "Vis/MinInliers": "15", | Statement / continuation | Contributes "Vis/MinInliers": "15", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | "Reg/Force3DoF": "false", | Statement / continuation | Contributes "Reg/Force3DoF": "false", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | def _bool(context, name): | Function definition | Binds _bool with arguments context, name . | Defines the callable during module or class initialization; body runs on invocation. | _bool |
| 74 | return LaunchConfiguration(name).perform(context).strip().lower() in ("1", "true", "yes") | Return | Exits with LaunchConfiguration(name).perform(context).strip().lower() in ('1', 'true', 'yes'). | Control and any result return to the caller. | Caller |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | def _nodes(context, *_args, **_kwargs): | Function definition | Binds _nodes with arguments context, *_args, **_kwargs . | Defines the callable during module or class initialization; body runs on invocation. | _nodes |
| 78 | arg = lambda name: LaunchConfiguration(name).perform(context)  # noqa: E731 | Assignment / annotation | Updates arg from lambda name: LaunchConfiguration(name).perform(context). | Evaluated in _nodes; state changes may affect later calls. | arg |
| 79 | imu = f"{NAMESPACE}/imu" | Assignment / annotation | Updates imu from f'{NAMESPACE}/imu'. | Evaluated in _nodes; state changes may affect later calls. | imu |
| 80 | common = {"frame_id": GROUND_FRAME, "wait_for_transform": 0.2, "qos_imu": BEST_EFFORT} | Assignment / annotation | Updates common from {'frame_id': GROUND_FRAME, 'wait_for_transform': 0.2, 'qos_imu': BEST_EFFORT}. | Evaluated in _nodes; state changes may affect later calls. | common |
| 81 | env = {"PYTHONPATH": os.pathsep.join(p for p in (BACKEND_DIR, os.environ.get("PYTHONPATH", "")) if p)} | Assignment / annotation | Updates env from {'PYTHONPATH': os.pathsep.join((p for p in (BACKEND_DIR, os.environ.get('PYTHONPATH', '')) if p))}. | Evaluated in _nodes; state changes may affect later calls. | env |
| 82 | t2_node = ExecuteProcess( | API call | Invokes ExecuteProcess with the resolved arguments. | cmd=['python3', '-m', 'mapping.t2_mapping_node', '--ros-args', '-r', f'__ns:={NAMESPACE}', '-p', f'camera_info_topic:={arg('camera_info_topic')}', '-p', f'low_state_topic:={a…. Runs in _nodes. | ExecuteProcess |
| 83 | cmd=["python3", "-m", "mapping.t2_mapping_node", "--ros-args", "-r", f"__ns:={NAMESPACE}", | Statement / continuation | Contributes cmd=["python3", "-m", "mapping.t2_mapping_node", "--ros-args", "-r", f"__ns:={NAMESPACE}", to the surrounding expression, declaration or configuration. | Interpreted in _nodes; effects depend on adjacent lines. | Enclosing construct |
| 84 | "-p", f"camera_info_topic:={arg('camera_info_topic')}", | Function or method call | Applies arg to 'camera_info_topic'. | Runs when _nodes reaches the expression. | arg |
| 85 | "-p", f"low_state_topic:={arg('low_state_topic')}", | Function or method call | Applies arg to 'low_state_topic'. | Runs when _nodes reaches the expression. | arg |
| 86 | "-p", f"robot_imu_topic:={arg('robot_imu_topic')}", | Function or method call | Applies arg to 'robot_imu_topic'. | Runs when _nodes reaches the expression. | arg |
| 87 | "-p", f"imu_source:={arg('imu_source')}", | Function or method call | Applies arg to 'imu_source'. | Runs when _nodes reaches the expression. | arg |
| 88 | "-p", f"ground_frame:={GROUND_FRAME}", "-p", f"odom_frame:={ODOM_FRAME}", "-p", f"map_frame:={MAP_FRAME}", | Statement / continuation | Contributes "-p", f"ground_frame:={GROUND_FRAME}", "-p", f"odom_frame:={ODOM_FRAME}", "-p", f"map_frame:={MAP_FRAME}", to the surrounding expression, declaration or configuration. | Interpreted in _nodes; effects depend on adjacent lines. | Enclosing construct |
| 89 | *(["-p", f"urdf_path:={arg('urdf_path')}"] if arg("urdf_path") else [])], | Function or method call | Applies arg to 'urdf_path'. | Runs when _nodes reaches the expression. | arg |
| 90 | cwd=BACKEND_DIR, additional_env=env, output="screen", name="t2_mapping", | Statement / continuation | Contributes cwd=BACKEND_DIR, additional_env=env, output="screen", name="t2_mapping", to the surrounding expression, declaration or configuration. | Interpreted in _nodes; effects depend on adjacent lines. | Enclosing construct |
| 91 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 | rgbd_sync = Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='rtabmap_sync', executable='rgbd_sync', name='rgbd_sync', namespace=NAMESPACE, output='screen', ros_arguments=QUIET, parameters=[{'approx_sync': True, 'approx_sync_ma…. Runs in _nodes. | Node |
| 93 | package="rtabmap_sync", executable="rgbd_sync", name="rgbd_sync", namespace=NAMESPACE, output="screen", ros_arguments=QUIET, | Statement / continuation | Contributes package="rtabmap_sync", executable="rgbd_sync", name="rgbd_sync", namespace=NAMESPACE, output="screen", ros_arguments=QUIET, to the surrounding expression, declaration or configuration. | Interpreted in _nodes; effects depend on adjacent lines. | Enclosing construct |
| 94 | parameters=[{"approx_sync": True, "approx_sync_max_interval": 0.05, "qos": BEST_EFFORT, "qos_camera_info": BEST_EFFORT, | Statement / continuation | Contributes parameters=[{"approx_sync": True, "approx_sync_max_interval": 0.05, "qos": BEST_EFFORT, "qos_camera_info": BEST_EFFORT, to the surrounding expression, declaration or configuration. | Interpreted in _nodes; effects depend on adjacent lines. | Enclosing construct |
| 95 | "decimation": int(arg("decimation")), "topic_queue_size": 2, "sync_queue_size": 10, | Function or method call | Applies int to arg('decimation'). | Runs when _nodes reaches the expression. | int |
| 96 | "image_transport": arg("image_transport"), "depth_transport": arg("depth_transport")}], | Function or method call | Applies arg to 'image_transport'. | Runs when _nodes reaches the expression. | arg |
| 97 | remappings=[("rgb/image", arg("rgb_topic")), ("depth/image", arg("depth_topic")), ("rgb/camera_info", arg("camera_info_topic"))], | Function or method call | Applies arg to 'rgb_topic'. | Runs when _nodes reaches the expression. | arg |
| 98 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 | odometry = Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='rtabmap_odom', executable='rgbd_odometry', name='rgbd_odometry', namespace=NAMESPACE, output='screen', ros_arguments=QUIET, parameters=[{**common, **ODOM_PARAMETERS,…. Runs in _nodes. | Node |
| 100 | package="rtabmap_odom", executable="rgbd_odometry", name="rgbd_odometry", namespace=NAMESPACE, output="screen", ros_arguments=QUIET, | Statement / continuation | Contributes package="rtabmap_odom", executable="rgbd_odometry", name="rgbd_odometry", namespace=NAMESPACE, output="screen", ros_arguments=QUIET, to the surrounding expression, declaration or configuration. | Interpreted in _nodes; effects depend on adjacent lines. | Enclosing construct |
| 101 | parameters=[{**common, **ODOM_PARAMETERS, "odom_frame_id": ODOM_FRAME, "publish_tf": False, "subscribe_rgbd": True, | Statement / continuation | Contributes parameters=[{**common, **ODOM_PARAMETERS, "odom_frame_id": ODOM_FRAME, "publish_tf": False, "subscribe_rgbd": True, to the surrounding expression, declaration or configuration. | Interpreted in _nodes; effects depend on adjacent lines. | Enclosing construct |
| 102 | "wait_imu_to_init": True, "max_update_rate": float(arg("odom_max_hz"))}], | Function or method call | Applies float to arg('odom_max_hz'). | Runs when _nodes reaches the expression. | float |
| 103 | remappings=[("imu", imu)], | Statement / continuation | Contributes remappings=[("imu", imu)], to the surrounding expression, declaration or configuration. | Interpreted in _nodes; effects depend on adjacent lines. | Enclosing construct |
| 104 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 | slam = Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='rtabmap_slam', executable='rtabmap', name='rtabmap', namespace=NAMESPACE, output='screen', ros_arguments=QUIET, parameters=[{**common, **SLAM_PARAMETERS, 'map_frame_…. Runs in _nodes. | Node |
| 106 | package="rtabmap_slam", executable="rtabmap", name="rtabmap", namespace=NAMESPACE, output="screen", ros_arguments=QUIET, | Statement / continuation | Contributes package="rtabmap_slam", executable="rtabmap", name="rtabmap", namespace=NAMESPACE, output="screen", ros_arguments=QUIET, to the surrounding expression, declaration or configuration. | Interpreted in _nodes; effects depend on adjacent lines. | Enclosing construct |
| 107 | parameters=[{**common, **SLAM_PARAMETERS, "map_frame_id": MAP_FRAME, "odom_frame_id": "", "publish_tf": True, | Statement / continuation | Contributes parameters=[{**common, **SLAM_PARAMETERS, "map_frame_id": MAP_FRAME, "odom_frame_id": "", "publish_tf": True, to the surrounding expression, declaration or configuration. | Interpreted in _nodes; effects depend on adjacent lines. | Enclosing construct |
| 108 | "subscribe_depth": False, "subscribe_rgb": False, "subscribe_rgbd": True, "subscribe_odom_info": True, | Statement / continuation | Contributes "subscribe_depth": False, "subscribe_rgb": False, "subscribe_rgbd": True, "subscribe_odom_info": True, to the surrounding expression, declaration or configuration. | Interpreted in _nodes; effects depend on adjacent lines. | Enclosing construct |
| 109 | "approx_sync": False, "database_path": arg("database_path")}], | Function or method call | Applies arg to 'database_path'. | Runs when _nodes reaches the expression. | arg |
| 110 | remappings=[("imu", imu)], | Statement / continuation | Contributes remappings=[("imu", imu)], to the surrounding expression, declaration or configuration. | Interpreted in _nodes; effects depend on adjacent lines. | Enclosing construct |
| 111 | arguments=["--delete_db_on_start"] if _bool(context, "new_map") else [], | Function or method call | Applies _bool to context, 'new_map'. | Runs when _nodes reaches the expression. | _bool |
| 112 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | return [t2_node, rgbd_sync, odometry, slam] | Return | Exits with [t2_node, rgbd_sync, odometry, slam]. | Control and any result return to the caller. | Caller |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 117 | return LaunchDescription([ | Return | Exits with LaunchDescription([DeclareLaunchArgument('rgb_topic', description='Head colour image (sensor_msgs/Image)'), DeclareLaunchArgument('depth_topic',…. | Control and any result return to the caller. | Caller |
| 118 | DeclareLaunchArgument("rgb_topic", description="Head colour image (sensor_msgs/Image)"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rgb_topic', description='Head colour image (sensor_msgs/Image)'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 119 | DeclareLaunchArgument("depth_topic", description="Head depth image registered to the colour image"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'depth_topic', description='Head depth image registered to the colour image'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 120 | DeclareLaunchArgument("camera_info_topic", description="Camera info of the colour image"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'camera_info_topic', description='Camera info of the colour image'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 121 | DeclareLaunchArgument("database_path", default_value=os.path.expanduser("~/.local/share/robot_dashboard/mapping/rtabmap.db")), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'database_path', default_value=os.path.expanduser('~/.local/share/robot_dashboard/mapping/rtabmap.db'). Runs in generate_launch_description. | DeclareLaunchArgument |
| 122 | DeclareLaunchArgument("new_map", default_value="true", description="true: start a new map; false: continue the database"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'new_map', default_value='true', description='true: start a new map; false: continue the database'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 123 | DeclareLaunchArgument("decimation", default_value="1", description="Image decimation in rgbd_sync (2 halves the resolution)"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'decimation', default_value='1', description='Image decimation in rgbd_sync (2 halves the resolution)'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 124 | DeclareLaunchArgument("image_transport", default_value="raw", description="raw \| compressed (rgb_topic is then the base topic)"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'image_transport', default_value='raw', description='raw \| compressed (rgb_topic is then the base topic)'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 125 | DeclareLaunchArgument("depth_transport", default_value="raw", description="raw \| compressedDepth"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'depth_transport', default_value='raw', description='raw \| compressedDepth'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 126 | DeclareLaunchArgument("odom_max_hz", default_value="15.0", description="Odometry processing rate limit"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'odom_max_hz', default_value='15.0', description='Odometry processing rate limit'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 127 | DeclareLaunchArgument("low_state_topic", default_value="/low_state"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'low_state_topic', default_value='/low_state'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 128 | DeclareLaunchArgument("robot_imu_topic", default_value="/imu/data"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'robot_imu_topic', default_value='/imu/data'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 129 | DeclareLaunchArgument("imu_source", default_value="auto", description="auto \| robot (/imu/data) \| low_state"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'imu_source', default_value='auto', description='auto \| robot (/imu/data) \| low_state'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 130 | DeclareLaunchArgument("urdf_path", default_value="", description="T2 URDF (default: the project's T2_31dof)"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'urdf_path', default_value='', description="T2 URDF (default: the project's T2_31dof)". Runs in generate_launch_description. | DeclareLaunchArgument |
| 131 | OpaqueFunction(function=_nodes), | Function or method call | Applies OpaqueFunction to the configured arguments. | Runs when generate_launch_description reaches the expression. | OpaqueFunction |
| 132 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-93df2b89af0148"></a>

#### 10.373 Booster_T2/dashboard/backend/perception_worker/__init__.py

- Package and format — · python · dashboard Python service. 6 lines.
- Role The dashboard's perception worker: a separate process the backend starts.
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```python
    1  """The dashboard's perception worker: a separate process the backend starts
    2  only while at least one perception function is switched on (Perception page).
    3  
    4  The backend process itself imports no image stack (tests/test_perception.py);
    5  ``protocol`` is the only module it shares with the worker.
    6  """
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """The dashboard's perception worker: a separate process the backend starts | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 | only while at least one perception function is switched on (Perception page). | Statement / continuation | Contributes only while at least one perception function is switched on (Perception page). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | The backend process itself imports no image stack (tests/test_perception.py); | Statement / continuation | Contributes The backend process itself imports no image stack (tests/test_perception.py); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | ``protocol`` is the only module it shares with the worker. | Statement / continuation | Contributes ``protocol`` is the only module it shares with the worker. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

