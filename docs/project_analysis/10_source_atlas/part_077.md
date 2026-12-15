# Source atlas · Part 77

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_076.md) · [Next part](part_078.md)

<a id="f-646a5ce40e335d"></a>

#### 10.952 Booster_T2/python/booster_t2_actions/port.py

- Package and format — · python · mode depends on caller. 321 lines.
- Role BoosterActionPort: the Booster application-level action authority (Stage 17)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/python/booster_t2_actions/backends.py](part_076.md#f-e4a0b962cdc94f), [Booster_T2/python/booster_t2_actions/catalog.py](part_076.md#f-a59af477ce8769), [Booster_T2/python/booster_t2_actions/lifecycle.py](part_076.md#f-1865fd5ba0c67d).
- Referenced by [Booster_T2/python/booster_t2_actions/__init__.py](part_076.md#f-ad7f854e0d4992).
- Definitions ActionPortError L43, ActionNotApproved L47, ActionProtected L53, PhysicalExecutionDisabled L59, RequestIdConflict L64, ActionBusy L70, ActionInterfaceUnavailable L76, CancelNotSupported L80, ActionEvent L86, ActionRecord L93, PortFacts L116, BoosterActionPort L129, __init__ L48, __init__ L54, __init__ L60, __init__ L65, __init__ L71, __init__ L81, terminal L111, __init__ L130, facts L152, spec L166, approved L170, submit L175, cancel L234, poll L239, get L243, active L248, records L253, _active L261, _store L264, _apply L270, _advance L290.

**Original source with line numbers**

```python
    1  """BoosterActionPort: the Booster application-level action authority (Stage 17).
    2  
    3  One boundary around the robot's EXISTING built-in actions:
    4  
    5      submit(request_id, action_id, mode)
    6          allowlist (catalog.APPROVED)       unknown / not approved   -> ActionNotApproved
    7          hazard policy                      protected action         -> ActionProtected
    8          physical policy                    physical while disabled  -> PhysicalExecutionDisabled
    9          request identity                   same id, same request    -> the existing record
   10                                             same id, other request   -> RequestIdConflict
   11          one action at a time               another one active       -> ActionBusy
   12          backend                            simulation | hardware    -> ActionRecord
   13  
   14  Callers name approved action ids only; the port picks the API id and body.
   15  Validation of the request against the robot's state happens before the
   16  port (the dashboard's Booster validation); the port enforces policy, not
   17  catalog rules. It has no gait, balance, joint or motor logic and no cancel
   18  (the SDK has none).
   19  
   20  Physical execution is off unless the port is constructed with
   21  ``physical_enabled=True``; nothing in this repository does that, and no
   22  environment variable or setting can.
   23  
   24  The port is thread-safe. Time comes from an injected clock (epoch seconds);
   25  ``poll()`` releases backend reports and applies execution timeouts.
   26  """
   27  
   28  from __future__ import annotations
   29  
   30  import threading
   31  import time
   32  from collections import OrderedDict
   33  from dataclasses import dataclass, field, replace
   34  from typing import Callable, Optional
   35  
   36  from booster_t2_actions.backends import ActionBackend, BackendUnavailable, BackendUpdate
   37  from booster_t2_actions.catalog import APPROVED, ActionSpec, Hazard
   38  from booster_t2_actions.lifecycle import INITIAL, TERMINAL, ActionState, InvalidTransition, check_transition
   39  
   40  MODES = ("simulate", "physical")
   41  
   42  
   43  class ActionPortError(RuntimeError):
   44      """A request the port refuses; nothing reached a backend."""
   45  
   46  
   47  class ActionNotApproved(ActionPortError):
   48      def __init__(self, action_id: str) -> None:
   49          super().__init__(f"'{action_id}' is not an approved Booster action")
   50          self.action_id = action_id
   51  
   52  
   53  class ActionProtected(ActionPortError):
   54      def __init__(self, spec: ActionSpec) -> None:
   55          super().__init__(f"{spec.label} is protected (it may drop the robot): not executable until operator protection exists")
   56          self.action_id = spec.action_id
   57  
   58  
   59  class PhysicalExecutionDisabled(ActionPortError):
   60      def __init__(self) -> None:
   61          super().__init__("Physical execution is disabled by policy")
   62  
   63  
   64  class RequestIdConflict(ActionPortError):
   65      def __init__(self, request_id: str) -> None:
   66          super().__init__(f"request id {request_id} is already used for a different request")
   67          self.request_id = request_id
   68  
   69  
   70  class ActionBusy(ActionPortError):
   71      def __init__(self, active: "ActionRecord") -> None:
   72          super().__init__(f"{active.label} ({active.request_id}) is still {active.state.value.lower()}; one action at a time")
   73          self.active_request_id = active.request_id
   74  
   75  
   76  class ActionInterfaceUnavailable(ActionPortError):
   77      pass
   78  
   79  
   80  class CancelNotSupported(ActionPortError):
   81      def __init__(self) -> None:
   82          super().__init__("The Booster action interface has no cancel: the SDK offers none")
   83  
   84  
   85  @dataclass(frozen=True)
   86  class ActionEvent:
   87      state: ActionState
   88      at: float
   89      reason: str
   90  
   91  
   92  @dataclass(frozen=True)
   93  class ActionRecord:
   94      request_id: str
   95      action_id: str
   96      label: str
   97      mode: str
   98      # "simulation" | "hardware"
   99      backend: str
  100      state: ActionState
  101      reason: str
  102      code: Optional[int]
  103      requested_at: float
  104      updated_at: float
  105      # When the backend took the request (ACCEPTED / RUNNING / acknowledged), None if it never did.
  106      started_at: Optional[float]
  107      finished_at: Optional[float]
  108      events: tuple[ActionEvent, ...] = field(default_factory=tuple)
  109  
  110      @property
  111      def terminal(self) -> bool:
  112          return self.state in TERMINAL
  113  
  114  
  115  @dataclass(frozen=True)
  116  class PortFacts:
  117      action_interface: bool
  118      simulation: bool
  119      simulation_reason: Optional[str]
  120      real_adapter: bool
  121      hardware_reason: Optional[str]
  122      physical_enabled: bool
  123      cancel: bool
  124  
  125  
  126  _STARTED = {ActionState.ACCEPTED, ActionState.RUNNING, ActionState.COMPLETED, ActionState.ACKNOWLEDGED, ActionState.FAILED}
  127  
  128  
  129  class BoosterActionPort:
  130      def __init__(
  131          self,
  132          *,
  133          simulation: ActionBackend,
  134          hardware: ActionBackend,
  135          physical_enabled: bool = False,
  136          clock: Callable[[], float] = time.time,
  137          history: int = 200,
  138      ) -> None:
  139          self._simulation = simulation
  140          self._hardware = hardware
  141          self._physical_enabled = bool(physical_enabled)
  142          self._clock = clock
  143          self._history = history
  144          self._records: "OrderedDict[str, ActionRecord]" = OrderedDict()
  145          self._specs: dict[str, ActionSpec] = {}
  146          self._lock = threading.Lock()
  147          # Backend reports that matched no open request (late, duplicate, foreign).
  148          self.ignored_reports = 0
  149  
  150      # ---- metadata (never touches a backend's transport) -------------------
  151  
  152      def facts(self) -> PortFacts:
  153          sim = self._simulation.unavailable_reason()
  154          hw = self._hardware.unavailable_reason()
  155          return PortFacts(
  156              action_interface=True,
  157              simulation=self._simulation.kind == "simulation" and sim is None,
  158              simulation_reason=sim,
  159              real_adapter=self._hardware.kind == "hardware",
  160              hardware_reason=hw,
  161              physical_enabled=self._physical_enabled,
  162              cancel=False,
  163          )
  164  
  165      @staticmethod
  166      def spec(action_id: str) -> Optional[ActionSpec]:
  167          return APPROVED.get(action_id)
  168  
  169      @staticmethod
  170      def approved() -> list[ActionSpec]:
  171          return list(APPROVED.values())
  172  
  173      # ---- requests -----------------------------------------------------------
  174  
  175      def submit(self, request_id: str, action_id: str, mode: str, closure: Optional[float] = None) -> ActionRecord:
  176          if mode not in MODES:
  177              raise ValueError(f"mode must be one of {MODES}")
  178          spec = APPROVED.get(action_id)
  179          if spec is None:
  180              raise ActionNotApproved(action_id)
  181          if spec.hazard == Hazard.PROTECTED and not (mode == "physical" and self._physical_enabled):
  182              raise ActionProtected(spec)
  183          if mode == "physical" and not self._physical_enabled:
  184              raise PhysicalExecutionDisabled()
  185          if action_id.startswith("hand_grasp_"):
  186              import math
  187              if closure is None or not math.isfinite(closure) or not 0 <= closure <= 1:
  188                  raise ValueError("closure must be between 0 and 1")
  189              body = dict(spec.body)
  190              body["finger_params"] = [dict(f, angle=round(1000 - closure * 650)) for f in body["finger_params"]]
  191              spec = replace(spec, body=body)
  192          with self._lock:
  193              now = self._clock()
  194              self._advance(now)
  195              existing = self._records.get(request_id)
  196              if existing is not None:
  197                  if (existing.action_id, existing.mode, dict(self._specs[request_id].body)) == (action_id, mode, dict(spec.body)):
  198                      return existing  # idempotent: no second backend start
  199                  raise RequestIdConflict(request_id)
  200              active = self._active()
  201              if active is not None:
  202                  raise ActionBusy(active)
  203              backend = self._simulation if mode == "simulate" else self._hardware
  204              reason = backend.unavailable_reason()
  205              if reason is not None:
  206                  raise ActionInterfaceUnavailable(reason)
  207              try:
  208                  update = backend.start(request_id, spec, now)
  209              except BackendUnavailable as exc:
  210                  raise ActionInterfaceUnavailable(str(exc)) from exc
  211              except Exception as exc:  # noqa: BLE001 - whether anything was sent is unknown
  212                  update = BackendUpdate(ActionState.UNCONFIRMED, f"backend error ({type(exc).__name__}): outcome unknown")
  213              if update.state not in INITIAL:
  214                  update = BackendUpdate(ActionState.UNCONFIRMED, f"invalid first report {update.state.value}: outcome unknown")
  215              record = ActionRecord(
  216                  request_id=request_id,
  217                  action_id=action_id,
  218                  label=spec.label,
  219                  mode=mode,
  220                  backend=backend.kind,
  221                  state=update.state,
  222                  reason=update.reason,
  223                  code=update.code,
  224                  requested_at=now,
  225                  updated_at=now,
  226                  started_at=now if update.state in _STARTED else None,
  227                  finished_at=now if update.state in TERMINAL else None,
  228                  events=(ActionEvent(update.state, now, update.reason),),
  229              )
  230              self._specs[request_id] = spec
  231              self._store(record)
  232              return record
  233  
  234      def cancel(self, request_id: str) -> ActionRecord:
  235          raise CancelNotSupported()
  236  
  237      # ---- reads ----------------------------------------------------------------
  238  
  239      def poll(self) -> None:
  240          with self._lock:
  241              self._advance(self._clock())
  242  
  243      def get(self, request_id: str) -> Optional[ActionRecord]:
  244          with self._lock:
  245              self._advance(self._clock())
  246              return self._records.get(request_id)
  247  
  248      def active(self) -> Optional[ActionRecord]:
  249          with self._lock:
  250              self._advance(self._clock())
  251              return self._active()
  252  
  253      def records(self, limit: int = 50) -> list[ActionRecord]:
  254          """Newest first."""
  255          with self._lock:
  256              self._advance(self._clock())
  257              return list(reversed(self._records.values()))[:limit]
  258  
  259      # ---- internals ----------------------------------------------------------
  260  
  261      def _active(self) -> Optional[ActionRecord]:
  262          return next((r for r in reversed(self._records.values()) if not r.terminal), None)
  263  
  264      def _store(self, record: ActionRecord) -> None:
  265          self._records[record.request_id] = record
  266          while len(self._records) > self._history:
  267              old, _ = self._records.popitem(last=False)
  268              self._specs.pop(old, None)
  269  
  270      def _apply(self, record: ActionRecord, update: BackendUpdate, now: float) -> ActionRecord:
  271          try:
  272              check_transition(record.state, update.state)
  273          except InvalidTransition:
  274              update = BackendUpdate(
  275                  ActionState.UNCONFIRMED,
  276                  f"impossible report {record.state.value} -> {update.state.value}: outcome unknown",
  277                  update.code,
  278              )
  279          return replace(
  280              record,
  281              state=update.state,
  282              reason=update.reason,
  283              code=update.code if update.code is not None else record.code,
  284              updated_at=now,
  285              started_at=record.started_at if record.started_at is not None else (now if update.state in _STARTED else None),
  286              finished_at=now if update.state in TERMINAL else None,
  287              events=record.events + (ActionEvent(update.state, now, update.reason),),
  288          )
  289  
  290      def _advance(self, now: float) -> None:
  291          """Apply backend reports and execution deadlines up to ``now``, in time order.
  292  
  293          Ordering matters when time jumps: a report that arrives after a
  294          request's deadline never beats the timeout, and one before it does.
  295          """
  296          steps: list[tuple[float, int, str, str, Optional[BackendUpdate]]] = []
  297          for backend in (self._simulation, self._hardware):
  298              for request_id, update, at in backend.drain(now):
  299                  steps.append((at, len(steps), backend.kind, request_id, update))
  300          for request_id, record in self._records.items():
  301              spec = self._specs.get(request_id)
  302              if record.terminal or spec is None or record.started_at is None:
  303                  continue
  304              deadline = record.started_at + spec.timeout_s
  305              if deadline < now:
  306                  steps.append((deadline, len(steps), "deadline", request_id, None))
  307          for at, _, kind, request_id, update in sorted(steps, key=lambda s: (s[0], s[1])):
  308              record = self._records.get(request_id)
  309              if update is None:  # an execution deadline
  310                  if record is not None and not record.terminal:
  311                      spec = self._specs[request_id]
  312                      self._records[request_id] = self._apply(
  313                          record,
  314                          BackendUpdate(ActionState.TIMED_OUT, f"{spec.label} did not finish within {spec.timeout_s:.0f} s"),
  315                          at,
  316                      )
  317                  continue
  318              if record is None or record.terminal or record.backend != kind:
  319                  self.ignored_reports += 1  # late, duplicate or foreign: never rewrites a result
  320                  continue
  321              self._records[request_id] = self._apply(record, update, at)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """BoosterActionPort: the Booster application-level action authority (Stage 17). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | One boundary around the robot's EXISTING built-in actions: | Statement / continuation | Contributes One boundary around the robot's EXISTING built-in actions: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | submit(request_id, action_id, mode) | Statement / continuation | Contributes submit(request_id, action_id, mode) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | allowlist (catalog.APPROVED)       unknown / not approved   -&gt; ActionNotApproved | Statement / continuation | Contributes allowlist (catalog.APPROVED) unknown / not approved -&gt; ActionNotApproved to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | hazard policy                      protected action         -&gt; ActionProtected | Statement / continuation | Contributes hazard policy protected action -&gt; ActionProtected to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | physical policy                    physical while disabled  -&gt; PhysicalExecutionDisabled | Statement / continuation | Contributes physical policy physical while disabled -&gt; PhysicalExecutionDisabled to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | request identity                   same id, same request    -&gt; the existing record | Statement / continuation | Contributes request identity same id, same request -&gt; the existing record to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | same id, other request   -&gt; RequestIdConflict | Statement / continuation | Contributes same id, other request -&gt; RequestIdConflict to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | one action at a time               another one active       -&gt; ActionBusy | Statement / continuation | Contributes one action at a time another one active -&gt; ActionBusy to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | backend                            simulation \| hardware    -&gt; ActionRecord | Statement / continuation | Contributes backend simulation \| hardware -&gt; ActionRecord to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | Callers name approved action ids only; the port picks the API id and body. | Statement / continuation | Contributes Callers name approved action ids only; the port picks the API id and body. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | Validation of the request against the robot's state happens before the | Statement / continuation | Contributes Validation of the request against the robot's state happens before the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | port (the dashboard's Booster validation); the port enforces policy, not | Statement / continuation | Contributes port (the dashboard's Booster validation); the port enforces policy, not to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | catalog rules. It has no gait, balance, joint or motor logic and no cancel | Statement / continuation | Contributes catalog rules. It has no gait, balance, joint or motor logic and no cancel to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | (the SDK has none). | Statement / continuation | Contributes (the SDK has none). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | Physical execution is off unless the port is constructed with | Statement / continuation | Contributes Physical execution is off unless the port is constructed with to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | ``physical_enabled=True``; nothing in this repository does that, and no | Statement / continuation | Contributes ``physical_enabled=True``; nothing in this repository does that, and no to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | environment variable or setting can. | Statement / continuation | Contributes environment variable or setting can. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | The port is thread-safe. Time comes from an injected clock (epoch seconds); | Statement / continuation | Contributes The port is thread-safe. Time comes from an injected clock (epoch seconds); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | ``poll()`` releases backend reports and applies execution timeouts. | Statement / continuation | Contributes ``poll()`` releases backend reports and applies execution timeouts. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from collections import OrderedDict | Python import | from collections import OrderedDict | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | from dataclasses import dataclass, field, replace | Python import | from dataclasses import dataclass, field, replace | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 | from typing import Callable, Optional | Python import | from typing import Callable, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | from booster_t2_actions.backends import ActionBackend, BackendUnavailable, BackendUpdate | Python import | from booster_t2_actions.backends import ActionBackend, BackendUnavailable, BackendUpdate | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 37 | from booster_t2_actions.catalog import APPROVED, ActionSpec, Hazard | Python import | from booster_t2_actions.catalog import APPROVED, ActionSpec, Hazard | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 38 | from booster_t2_actions.lifecycle import INITIAL, TERMINAL, ActionState, InvalidTransition, check_transition | Python import | from booster_t2_actions.lifecycle import INITIAL, TERMINAL, ActionState, InvalidTransition, check_transition | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | MODES = ("simulate", "physical") | Assignment / annotation | Updates MODES from ('simulate', 'physical'). | Evaluated in module / file scope; state changes may affect later calls. | MODES |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | class ActionPortError(RuntimeError): | Class definition | Binds ActionPortError with bases RuntimeError. | Class body is evaluated when the definition is reached. | ActionPortError |
| 44 | """A request the port refuses; nothing reached a backend.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | class ActionNotApproved(ActionPortError): | Class definition | Binds ActionNotApproved with bases ActionPortError. | Class body is evaluated when the definition is reached. | ActionNotApproved |
| 48 | def __init__(self, action_id: str) -&gt; None: | Function definition | Binds __init__ with arguments self, action_id: str . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 49 | super().__init__(f"'{action_id}' is not an approved Booster action") | Function or method call | Applies super().__init__ to f"'{action_id}' is not an approved Booster action". | Runs when ActionNotApproved.__init__ reaches the expression. | super().__init__ |
| 50 | self.action_id = action_id | Assignment / annotation | Updates self.action_id from action_id. | Evaluated in ActionNotApproved.__init__; state changes may affect later calls. | self.action_id |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | class ActionProtected(ActionPortError): | Class definition | Binds ActionProtected with bases ActionPortError. | Class body is evaluated when the definition is reached. | ActionProtected |
| 54 | def __init__(self, spec: ActionSpec) -&gt; None: | Function definition | Binds __init__ with arguments self, spec: ActionSpec . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 55 | super().__init__(f"{spec.label} is protected (it may drop the robot): not executable until operator protection exists") | Function or method call | Applies super().__init__ to f'{spec.label} is protected (it may drop the robot): not executable until operator protection exists'. | Runs when ActionProtected.__init__ reaches the expression. | super().__init__ |
| 56 | self.action_id = spec.action_id | Assignment / annotation | Updates self.action_id from spec.action_id. | Evaluated in ActionProtected.__init__; state changes may affect later calls. | self.action_id |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | class PhysicalExecutionDisabled(ActionPortError): | Class definition | Binds PhysicalExecutionDisabled with bases ActionPortError. | Class body is evaluated when the definition is reached. | PhysicalExecutionDisabled |
| 60 | def __init__(self) -&gt; None: | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 61 | super().__init__("Physical execution is disabled by policy") | Function or method call | Applies super().__init__ to 'Physical execution is disabled by policy'. | Runs when PhysicalExecutionDisabled.__init__ reaches the expression. | super().__init__ |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | class RequestIdConflict(ActionPortError): | Class definition | Binds RequestIdConflict with bases ActionPortError. | Class body is evaluated when the definition is reached. | RequestIdConflict |
| 65 | def __init__(self, request_id: str) -&gt; None: | Function definition | Binds __init__ with arguments self, request_id: str . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 66 | super().__init__(f"request id {request_id} is already used for a different request") | Function or method call | Applies super().__init__ to f'request id {request_id} is already used for a different request'. | Runs when RequestIdConflict.__init__ reaches the expression. | super().__init__ |
| 67 | self.request_id = request_id | Assignment / annotation | Updates self.request_id from request_id. | Evaluated in RequestIdConflict.__init__; state changes may affect later calls. | self.request_id |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | class ActionBusy(ActionPortError): | Class definition | Binds ActionBusy with bases ActionPortError. | Class body is evaluated when the definition is reached. | ActionBusy |
| 71 | def __init__(self, active: "ActionRecord") -&gt; None: | Function definition | Binds __init__ with arguments self, active: 'ActionRecord' . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 72 | super().__init__(f"{active.label} ({active.request_id}) is still {active.state.value.lower()}; one action at a time") | Function or method call | Applies super().__init__ to f'{active.label} ({active.request_id}) is still {active.state.value.lower()}; one action at a time'. | Runs when ActionBusy.__init__ reaches the expression. | super().__init__ |
| 73 | self.active_request_id = active.request_id | Assignment / annotation | Updates self.active_request_id from active.request_id. | Evaluated in ActionBusy.__init__; state changes may affect later calls. | self.active_request_id |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | class ActionInterfaceUnavailable(ActionPortError): | Class definition | Binds ActionInterfaceUnavailable with bases ActionPortError. | Class body is evaluated when the definition is reached. | ActionInterfaceUnavailable |
| 77 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | class CancelNotSupported(ActionPortError): | Class definition | Binds CancelNotSupported with bases ActionPortError. | Class body is evaluated when the definition is reached. | CancelNotSupported |
| 81 | def __init__(self) -&gt; None: | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 82 | super().__init__("The Booster action interface has no cancel: the SDK offers none") | Function or method call | Applies super().__init__ to 'The Booster action interface has no cancel: the SDK offers none'. | Runs when CancelNotSupported.__init__ reaches the expression. | super().__init__ |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 86 | class ActionEvent: | Class definition | Binds ActionEvent with bases object. | Class body is evaluated when the definition is reached. | ActionEvent |
| 87 | state: ActionState | Assignment / annotation | Updates state from (annotation only). | Evaluated in ActionEvent; state changes may affect later calls. | state |
| 88 | at: float | Assignment / annotation | Updates at from (annotation only). | Evaluated in ActionEvent; state changes may affect later calls. | at |
| 89 | reason: str | Assignment / annotation | Updates reason from (annotation only). | Evaluated in ActionEvent; state changes may affect later calls. | reason |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 93 | class ActionRecord: | Class definition | Binds ActionRecord with bases object. | Class body is evaluated when the definition is reached. | ActionRecord |
| 94 | request_id: str | Assignment / annotation | Updates request_id from (annotation only). | Evaluated in ActionRecord; state changes may affect later calls. | request_id |
| 95 | action_id: str | Assignment / annotation | Updates action_id from (annotation only). | Evaluated in ActionRecord; state changes may affect later calls. | action_id |
| 96 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in ActionRecord; state changes may affect later calls. | label |
| 97 | mode: str | Assignment / annotation | Updates mode from (annotation only). | Evaluated in ActionRecord; state changes may affect later calls. | mode |
| 98 | # "simulation" \| "hardware" | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 99 | backend: str | Assignment / annotation | Updates backend from (annotation only). | Evaluated in ActionRecord; state changes may affect later calls. | backend |
| 100 | state: ActionState | Assignment / annotation | Updates state from (annotation only). | Evaluated in ActionRecord; state changes may affect later calls. | state |
| 101 | reason: str | Assignment / annotation | Updates reason from (annotation only). | Evaluated in ActionRecord; state changes may affect later calls. | reason |
| 102 | code: Optional[int] | Assignment / annotation | Updates code from (annotation only). | Evaluated in ActionRecord; state changes may affect later calls. | code |
| 103 | requested_at: float | Assignment / annotation | Updates requested_at from (annotation only). | Evaluated in ActionRecord; state changes may affect later calls. | requested_at |
| 104 | updated_at: float | Assignment / annotation | Updates updated_at from (annotation only). | Evaluated in ActionRecord; state changes may affect later calls. | updated_at |
| 105 | # When the backend took the request (ACCEPTED / RUNNING / acknowledged), None if it never did. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 106 | started_at: Optional[float] | Assignment / annotation | Updates started_at from (annotation only). | Evaluated in ActionRecord; state changes may affect later calls. | started_at |
| 107 | finished_at: Optional[float] | Assignment / annotation | Updates finished_at from (annotation only). | Evaluated in ActionRecord; state changes may affect later calls. | finished_at |
| 108 | events: tuple[ActionEvent, ...] = field(default_factory=tuple) | Assignment / annotation | Updates events from field(default_factory=tuple). | Evaluated in ActionRecord; state changes may affect later calls. | events |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in ActionRecord; effects depend on adjacent lines. | Enclosing construct |
| 111 | def terminal(self) -&gt; bool: | Function definition | Binds terminal with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | terminal |
| 112 | return self.state in TERMINAL | Return | Exits with self.state in TERMINAL. | Control and any result return to the caller. | Caller |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 116 | class PortFacts: | Class definition | Binds PortFacts with bases object. | Class body is evaluated when the definition is reached. | PortFacts |
| 117 | action_interface: bool | Assignment / annotation | Updates action_interface from (annotation only). | Evaluated in PortFacts; state changes may affect later calls. | action_interface |
| 118 | simulation: bool | Assignment / annotation | Updates simulation from (annotation only). | Evaluated in PortFacts; state changes may affect later calls. | simulation |
| 119 | simulation_reason: Optional[str] | Assignment / annotation | Updates simulation_reason from (annotation only). | Evaluated in PortFacts; state changes may affect later calls. | simulation_reason |
| 120 | real_adapter: bool | Assignment / annotation | Updates real_adapter from (annotation only). | Evaluated in PortFacts; state changes may affect later calls. | real_adapter |
| 121 | hardware_reason: Optional[str] | Assignment / annotation | Updates hardware_reason from (annotation only). | Evaluated in PortFacts; state changes may affect later calls. | hardware_reason |
| 122 | physical_enabled: bool | Assignment / annotation | Updates physical_enabled from (annotation only). | Evaluated in PortFacts; state changes may affect later calls. | physical_enabled |
| 123 | cancel: bool | Assignment / annotation | Updates cancel from (annotation only). | Evaluated in PortFacts; state changes may affect later calls. | cancel |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | _STARTED = {ActionState.ACCEPTED, ActionState.RUNNING, ActionState.COMPLETED, ActionState.ACKNOWLEDGED, ActionState.FAILED} | Assignment / annotation | Updates _STARTED from {ActionState.ACCEPTED, ActionState.RUNNING, ActionState.COMPLETED, ActionState.ACKNOWLEDGED, ActionState.FAILED}. | Evaluated in module / file scope; state changes may affect later calls. | _STARTED |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | class BoosterActionPort: | Class definition | Binds BoosterActionPort with bases object. | Class body is evaluated when the definition is reached. | BoosterActionPort |
| 130 | def __init__( | Function definition | Binds __init__ with arguments self, *, simulation: ActionBackend, hardware: ActionBackend, physical_enabled: bool=False, clock: Callable[[], float]=time.time, … . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 131 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.__init__; effects depend on adjacent lines. | Enclosing construct |
| 132 | *, | Statement / continuation | Contributes *, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.__init__; effects depend on adjacent lines. | Enclosing construct |
| 133 | simulation: ActionBackend, | Statement / continuation | Contributes simulation: ActionBackend, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.__init__; effects depend on adjacent lines. | Enclosing construct |
| 134 | hardware: ActionBackend, | Statement / continuation | Contributes hardware: ActionBackend, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.__init__; effects depend on adjacent lines. | Enclosing construct |
| 135 | physical_enabled: bool = False, | Statement / continuation | Contributes physical_enabled: bool = False, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.__init__; effects depend on adjacent lines. | Enclosing construct |
| 136 | clock: Callable[[], float] = time.time, | Statement / continuation | Contributes clock: Callable[[], float] = time.time, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.__init__; effects depend on adjacent lines. | Enclosing construct |
| 137 | history: int = 200, | Statement / continuation | Contributes history: int = 200, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.__init__; effects depend on adjacent lines. | Enclosing construct |
| 138 | ) -&gt; None: | Statement / continuation | Contributes ) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.__init__; effects depend on adjacent lines. | Enclosing construct |
| 139 | self._simulation = simulation | Assignment / annotation | Updates self._simulation from simulation. | Evaluated in BoosterActionPort.__init__; state changes may affect later calls. | self._simulation |
| 140 | self._hardware = hardware | Assignment / annotation | Updates self._hardware from hardware. | Evaluated in BoosterActionPort.__init__; state changes may affect later calls. | self._hardware |
| 141 | self._physical_enabled = bool(physical_enabled) | Assignment / annotation | Updates self._physical_enabled from bool(physical_enabled). | Evaluated in BoosterActionPort.__init__; state changes may affect later calls. | self._physical_enabled |
| 142 | self._clock = clock | Assignment / annotation | Updates self._clock from clock. | Evaluated in BoosterActionPort.__init__; state changes may affect later calls. | self._clock |
| 143 | self._history = history | Assignment / annotation | Updates self._history from history. | Evaluated in BoosterActionPort.__init__; state changes may affect later calls. | self._history |
| 144 | self._records: "OrderedDict[str, ActionRecord]" = OrderedDict() | Assignment / annotation | Updates self._records from OrderedDict(). | Evaluated in BoosterActionPort.__init__; state changes may affect later calls. | self._records |
| 145 | self._specs: dict[str, ActionSpec] = {} | Assignment / annotation | Updates self._specs from {}. | Evaluated in BoosterActionPort.__init__; state changes may affect later calls. | self._specs |
| 146 | self._lock = threading.Lock() | Assignment / annotation | Updates self._lock from threading.Lock(). | Evaluated in BoosterActionPort.__init__; state changes may affect later calls. | self._lock |
| 147 | # Backend reports that matched no open request (late, duplicate, foreign). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 148 | self.ignored_reports = 0 | Assignment / annotation | Updates self.ignored_reports from 0. | Evaluated in BoosterActionPort.__init__; state changes may affect later calls. | self.ignored_reports |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | # ---- metadata (never touches a backend's transport) ------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | def facts(self) -&gt; PortFacts: | Function definition | Binds facts with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | facts |
| 153 | sim = self._simulation.unavailable_reason() | Assignment / annotation | Updates sim from self._simulation.unavailable_reason(). | Evaluated in BoosterActionPort.facts; state changes may affect later calls. | sim |
| 154 | hw = self._hardware.unavailable_reason() | Assignment / annotation | Updates hw from self._hardware.unavailable_reason(). | Evaluated in BoosterActionPort.facts; state changes may affect later calls. | hw |
| 155 | return PortFacts( | Return | Exits with PortFacts(action_interface=True, simulation=self._simulation.kind == 'simulation' and sim is None, simulation_reason=sim, real_adapter=self._har…. | Control and any result return to the caller. | Caller |
| 156 | action_interface=True, | Statement / continuation | Contributes action_interface=True, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.facts; effects depend on adjacent lines. | Enclosing construct |
| 157 | simulation=self._simulation.kind == "simulation" and sim is None, | Statement / continuation | Contributes simulation=self._simulation.kind == "simulation" and sim is None, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.facts; effects depend on adjacent lines. | Enclosing construct |
| 158 | simulation_reason=sim, | Statement / continuation | Contributes simulation_reason=sim, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.facts; effects depend on adjacent lines. | Enclosing construct |
| 159 | real_adapter=self._hardware.kind == "hardware", | Statement / continuation | Contributes real_adapter=self._hardware.kind == "hardware", to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.facts; effects depend on adjacent lines. | Enclosing construct |
| 160 | hardware_reason=hw, | Statement / continuation | Contributes hardware_reason=hw, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.facts; effects depend on adjacent lines. | Enclosing construct |
| 161 | physical_enabled=self._physical_enabled, | Statement / continuation | Contributes physical_enabled=self._physical_enabled, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.facts; effects depend on adjacent lines. | Enclosing construct |
| 162 | cancel=False, | Statement / continuation | Contributes cancel=False, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.facts; effects depend on adjacent lines. | Enclosing construct |
| 163 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort; effects depend on adjacent lines. | Enclosing construct |
| 166 | def spec(action_id: str) -&gt; Optional[ActionSpec]: | Function definition | Binds spec with arguments action_id: str . | Defines the callable during module or class initialization; body runs on invocation. | spec |
| 167 | return APPROVED.get(action_id) | Return | Exits with APPROVED.get(action_id). | Control and any result return to the caller. | Caller |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort; effects depend on adjacent lines. | Enclosing construct |
| 170 | def approved() -&gt; list[ActionSpec]: | Function definition | Binds approved with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | approved |
| 171 | return list(APPROVED.values()) | Return | Exits with list(APPROVED.values()). | Control and any result return to the caller. | Caller |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | # ---- requests ----------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | def submit(self, request_id: str, action_id: str, mode: str, closure: Optional[float] = None) -&gt; ActionRecord: | Function definition | Binds submit with arguments self, request_id: str, action_id: str, mode: str, closure: Optional[float]=None . | Defines the callable during module or class initialization; body runs on invocation. | submit |
| 176 | if mode not in MODES: | Conditional | Checks mode not in MODES. | Only the matching branch executes in BoosterActionPort.submit. | Branch body |
| 177 | raise ValueError(f"mode must be one of {MODES}") | Exception | Raises ValueError(f'mode must be one of {MODES}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 178 | spec = APPROVED.get(action_id) | Assignment / annotation | Updates spec from APPROVED.get(action_id). | Evaluated in BoosterActionPort.submit; state changes may affect later calls. | spec |
| 179 | if spec is None: | Conditional | Checks spec is None. | Only the matching branch executes in BoosterActionPort.submit. | Branch body |
| 180 | raise ActionNotApproved(action_id) | Exception | Raises ActionNotApproved(action_id). | Unwinds until a compatible handler catches it. | Exception handlers |
| 181 | if spec.hazard == Hazard.PROTECTED and not (mode == "physical" and self._physical_enabled): | Conditional | Checks spec.hazard == Hazard.PROTECTED and (not (mode == 'physical' and self._physical_enabled)). | Only the matching branch executes in BoosterActionPort.submit. | Branch body |
| 182 | raise ActionProtected(spec) | Exception | Raises ActionProtected(spec). | Unwinds until a compatible handler catches it. | Exception handlers |
| 183 | if mode == "physical" and not self._physical_enabled: | Conditional | Checks mode == 'physical' and (not self._physical_enabled). | Only the matching branch executes in BoosterActionPort.submit. | Branch body |
| 184 | raise PhysicalExecutionDisabled() | Exception | Raises PhysicalExecutionDisabled(). | Unwinds until a compatible handler catches it. | Exception handlers |
| 185 | if action_id.startswith("hand_grasp_"): | Conditional | Checks action_id.startswith('hand_grasp_'). | Only the matching branch executes in BoosterActionPort.submit. | Branch body |
| 186 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 187 | if closure is None or not math.isfinite(closure) or not 0 &lt;= closure &lt;= 1: | Conditional | Checks closure is None or not math.isfinite(closure) or (not 0 &lt;= closure &lt;= 1). | Only the matching branch executes in BoosterActionPort.submit. | Branch body |
| 188 | raise ValueError("closure must be between 0 and 1") | Exception | Raises ValueError('closure must be between 0 and 1'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 189 | body = dict(spec.body) | Assignment / annotation | Updates body from dict(spec.body). | Evaluated in BoosterActionPort.submit; state changes may affect later calls. | body |
| 190 | body["finger_params"] = [dict(f, angle=round(1000 - closure * 650)) for f in body["finger_params"]] | Assignment / annotation | Updates body['finger_params'] from [dict(f, angle=round(1000 - closure * 650)) for f in body['finger_params']]. | Evaluated in BoosterActionPort.submit; state changes may affect later calls. | body['finger_params'] |
| 191 | spec = replace(spec, body=body) | Assignment / annotation | Updates spec from replace(spec, body=body). | Evaluated in BoosterActionPort.submit; state changes may affect later calls. | spec |
| 192 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 193 | now = self._clock() | Assignment / annotation | Updates now from self._clock(). | Evaluated in BoosterActionPort.submit; state changes may affect later calls. | now |
| 194 | self._advance(now) | Function or method call | Applies self._advance to now. | Runs when BoosterActionPort.submit reaches the expression. | self._advance |
| 195 | existing = self._records.get(request_id) | Assignment / annotation | Updates existing from self._records.get(request_id). | Evaluated in BoosterActionPort.submit; state changes may affect later calls. | existing |
| 196 | if existing is not None: | Conditional | Checks existing is not None. | Only the matching branch executes in BoosterActionPort.submit. | Branch body |
| 197 | if (existing.action_id, existing.mode, dict(self._specs[request_id].body)) == (action_id, mode, dict(spec.body)): | Conditional | Checks (existing.action_id, existing.mode, dict(self._specs[request_id].body)) == (action_id, mode, dict(spec.body)). | Only the matching branch executes in BoosterActionPort.submit. | Branch body |
| 198 | return existing  # idempotent: no second backend start | Return | Exits with existing. | Control and any result return to the caller. | Caller |
| 199 | raise RequestIdConflict(request_id) | Exception | Raises RequestIdConflict(request_id). | Unwinds until a compatible handler catches it. | Exception handlers |
| 200 | active = self._active() | Assignment / annotation | Updates active from self._active(). | Evaluated in BoosterActionPort.submit; state changes may affect later calls. | active |
| 201 | if active is not None: | Conditional | Checks active is not None. | Only the matching branch executes in BoosterActionPort.submit. | Branch body |
| 202 | raise ActionBusy(active) | Exception | Raises ActionBusy(active). | Unwinds until a compatible handler catches it. | Exception handlers |
| 203 | backend = self._simulation if mode == "simulate" else self._hardware | Assignment / annotation | Updates backend from self._simulation if mode == 'simulate' else self._hardware. | Evaluated in BoosterActionPort.submit; state changes may affect later calls. | backend |
| 204 | reason = backend.unavailable_reason() | Assignment / annotation | Updates reason from backend.unavailable_reason(). | Evaluated in BoosterActionPort.submit; state changes may affect later calls. | reason |
| 205 | if reason is not None: | Conditional | Checks reason is not None. | Only the matching branch executes in BoosterActionPort.submit. | Branch body |
| 206 | raise ActionInterfaceUnavailable(reason) | Exception | Raises ActionInterfaceUnavailable(reason). | Unwinds until a compatible handler catches it. | Exception handlers |
| 207 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.submit; effects depend on adjacent lines. | Enclosing construct |
| 208 | update = backend.start(request_id, spec, now) | Assignment / annotation | Updates update from backend.start(request_id, spec, now). | Evaluated in BoosterActionPort.submit; state changes may affect later calls. | update |
| 209 | except BackendUnavailable as exc: | Statement / continuation | Contributes except BackendUnavailable as exc: to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.submit; effects depend on adjacent lines. | Enclosing construct |
| 210 | raise ActionInterfaceUnavailable(str(exc)) from exc | Exception | Raises ActionInterfaceUnavailable(str(exc)). | Unwinds until a compatible handler catches it. | Exception handlers |
| 211 | except Exception as exc:  # noqa: BLE001 - whether anything was sent is unknown | Statement / continuation | Contributes except Exception as exc: # noqa: BLE001 - whether anything was sent is unknown to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.submit; effects depend on adjacent lines. | Enclosing construct |
| 212 | update = BackendUpdate(ActionState.UNCONFIRMED, f"backend error ({type(exc).__name__}): outcome unknown") | Assignment / annotation | Updates update from BackendUpdate(ActionState.UNCONFIRMED, f'backend error ({type(exc).__name__}): outcome unknown'). | Evaluated in BoosterActionPort.submit; state changes may affect later calls. | update |
| 213 | if update.state not in INITIAL: | Conditional | Checks update.state not in INITIAL. | Only the matching branch executes in BoosterActionPort.submit. | Branch body |
| 214 | update = BackendUpdate(ActionState.UNCONFIRMED, f"invalid first report {update.state.value}: outcome unknown") | Assignment / annotation | Updates update from BackendUpdate(ActionState.UNCONFIRMED, f'invalid first report {update.state.value}: outcome unknown'). | Evaluated in BoosterActionPort.submit; state changes may affect later calls. | update |
| 215 | record = ActionRecord( | Assignment / annotation | Updates record from ActionRecord(request_id=request_id, action_id=action_id, label=spec.label, mode=mode, backend=backend.kind, state=update.state, reason=update.reason, code=upda…. | Evaluated in BoosterActionPort.submit; state changes may affect later calls. | record |
| 216 | request_id=request_id, | Statement / continuation | Contributes request_id=request_id, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.submit; effects depend on adjacent lines. | Enclosing construct |
| 217 | action_id=action_id, | Statement / continuation | Contributes action_id=action_id, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.submit; effects depend on adjacent lines. | Enclosing construct |
| 218 | label=spec.label, | Statement / continuation | Contributes label=spec.label, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.submit; effects depend on adjacent lines. | Enclosing construct |
| 219 | mode=mode, | Statement / continuation | Contributes mode=mode, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.submit; effects depend on adjacent lines. | Enclosing construct |
| 220 | backend=backend.kind, | Statement / continuation | Contributes backend=backend.kind, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.submit; effects depend on adjacent lines. | Enclosing construct |
| 221 | state=update.state, | Statement / continuation | Contributes state=update.state, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.submit; effects depend on adjacent lines. | Enclosing construct |
| 222 | reason=update.reason, | Statement / continuation | Contributes reason=update.reason, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.submit; effects depend on adjacent lines. | Enclosing construct |
| 223 | code=update.code, | Statement / continuation | Contributes code=update.code, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.submit; effects depend on adjacent lines. | Enclosing construct |
| 224 | requested_at=now, | Statement / continuation | Contributes requested_at=now, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.submit; effects depend on adjacent lines. | Enclosing construct |
| 225 | updated_at=now, | Statement / continuation | Contributes updated_at=now, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.submit; effects depend on adjacent lines. | Enclosing construct |
| 226 | started_at=now if update.state in _STARTED else None, | Statement / continuation | Contributes started_at=now if update.state in _STARTED else None, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.submit; effects depend on adjacent lines. | Enclosing construct |
| 227 | finished_at=now if update.state in TERMINAL else None, | Statement / continuation | Contributes finished_at=now if update.state in TERMINAL else None, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort.submit; effects depend on adjacent lines. | Enclosing construct |
| 228 | events=(ActionEvent(update.state, now, update.reason),), | Function or method call | Applies ActionEvent to update.state, now, update.reason. | Runs when BoosterActionPort.submit reaches the expression. | ActionEvent |
| 229 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 230 | self._specs[request_id] = spec | Assignment / annotation | Updates self._specs[request_id] from spec. | Evaluated in BoosterActionPort.submit; state changes may affect later calls. | self._specs[request_id] |
| 231 | self._store(record) | Function or method call | Applies self._store to record. | Runs when BoosterActionPort.submit reaches the expression. | self._store |
| 232 | return record | Return | Exits with record. | Control and any result return to the caller. | Caller |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | def cancel(self, request_id: str) -&gt; ActionRecord: | Function definition | Binds cancel with arguments self, request_id: str . | Defines the callable during module or class initialization; body runs on invocation. | cancel |
| 235 | raise CancelNotSupported() | Exception | Raises CancelNotSupported(). | Unwinds until a compatible handler catches it. | Exception handlers |
| 236 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 237 | # ---- reads ---------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | def poll(self) -&gt; None: | Function definition | Binds poll with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | poll |
| 240 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 241 | self._advance(self._clock()) | Function or method call | Applies self._advance to self._clock(). | Runs when BoosterActionPort.poll reaches the expression. | self._advance |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | def get(self, request_id: str) -&gt; Optional[ActionRecord]: | Function definition | Binds get with arguments self, request_id: str . | Defines the callable during module or class initialization; body runs on invocation. | get |
| 244 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 245 | self._advance(self._clock()) | Function or method call | Applies self._advance to self._clock(). | Runs when BoosterActionPort.get reaches the expression. | self._advance |
| 246 | return self._records.get(request_id) | Return | Exits with self._records.get(request_id). | Control and any result return to the caller. | Caller |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | def active(self) -&gt; Optional[ActionRecord]: | Function definition | Binds active with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | active |
| 249 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 250 | self._advance(self._clock()) | Function or method call | Applies self._advance to self._clock(). | Runs when BoosterActionPort.active reaches the expression. | self._advance |
| 251 | return self._active() | Return | Exits with self._active(). | Control and any result return to the caller. | Caller |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 | def records(self, limit: int = 50) -&gt; list[ActionRecord]: | Function definition | Binds records with arguments self, limit: int=50 . | Defines the callable during module or class initialization; body runs on invocation. | records |
| 254 | """Newest first.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 255 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 256 | self._advance(self._clock()) | Function or method call | Applies self._advance to self._clock(). | Runs when BoosterActionPort.records reaches the expression. | self._advance |
| 257 | return list(reversed(self._records.values()))[:limit] | Return | Exits with list(reversed(self._records.values()))[:limit]. | Control and any result return to the caller. | Caller |
| 258 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 259 | # ---- internals ---------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 | def _active(self) -&gt; Optional[ActionRecord]: | Function definition | Binds _active with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _active |
| 262 | return next((r for r in reversed(self._records.values()) if not r.terminal), None) | Return | Exits with next((r for r in reversed(self._records.values()) if not r.terminal), None). | Control and any result return to the caller. | Caller |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 | def _store(self, record: ActionRecord) -&gt; None: | Function definition | Binds _store with arguments self, record: ActionRecord . | Defines the callable during module or class initialization; body runs on invocation. | _store |
| 265 | self._records[record.request_id] = record | Assignment / annotation | Updates self._records[record.request_id] from record. | Evaluated in BoosterActionPort._store; state changes may affect later calls. | self._records[record.request_id] |
| 266 | while len(self._records) &gt; self._history: | Conditional loop | Repeats while len(self._records) &gt; self._history is true. | Runs until the guard changes or control exits. | Loop body |
| 267 | old, _ = self._records.popitem(last=False) | Assignment / annotation | Updates (old, _) from self._records.popitem(last=False). | Evaluated in BoosterActionPort._store; state changes may affect later calls. | (old, _) |
| 268 | self._specs.pop(old, None) | Function or method call | Applies self._specs.pop to old, None. | Runs when BoosterActionPort._store reaches the expression. | self._specs.pop |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 | def _apply(self, record: ActionRecord, update: BackendUpdate, now: float) -&gt; ActionRecord: | Function definition | Binds _apply with arguments self, record: ActionRecord, update: BackendUpdate, now: float . | Defines the callable during module or class initialization; body runs on invocation. | _apply |
| 271 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort._apply; effects depend on adjacent lines. | Enclosing construct |
| 272 | check_transition(record.state, update.state) | Function or method call | Applies check_transition to record.state, update.state. | Runs when BoosterActionPort._apply reaches the expression. | check_transition |
| 273 | except InvalidTransition: | Statement / continuation | Contributes except InvalidTransition: to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort._apply; effects depend on adjacent lines. | Enclosing construct |
| 274 | update = BackendUpdate( | Assignment / annotation | Updates update from BackendUpdate(ActionState.UNCONFIRMED, f'impossible report {record.state.value} -&gt; {update.state.value}: outcome unknown', update.code). | Evaluated in BoosterActionPort._apply; state changes may affect later calls. | update |
| 275 | ActionState.UNCONFIRMED, | Statement / continuation | Contributes ActionState.UNCONFIRMED, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort._apply; effects depend on adjacent lines. | Enclosing construct |
| 276 | f"impossible report {record.state.value} -&gt; {update.state.value}: outcome unknown", | Statement / continuation | Contributes f"impossible report {record.state.value} -&gt; {update.state.value}: outcome unknown", to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort._apply; effects depend on adjacent lines. | Enclosing construct |
| 277 | update.code, | Statement / continuation | Contributes update.code, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort._apply; effects depend on adjacent lines. | Enclosing construct |
| 278 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 279 | return replace( | Return | Exits with replace(record, state=update.state, reason=update.reason, code=update.code if update.code is not None else record.code, updated_at=now, started_…. | Control and any result return to the caller. | Caller |
| 280 | record, | Statement / continuation | Contributes record, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort._apply; effects depend on adjacent lines. | Enclosing construct |
| 281 | state=update.state, | Statement / continuation | Contributes state=update.state, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort._apply; effects depend on adjacent lines. | Enclosing construct |
| 282 | reason=update.reason, | Statement / continuation | Contributes reason=update.reason, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort._apply; effects depend on adjacent lines. | Enclosing construct |
| 283 | code=update.code if update.code is not None else record.code, | Statement / continuation | Contributes code=update.code if update.code is not None else record.code, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort._apply; effects depend on adjacent lines. | Enclosing construct |
| 284 | updated_at=now, | Statement / continuation | Contributes updated_at=now, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort._apply; effects depend on adjacent lines. | Enclosing construct |
| 285 | started_at=record.started_at if record.started_at is not None else (now if update.state in _STARTED else None), | Statement / continuation | Contributes started_at=record.started_at if record.started_at is not None else (now if update.state in _STARTED else None), to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort._apply; effects depend on adjacent lines. | Enclosing construct |
| 286 | finished_at=now if update.state in TERMINAL else None, | Statement / continuation | Contributes finished_at=now if update.state in TERMINAL else None, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort._apply; effects depend on adjacent lines. | Enclosing construct |
| 287 | events=record.events + (ActionEvent(update.state, now, update.reason),), | Function or method call | Applies ActionEvent to update.state, now, update.reason. | Runs when BoosterActionPort._apply reaches the expression. | ActionEvent |
| 288 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 289 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 290 | def _advance(self, now: float) -&gt; None: | Function definition | Binds _advance with arguments self, now: float . | Defines the callable during module or class initialization; body runs on invocation. | _advance |
| 291 | """Apply backend reports and execution deadlines up to ``now``, in time order. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 292 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 293 | Ordering matters when time jumps: a report that arrives after a | Statement / continuation | Contributes Ordering matters when time jumps: a report that arrives after a to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort._advance; effects depend on adjacent lines. | Enclosing construct |
| 294 | request's deadline never beats the timeout, and one before it does. | Statement / continuation | Contributes request's deadline never beats the timeout, and one before it does. to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort._advance; effects depend on adjacent lines. | Enclosing construct |
| 295 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort._advance; effects depend on adjacent lines. | Enclosing construct |
| 296 | steps: list[tuple[float, int, str, str, Optional[BackendUpdate]]] = [] | Assignment / annotation | Updates steps from []. | Evaluated in BoosterActionPort._advance; state changes may affect later calls. | steps |
| 297 | for backend in (self._simulation, self._hardware): | Iteration | Binds backend for members of (self._simulation, self._hardware). | Repeats the enclosed operations in BoosterActionPort._advance. | Loop body |
| 298 | for request_id, update, at in backend.drain(now): | Iteration | Binds (request_id, update, at) for members of backend.drain(now). | Repeats the enclosed operations in BoosterActionPort._advance. | Loop body |
| 299 | steps.append((at, len(steps), backend.kind, request_id, update)) | Function or method call | Applies steps.append to (at, len(steps), backend.kind, request_id, update). | Runs when BoosterActionPort._advance reaches the expression. | steps.append |
| 300 | for request_id, record in self._records.items(): | Iteration | Binds (request_id, record) for members of self._records.items(). | Repeats the enclosed operations in BoosterActionPort._advance. | Loop body |
| 301 | spec = self._specs.get(request_id) | Assignment / annotation | Updates spec from self._specs.get(request_id). | Evaluated in BoosterActionPort._advance; state changes may affect later calls. | spec |
| 302 | if record.terminal or spec is None or record.started_at is None: | Conditional | Checks record.terminal or spec is None or record.started_at is None. | Only the matching branch executes in BoosterActionPort._advance. | Branch body |
| 303 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort._advance; effects depend on adjacent lines. | Enclosing construct |
| 304 | deadline = record.started_at + spec.timeout_s | Assignment / annotation | Updates deadline from record.started_at + spec.timeout_s. | Evaluated in BoosterActionPort._advance; state changes may affect later calls. | deadline |
| 305 | if deadline &lt; now: | Conditional | Checks deadline &lt; now. | Only the matching branch executes in BoosterActionPort._advance. | Branch body |
| 306 | steps.append((deadline, len(steps), "deadline", request_id, None)) | Function or method call | Applies steps.append to (deadline, len(steps), 'deadline', request_id, None). | Runs when BoosterActionPort._advance reaches the expression. | steps.append |
| 307 | for at, _, kind, request_id, update in sorted(steps, key=lambda s: (s[0], s[1])): | Iteration | Binds (at, _, kind, request_id, update) for members of sorted(steps, key=lambda s: (s[0], s[1])). | Repeats the enclosed operations in BoosterActionPort._advance. | Loop body |
| 308 | record = self._records.get(request_id) | Assignment / annotation | Updates record from self._records.get(request_id). | Evaluated in BoosterActionPort._advance; state changes may affect later calls. | record |
| 309 | if update is None:  # an execution deadline | Conditional | Checks update is None. | Only the matching branch executes in BoosterActionPort._advance. | Branch body |
| 310 | if record is not None and not record.terminal: | Conditional | Checks record is not None and (not record.terminal). | Only the matching branch executes in BoosterActionPort._advance. | Branch body |
| 311 | spec = self._specs[request_id] | Assignment / annotation | Updates spec from self._specs[request_id]. | Evaluated in BoosterActionPort._advance; state changes may affect later calls. | spec |
| 312 | self._records[request_id] = self._apply( | Assignment / annotation | Updates self._records[request_id] from self._apply(record, BackendUpdate(ActionState.TIMED_OUT, f'{spec.label} did not finish within {spec.timeout_s:.0f} s'), at). | Evaluated in BoosterActionPort._advance; state changes may affect later calls. | self._records[request_id] |
| 313 | record, | Statement / continuation | Contributes record, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort._advance; effects depend on adjacent lines. | Enclosing construct |
| 314 | BackendUpdate(ActionState.TIMED_OUT, f"{spec.label} did not finish within {spec.timeout_s:.0f} s"), | Function or method call | Applies BackendUpdate to ActionState.TIMED_OUT, f'{spec.label} did not finish within {spec.timeout_s:.0f} s'. | Runs when BoosterActionPort._advance reaches the expression. | BackendUpdate |
| 315 | at, | Statement / continuation | Contributes at, to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort._advance; effects depend on adjacent lines. | Enclosing construct |
| 316 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 317 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort._advance; effects depend on adjacent lines. | Enclosing construct |
| 318 | if record is None or record.terminal or record.backend != kind: | Conditional | Checks record is None or record.terminal or record.backend != kind. | Only the matching branch executes in BoosterActionPort._advance. | Branch body |
| 319 | self.ignored_reports += 1  # late, duplicate or foreign: never rewrites a result | Assignment / annotation | Updates self.ignored_reports from 1. | Evaluated in BoosterActionPort._advance; state changes may affect later calls. | self.ignored_reports |
| 320 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in BoosterActionPort._advance; effects depend on adjacent lines. | Enclosing construct |
| 321 | self._records[request_id] = self._apply(record, update, at) | Assignment / annotation | Updates self._records[request_id] from self._apply(record, update, at). | Evaluated in BoosterActionPort._advance; state changes may affect later calls. | self._records[request_id] |

<a id="f-7157800e38d463"></a>

#### 10.953 Booster_T2/python/booster_t2_actions/rpc_backend.py

- Package and format — · python · mode depends on caller. 127 lines.
- Role Hardware backend: the Booster locomotion RPC service (Stage 17)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/python/booster_t2_actions/backends.py](part_076.md#f-e4a0b962cdc94f), [Booster_T2/python/booster_t2_actions/catalog.py](part_076.md#f-a59af477ce8769), [Booster_T2/python/booster_t2_actions/lifecycle.py](part_076.md#f-1865fd5ba0c67d).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](part_039.md#f-1df37cda30938b), [Booster_T2/python/booster_t2_actions/__init__.py](part_076.md#f-ad7f854e0d4992), [Booster_T2/python/tests/test_rpc_backend.py](#f-955217f97a0a10).
- Definitions RpcServiceUnavailable L40, RpcNoResponse L44, encode_body L48, status_update L52, RosRpcActionBackend L64, rclpy_rpc_call L99, __init__ L69, unavailable_reason L74, start L79, drain L95, call L111.

**Original source with line numbers**

```python
    1  """Hardware backend: the Booster locomotion RPC service (Stage 17).
    2  
    3  The robot's own high-level action service, reached through the official
    4  ROS 2 interface ``booster_interface/srv/RpcService``
    5  (``ros2_ws/src/booster_ros2_interface``; request ``BoosterApiReqMsg{int64
    6  api_id, string body}``, response ``BoosterApiRespMsg{int64 status, string
    7  body}``). This is the same request ``B1LocoClient`` sends: an approved
    8  ``LocoApiId`` and the JSON body of its ``*Parameter::ToJson()``.
    9  
   10  What the robot reports: an RPC status. Status 0 means the request was
   11  accepted (ACKNOWLEDGED), not that the motion finished; the SDK reports no
   12  completion. No response means the outcome is unknown (UNCONFIRMED).
   13  
   14  The transport is injected (``RpcCall``). ``rclpy_rpc_call`` builds the
   15  production one on a host-owned rclpy node; ``rclpy`` and ``booster_interface``
   16  are imported only when it is called, and nothing in this repository calls it
   17  while physical execution is disabled. The service name has no default: the
   18  robot's service name is configuration, never guessed.
   19  """
   20  
   21  from __future__ import annotations
   22  
   23  import json
   24  import time
   25  from typing import Any, Callable, Optional
   26  
   27  from booster_t2_actions.backends import BackendUnavailable, BackendUpdate
   28  from booster_t2_actions.catalog import RPC_STATUS, ActionSpec
   29  from booster_t2_actions.lifecycle import ActionState
   30  
   31  # (api_id, json body, timeout seconds) -> (status, response body)
   32  RpcCall = Callable[[int, str, float], tuple[int, str]]
   33  
   34  # SDK default response wait for B1LocoClient requests (rpc_client.hpp: 1000 ms).
   35  DEFAULT_RPC_TIMEOUT_S = 1.0
   36  
   37  _REJECTED = {400, 409, 429, 501, 502}
   38  
   39  
   40  class RpcServiceUnavailable(RuntimeError):
   41      """The RPC service is not reachable; nothing was sent."""
   42  
   43  
   44  class RpcNoResponse(RuntimeError):
   45      """The request was sent and no response arrived in time."""
   46  
   47  
   48  def encode_body(spec: ActionSpec) -> str:
   49      return json.dumps(dict(spec.body), separators=(",", ":"), sort_keys=True) if spec.body else ""
   50  
   51  
   52  def status_update(status: int, label: str) -> BackendUpdate:
   53      """The lifecycle report for one RPC status (rpc/error.hpp)."""
   54      name = RPC_STATUS.get(status, "Unknown")
   55      if status == 0:
   56          return BackendUpdate(ActionState.ACKNOWLEDGED, f"{label} accepted by the robot (completion is not reported)", 0)
   57      if status == 100:
   58          return BackendUpdate(ActionState.UNCONFIRMED, f"{label}: RPC timeout, outcome unknown", status)
   59      if status in _REJECTED:
   60          return BackendUpdate(ActionState.REJECTED, f"robot refused {label}: {name} ({status})", status)
   61      return BackendUpdate(ActionState.FAILED, f"{label} failed: {name} ({status})", status)
   62  
   63  
   64  class RosRpcActionBackend:
   65      """Sends approved actions to the robot's RPC service; acknowledgement only."""
   66  
   67      kind = "hardware"
   68  
   69      def __init__(self, call: Optional[RpcCall] = None, *, timeout_s: float = DEFAULT_RPC_TIMEOUT_S, unavailable: Optional[str] = None) -> None:
   70          self._call = call
   71          self._timeout_s = timeout_s
   72          self._unavailable = unavailable
   73  
   74      def unavailable_reason(self) -> Optional[str]:
   75          if self._call is None:
   76              return self._unavailable or "no Booster RPC service is configured"
   77          return None
   78  
   79      def start(self, request_id: str, spec: ActionSpec, now: float) -> BackendUpdate:
   80          reason = self.unavailable_reason()
   81          if reason is not None:
   82              raise BackendUnavailable(reason)
   83          assert self._call is not None
   84          try:
   85              status, response_body = self._call(spec.api_id, encode_body(spec), self._timeout_s)
   86          except RpcServiceUnavailable as exc:
   87              raise BackendUnavailable(str(exc)) from exc
   88          except RpcNoResponse:
   89              return BackendUpdate(ActionState.UNCONFIRMED, f"{spec.label}: no response from the robot, outcome unknown")
   90          update = status_update(int(status), spec.label)
   91          if response_body:
   92              return BackendUpdate(update.state, update.reason + "; " + response_body, update.code)
   93          return update
   94  
   95      def drain(self, now: float) -> list[tuple[str, BackendUpdate, float]]:
   96          return []  # the RPC reports nothing after its response
   97  
   98  
   99  def rclpy_rpc_call(node: Any, service_name: str, srv_type: Any = None, *, wait_s: float = 0.5) -> RpcCall:
  100      """The production transport on a host-owned rclpy node (spun by the host).
  101  
  102      Imports ``booster_interface.srv.RpcService`` only here (``srv_type`` is
  103      injectable for contract tests).
  104      """
  105      if not service_name:
  106          raise ValueError("the Booster RPC service name must be configured")
  107      if srv_type is None:
  108          from booster_interface.srv import RpcService as srv_type  # noqa: N813 - lazy, robot-side only
  109      client = node.create_client(srv_type, service_name)
  110  
  111      def call(api_id: int, body: str, timeout_s: float) -> tuple[int, str]:
  112          if not client.wait_for_service(timeout_sec=wait_s):
  113              raise RpcServiceUnavailable(f"{service_name} not available")
  114          request = srv_type.Request()
  115          request.msg.api_id = int(api_id)
  116          request.msg.body = body
  117          future = client.call_async(request)
  118          deadline = time.monotonic() + timeout_s
  119          while not future.done():
  120              if time.monotonic() >= deadline:
  121                  future.cancel()
  122                  raise RpcNoResponse(f"{service_name}: no response within {timeout_s} s")
  123              time.sleep(0.005)
  124          response = future.result()
  125          return int(response.msg.status), str(response.msg.body)
  126  
  127      return call
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Hardware backend: the Booster locomotion RPC service (Stage 17). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The robot's own high-level action service, reached through the official | Statement / continuation | Contributes The robot's own high-level action service, reached through the official to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | ROS 2 interface ``booster_interface/srv/RpcService`` | Statement / continuation | Contributes ROS 2 interface ``booster_interface/srv/RpcService`` to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | (``ros2_ws/src/booster_ros2_interface``; request ``BoosterApiReqMsg{int64 | Statement / continuation | Contributes (``ros2_ws/src/booster_ros2_interface``; request ``BoosterApiReqMsg{int64 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | api_id, string body}``, response ``BoosterApiRespMsg{int64 status, string | Statement / continuation | Contributes api_id, string body}``, response ``BoosterApiRespMsg{int64 status, string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | body}``). This is the same request ``B1LocoClient`` sends: an approved | Statement / continuation | Contributes body}``). This is the same request ``B1LocoClient`` sends: an approved to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | ``LocoApiId`` and the JSON body of its ``*Parameter::ToJson()``. | Statement / continuation | Contributes ``LocoApiId`` and the JSON body of its ``*Parameter::ToJson()``. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | What the robot reports: an RPC status. Status 0 means the request was | Statement / continuation | Contributes What the robot reports: an RPC status. Status 0 means the request was to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | accepted (ACKNOWLEDGED), not that the motion finished; the SDK reports no | Statement / continuation | Contributes accepted (ACKNOWLEDGED), not that the motion finished; the SDK reports no to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | completion. No response means the outcome is unknown (UNCONFIRMED). | Statement / continuation | Contributes completion. No response means the outcome is unknown (UNCONFIRMED). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | The transport is injected (``RpcCall``). ``rclpy_rpc_call`` builds the | Statement / continuation | Contributes The transport is injected (``RpcCall``). ``rclpy_rpc_call`` builds the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | production one on a host-owned rclpy node; ``rclpy`` and ``booster_interface`` | Statement / continuation | Contributes production one on a host-owned rclpy node; ``rclpy`` and ``booster_interface`` to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | are imported only when it is called, and nothing in this repository calls it | Statement / continuation | Contributes are imported only when it is called, and nothing in this repository calls it to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | while physical execution is disabled. The service name has no default: the | Statement / continuation | Contributes while physical execution is disabled. The service name has no default: the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | robot's service name is configuration, never guessed. | Statement / continuation | Contributes robot's service name is configuration, never guessed. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from typing import Any, Callable, Optional | Python import | from typing import Any, Callable, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | from booster_t2_actions.backends import BackendUnavailable, BackendUpdate | Python import | from booster_t2_actions.backends import BackendUnavailable, BackendUpdate | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from booster_t2_actions.catalog import RPC_STATUS, ActionSpec | Python import | from booster_t2_actions.catalog import RPC_STATUS, ActionSpec | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from booster_t2_actions.lifecycle import ActionState | Python import | from booster_t2_actions.lifecycle import ActionState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | # (api_id, json body, timeout seconds) -&gt; (status, response body) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | RpcCall = Callable[[int, str, float], tuple[int, str]] | Assignment / annotation | Updates RpcCall from Callable[[int, str, float], tuple[int, str]]. | Evaluated in module / file scope; state changes may affect later calls. | RpcCall |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | # SDK default response wait for B1LocoClient requests (rpc_client.hpp: 1000 ms). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 35 | DEFAULT_RPC_TIMEOUT_S = 1.0 | Assignment / annotation | Updates DEFAULT_RPC_TIMEOUT_S from 1.0. | Evaluated in module / file scope; state changes may affect later calls. | DEFAULT_RPC_TIMEOUT_S |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | _REJECTED = {400, 409, 429, 501, 502} | Assignment / annotation | Updates _REJECTED from {400, 409, 429, 501, 502}. | Evaluated in module / file scope; state changes may affect later calls. | _REJECTED |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | class RpcServiceUnavailable(RuntimeError): | Class definition | Binds RpcServiceUnavailable with bases RuntimeError. | Class body is evaluated when the definition is reached. | RpcServiceUnavailable |
| 41 | """The RPC service is not reachable; nothing was sent.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | class RpcNoResponse(RuntimeError): | Class definition | Binds RpcNoResponse with bases RuntimeError. | Class body is evaluated when the definition is reached. | RpcNoResponse |
| 45 | """The request was sent and no response arrived in time.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | def encode_body(spec: ActionSpec) -&gt; str: | Function definition | Binds encode_body with arguments spec: ActionSpec . | Defines the callable during module or class initialization; body runs on invocation. | encode_body |
| 49 | return json.dumps(dict(spec.body), separators=(",", ":"), sort_keys=True) if spec.body else "" | Return | Exits with json.dumps(dict(spec.body), separators=(',', ':'), sort_keys=True) if spec.body else ''. | Control and any result return to the caller. | Caller |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | def status_update(status: int, label: str) -&gt; BackendUpdate: | Function definition | Binds status_update with arguments status: int, label: str . | Defines the callable during module or class initialization; body runs on invocation. | status_update |
| 53 | """The lifecycle report for one RPC status (rpc/error.hpp).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 54 | name = RPC_STATUS.get(status, "Unknown") | Assignment / annotation | Updates name from RPC_STATUS.get(status, 'Unknown'). | Evaluated in status_update; state changes may affect later calls. | name |
| 55 | if status == 0: | Conditional | Checks status == 0. | Only the matching branch executes in status_update. | Branch body |
| 56 | return BackendUpdate(ActionState.ACKNOWLEDGED, f"{label} accepted by the robot (completion is not reported)", 0) | Return | Exits with BackendUpdate(ActionState.ACKNOWLEDGED, f'{label} accepted by the robot (completion is not reported)', 0). | Control and any result return to the caller. | Caller |
| 57 | if status == 100: | Conditional | Checks status == 100. | Only the matching branch executes in status_update. | Branch body |
| 58 | return BackendUpdate(ActionState.UNCONFIRMED, f"{label}: RPC timeout, outcome unknown", status) | Return | Exits with BackendUpdate(ActionState.UNCONFIRMED, f'{label}: RPC timeout, outcome unknown', status). | Control and any result return to the caller. | Caller |
| 59 | if status in _REJECTED: | Conditional | Checks status in _REJECTED. | Only the matching branch executes in status_update. | Branch body |
| 60 | return BackendUpdate(ActionState.REJECTED, f"robot refused {label}: {name} ({status})", status) | Return | Exits with BackendUpdate(ActionState.REJECTED, f'robot refused {label}: {name} ({status})', status). | Control and any result return to the caller. | Caller |
| 61 | return BackendUpdate(ActionState.FAILED, f"{label} failed: {name} ({status})", status) | Return | Exits with BackendUpdate(ActionState.FAILED, f'{label} failed: {name} ({status})', status). | Control and any result return to the caller. | Caller |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | class RosRpcActionBackend: | Class definition | Binds RosRpcActionBackend with bases object. | Class body is evaluated when the definition is reached. | RosRpcActionBackend |
| 65 | """Sends approved actions to the robot's RPC service; acknowledgement only.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | kind = "hardware" | Assignment / annotation | Updates kind from 'hardware'. | Evaluated in RosRpcActionBackend; state changes may affect later calls. | kind |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | def __init__(self, call: Optional[RpcCall] = None, *, timeout_s: float = DEFAULT_RPC_TIMEOUT_S, unavailable: Optional[str] = None) -&gt; None: | Function definition | Binds __init__ with arguments self, call: Optional[RpcCall]=None, *, timeout_s: float=DEFAULT_RPC_TIMEOUT_S, unavailable: Optional[str]=None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 70 | self._call = call | Assignment / annotation | Updates self._call from call. | Evaluated in RosRpcActionBackend.__init__; state changes may affect later calls. | self._call |
| 71 | self._timeout_s = timeout_s | Assignment / annotation | Updates self._timeout_s from timeout_s. | Evaluated in RosRpcActionBackend.__init__; state changes may affect later calls. | self._timeout_s |
| 72 | self._unavailable = unavailable | Assignment / annotation | Updates self._unavailable from unavailable. | Evaluated in RosRpcActionBackend.__init__; state changes may affect later calls. | self._unavailable |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | def unavailable_reason(self) -&gt; Optional[str]: | Function definition | Binds unavailable_reason with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | unavailable_reason |
| 75 | if self._call is None: | Conditional | Checks self._call is None. | Only the matching branch executes in RosRpcActionBackend.unavailable_reason. | Branch body |
| 76 | return self._unavailable or "no Booster RPC service is configured" | Return | Exits with self._unavailable or 'no Booster RPC service is configured'. | Control and any result return to the caller. | Caller |
| 77 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | def start(self, request_id: str, spec: ActionSpec, now: float) -&gt; BackendUpdate: | Function definition | Binds start with arguments self, request_id: str, spec: ActionSpec, now: float . | Defines the callable during module or class initialization; body runs on invocation. | start |
| 80 | reason = self.unavailable_reason() | Assignment / annotation | Updates reason from self.unavailable_reason(). | Evaluated in RosRpcActionBackend.start; state changes may affect later calls. | reason |
| 81 | if reason is not None: | Conditional | Checks reason is not None. | Only the matching branch executes in RosRpcActionBackend.start. | Branch body |
| 82 | raise BackendUnavailable(reason) | Exception | Raises BackendUnavailable(reason). | Unwinds until a compatible handler catches it. | Exception handlers |
| 83 | assert self._call is not None | Assertion | Checks self._call is not None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 84 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in RosRpcActionBackend.start; effects depend on adjacent lines. | Enclosing construct |
| 85 | status, response_body = self._call(spec.api_id, encode_body(spec), self._timeout_s) | Assignment / annotation | Updates (status, response_body) from self._call(spec.api_id, encode_body(spec), self._timeout_s). | Evaluated in RosRpcActionBackend.start; state changes may affect later calls. | (status, response_body) |
| 86 | except RpcServiceUnavailable as exc: | Statement / continuation | Contributes except RpcServiceUnavailable as exc: to the surrounding expression, declaration or configuration. | Interpreted in RosRpcActionBackend.start; effects depend on adjacent lines. | Enclosing construct |
| 87 | raise BackendUnavailable(str(exc)) from exc | Exception | Raises BackendUnavailable(str(exc)). | Unwinds until a compatible handler catches it. | Exception handlers |
| 88 | except RpcNoResponse: | Statement / continuation | Contributes except RpcNoResponse: to the surrounding expression, declaration or configuration. | Interpreted in RosRpcActionBackend.start; effects depend on adjacent lines. | Enclosing construct |
| 89 | return BackendUpdate(ActionState.UNCONFIRMED, f"{spec.label}: no response from the robot, outcome unknown") | Return | Exits with BackendUpdate(ActionState.UNCONFIRMED, f'{spec.label}: no response from the robot, outcome unknown'). | Control and any result return to the caller. | Caller |
| 90 | update = status_update(int(status), spec.label) | Assignment / annotation | Updates update from status_update(int(status), spec.label). | Evaluated in RosRpcActionBackend.start; state changes may affect later calls. | update |
| 91 | if response_body: | Conditional | Checks response_body. | Only the matching branch executes in RosRpcActionBackend.start. | Branch body |
| 92 | return BackendUpdate(update.state, update.reason + "; " + response_body, update.code) | Return | Exits with BackendUpdate(update.state, update.reason + '; ' + response_body, update.code). | Control and any result return to the caller. | Caller |
| 93 | return update | Return | Exits with update. | Control and any result return to the caller. | Caller |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | def drain(self, now: float) -&gt; list[tuple[str, BackendUpdate, float]]: | Function definition | Binds drain with arguments self, now: float . | Defines the callable during module or class initialization; body runs on invocation. | drain |
| 96 | return []  # the RPC reports nothing after its response | Return | Exits with []. | Control and any result return to the caller. | Caller |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | def rclpy_rpc_call(node: Any, service_name: str, srv_type: Any = None, *, wait_s: float = 0.5) -&gt; RpcCall: | Function definition | Binds rclpy_rpc_call with arguments node: Any, service_name: str, srv_type: Any=None, *, wait_s: float=0.5 . | Defines the callable during module or class initialization; body runs on invocation. | rclpy_rpc_call |
| 100 | """The production transport on a host-owned rclpy node (spun by the host). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | Imports ``booster_interface.srv.RpcService`` only here (``srv_type`` is | Statement / continuation | Contributes Imports ``booster_interface.srv.RpcService`` only here (``srv_type`` is to the surrounding expression, declaration or configuration. | Interpreted in rclpy_rpc_call; effects depend on adjacent lines. | Enclosing construct |
| 103 | injectable for contract tests). | Statement / continuation | Contributes injectable for contract tests). to the surrounding expression, declaration or configuration. | Interpreted in rclpy_rpc_call; effects depend on adjacent lines. | Enclosing construct |
| 104 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in rclpy_rpc_call; effects depend on adjacent lines. | Enclosing construct |
| 105 | if not service_name: | Conditional | Checks not service_name. | Only the matching branch executes in rclpy_rpc_call. | Branch body |
| 106 | raise ValueError("the Booster RPC service name must be configured") | Exception | Raises ValueError('the Booster RPC service name must be configured'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 107 | if srv_type is None: | Conditional | Checks srv_type is None. | Only the matching branch executes in rclpy_rpc_call. | Branch body |
| 108 | from booster_interface.srv import RpcService as srv_type  # noqa: N813 - lazy, robot-side only | Python import | from booster_interface.srv import RpcService as srv_type | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 109 | client = node.create_client(srv_type, service_name) | Service client creation | Configures a typed request endpoint; a later call sends traffic. | srv_type, service_name. Runs in rclpy_rpc_call. | node.create_client |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | def call(api_id: int, body: str, timeout_s: float) -&gt; tuple[int, str]: | Function definition | Binds call with arguments api_id: int, body: str, timeout_s: float . | Defines the callable during module or class initialization; body runs on invocation. | call |
| 112 | if not client.wait_for_service(timeout_sec=wait_s): | Conditional | Checks not client.wait_for_service(timeout_sec=wait_s). | Only the matching branch executes in rclpy_rpc_call.call. | Branch body |
| 113 | raise RpcServiceUnavailable(f"{service_name} not available") | Exception | Raises RpcServiceUnavailable(f'{service_name} not available'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 114 | request = srv_type.Request() | Assignment / annotation | Updates request from srv_type.Request(). | Evaluated in rclpy_rpc_call.call; state changes may affect later calls. | request |
| 115 | request.msg.api_id = int(api_id) | Assignment / annotation | Updates request.msg.api_id from int(api_id). | Evaluated in rclpy_rpc_call.call; state changes may affect later calls. | request.msg.api_id |
| 116 | request.msg.body = body | Assignment / annotation | Updates request.msg.body from body. | Evaluated in rclpy_rpc_call.call; state changes may affect later calls. | request.msg.body |
| 117 | future = client.call_async(request) | API call | Invokes client.call_async with the resolved arguments. | request. Runs in rclpy_rpc_call.call. | client.call_async |
| 118 | deadline = time.monotonic() + timeout_s | Assignment / annotation | Updates deadline from time.monotonic() + timeout_s. | Evaluated in rclpy_rpc_call.call; state changes may affect later calls. | deadline |
| 119 | while not future.done(): | Conditional loop | Repeats while not future.done() is true. | Runs until the guard changes or control exits. | Loop body |
| 120 | if time.monotonic() &gt;= deadline: | Conditional | Checks time.monotonic() &gt;= deadline. | Only the matching branch executes in rclpy_rpc_call.call. | Branch body |
| 121 | future.cancel() | Function or method call | Applies future.cancel to the configured arguments. | Runs when rclpy_rpc_call.call reaches the expression. | future.cancel |
| 122 | raise RpcNoResponse(f"{service_name}: no response within {timeout_s} s") | Exception | Raises RpcNoResponse(f'{service_name}: no response within {timeout_s} s'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 123 | time.sleep(0.005) | Function or method call | Applies time.sleep to 0.005. | Runs when rclpy_rpc_call.call reaches the expression. | time.sleep |
| 124 | response = future.result() | Assignment / annotation | Updates response from future.result(). | Evaluated in rclpy_rpc_call.call; state changes may affect later calls. | response |
| 125 | return int(response.msg.status), str(response.msg.body) | Return | Exits with (int(response.msg.status), str(response.msg.body)). | Control and any result return to the caller. | Caller |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | return call | Return | Exits with call. | Control and any result return to the caller. | Caller |

<a id="f-c2a207027e4fe7"></a>

#### 10.954 Booster_T2/python/tests/conftest.py

- Package and format — · python · test/development. 28 lines.
- Role conftest — Python module or deployment support.
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions FakeClock L13, clock L27, __init__ L16, __call__ L19, advance L22.

**Original source with line numbers**

```python
    1  from __future__ import annotations
    2  
    3  import sys
    4  from pathlib import Path
    5  
    6  import pytest
    7  
    8  PYTHON_DIR = Path(__file__).resolve().parents[1]
    9  REPO = PYTHON_DIR.parent
   10  sys.path.insert(0, str(PYTHON_DIR))
   11  
   12  
   13  class FakeClock:
   14      """Deterministic epoch-seconds clock."""
   15  
   16      def __init__(self, start: float = 1_000.0) -> None:
   17          self.now = start
   18  
   19      def __call__(self) -> float:
   20          return self.now
   21  
   22      def advance(self, seconds: float) -> None:
   23          self.now += seconds
   24  
   25  
   26  @pytest.fixture
   27  def clock() -> FakeClock:
   28      return FakeClock()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | PYTHON_DIR = Path(__file__).resolve().parents[1] | Assignment / annotation | Updates PYTHON_DIR from Path(__file__).resolve().parents[1]. | Evaluated in module / file scope; state changes may affect later calls. | PYTHON_DIR |
| 9 | REPO = PYTHON_DIR.parent | Assignment / annotation | Updates REPO from PYTHON_DIR.parent. | Evaluated in module / file scope; state changes may affect later calls. | REPO |
| 10 | sys.path.insert(0, str(PYTHON_DIR)) | Function or method call | Applies sys.path.insert to 0, str(PYTHON_DIR). | Runs when module / file scope reaches the expression. | sys.path.insert |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | class FakeClock: | Class definition | Binds FakeClock with bases object. | Class body is evaluated when the definition is reached. | FakeClock |
| 14 | """Deterministic epoch-seconds clock.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | def __init__(self, start: float = 1_000.0) -&gt; None: | Function definition | Binds __init__ with arguments self, start: float=1000.0 . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 17 | self.now = start | Assignment / annotation | Updates self.now from start. | Evaluated in FakeClock.__init__; state changes may affect later calls. | self.now |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | def __call__(self) -&gt; float: | Function definition | Binds __call__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __call__ |
| 20 | return self.now | Return | Exits with self.now. | Control and any result return to the caller. | Caller |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | def advance(self, seconds: float) -&gt; None: | Function definition | Binds advance with arguments self, seconds: float . | Defines the callable during module or class initialization; body runs on invocation. | advance |
| 23 | self.now += seconds | Assignment / annotation | Updates self.now from seconds. | Evaluated in FakeClock.advance; state changes may affect later calls. | self.now |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | @pytest.fixture | Statement / continuation | Contributes @pytest.fixture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | def clock() -&gt; FakeClock: | Function definition | Binds clock with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | clock |
| 28 | return FakeClock() | Return | Exits with FakeClock(). | Control and any result return to the caller. | Caller |

<a id="f-f7992d0989b6d5"></a>

#### 10.955 Booster_T2/python/tests/test_architecture.py

- Package and format — · python · test/development. 60 lines.
- Role The action interface is high-level only and loads no ROS or SDK at import..
- Entry Python import / console entry point if registered.
- References [Booster_T2/python/booster_t2_actions/catalog.py](part_076.md#f-a59af477ce8769), [Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/catalog.py](part_013.md#f-0e1886ac927b62).
- Referenced by No incoming static filename match.
- Definitions test_allowlist_is_high_level_only L21, test_no_low_level_command_or_process_launch_in_the_package L27, test_import_loads_no_ros_or_sdk_in_a_fresh_interpreter L42, test_only_the_rpc_backend_imports_ros_and_only_inside_a_function L53.

**Original source with line numbers**

```python
    1  """The action interface is high-level only and loads no ROS or SDK at import."""
    2  
    3  from __future__ import annotations
    4  
    5  import ast
    6  import subprocess
    7  import sys
    8  from pathlib import Path
    9  
   10  from booster_t2_actions.catalog import APPROVED, LOCO_API_IDS
   11  
   12  PYTHON_DIR = Path(__file__).resolve().parents[1]
   13  
   14  PACKAGE = PYTHON_DIR / "booster_t2_actions"
   15  # Low-level or velocity paths that must never be reachable from the allowlist.
   16  FORBIDDEN_APIS = {"Move", "MoveCommand", "ZeroTorqueDrag", "UpperBodyCustomControl", "MoveHandEndEffector",
   17                    "MoveDualHandEndEffector",   "SwitchGait"}
   18  FORBIDDEN_NAMES = {"LowCmd", "LowCmd_", "MotorCmd", "MotorCmd_", "B1LowCmdPublisher", "subprocess", "Popen", "system"}
   19  
   20  
   21  def test_allowlist_is_high_level_only():
   22      assert not FORBIDDEN_APIS & set(LOCO_API_IDS)
   23      assert {s.api for s in APPROVED.values()} <= set(LOCO_API_IDS)
   24      assert 2001 not in LOCO_API_IDS.values()  # kMove: locomotion velocity belongs to teleop
   25  
   26  
   27  def test_no_low_level_command_or_process_launch_in_the_package():
   28      for path in sorted(PACKAGE.glob("*.py")):
   29          tree = ast.parse(path.read_text())
   30          for node in ast.walk(tree):
   31              name = node.id if isinstance(node, ast.Name) else node.attr if isinstance(node, ast.Attribute) else None
   32              assert name not in FORBIDDEN_NAMES, (path.name, name)
   33              if isinstance(node, (ast.Import, ast.ImportFrom)):
   34                  mods = [node.module or ""] if isinstance(node, ast.ImportFrom) else [a.name for a in node.names]
   35                  for mod in mods:
   36                      assert not mod.startswith(("booster_robotics_sdk", "unitree", "subprocess", "os")), (path.name, mod)
   37              if isinstance(node, ast.Constant) and isinstance(node.value, str):
   38                  assert "lowcmd" not in node.value.lower() and "joint_ctrl" not in node.value, (path.name, node.value)
   39                  assert "tools/booster_real" not in node.value, path.name
   40  
   41  
   42  def test_import_loads_no_ros_or_sdk_in_a_fresh_interpreter():
   43      code = (
   44          "import sys; sys.path.insert(0, %r); import booster_t2_actions as b; "
   45          "p = b.create_port(); p.facts(); p.approved(); "
   46          "bad = [m for m in sys.modules if m.split('.')[0] in ('rclpy', 'booster_interface', 'booster_robotics_sdk_python')]; "
   47          "print(bad)" % str(PYTHON_DIR)
   48      )
   49      out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True).stdout.strip()
   50      assert out == "[]"
   51  
   52  
   53  def test_only_the_rpc_backend_imports_ros_and_only_inside_a_function():
   54      for path in sorted(PACKAGE.glob("*.py")):
   55          tree = ast.parse(path.read_text())
   56          for node in ast.walk(tree):
   57              if isinstance(node, (ast.Import, ast.ImportFrom)):
   58                  mods = [node.module or ""] if isinstance(node, ast.ImportFrom) else [a.name for a in node.names]
   59                  if any(m.startswith(("rclpy", "booster_interface")) for m in mods):
   60                      assert path.name == "rpc_backend.py" and node not in tree.body, (path.name, mods)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """The action interface is high-level only and loads no ROS or SDK at import.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import subprocess | Python import | import subprocess | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from booster_t2_actions.catalog import APPROVED, LOCO_API_IDS | Python import | from booster_t2_actions.catalog import APPROVED, LOCO_API_IDS | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | PYTHON_DIR = Path(__file__).resolve().parents[1] | Assignment / annotation | Updates PYTHON_DIR from Path(__file__).resolve().parents[1]. | Evaluated in module / file scope; state changes may affect later calls. | PYTHON_DIR |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | PACKAGE = PYTHON_DIR / "booster_t2_actions" | Assignment / annotation | Updates PACKAGE from PYTHON_DIR / 'booster_t2_actions'. | Evaluated in module / file scope; state changes may affect later calls. | PACKAGE |
| 15 | # Low-level or velocity paths that must never be reachable from the allowlist. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 | FORBIDDEN_APIS = {"Move", "MoveCommand", "ZeroTorqueDrag", "UpperBodyCustomControl", "MoveHandEndEffector", | Assignment / annotation | Updates FORBIDDEN_APIS from {'Move', 'MoveCommand', 'ZeroTorqueDrag', 'UpperBodyCustomControl', 'MoveHandEndEffector', 'MoveDualHandEndEffector', 'SwitchGait'}. | Evaluated in module / file scope; state changes may affect later calls. | FORBIDDEN_APIS |
| 17 | "MoveDualHandEndEffector",   "SwitchGait"} | Statement / continuation | Contributes "MoveDualHandEndEffector", "SwitchGait"} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | FORBIDDEN_NAMES = {"LowCmd", "LowCmd_", "MotorCmd", "MotorCmd_", "B1LowCmdPublisher", "subprocess", "Popen", "system"} | Assignment / annotation | Updates FORBIDDEN_NAMES from {'LowCmd', 'LowCmd_', 'MotorCmd', 'MotorCmd_', 'B1LowCmdPublisher', 'subprocess', 'Popen', 'system'}. | Evaluated in module / file scope; state changes may affect later calls. | FORBIDDEN_NAMES |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | def test_allowlist_is_high_level_only(): | Function definition | Binds test_allowlist_is_high_level_only with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_allowlist_is_high_level_only |
| 22 | assert not FORBIDDEN_APIS & set(LOCO_API_IDS) | Assertion | Checks not FORBIDDEN_APIS & set(LOCO_API_IDS). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 23 | assert {s.api for s in APPROVED.values()} &lt;= set(LOCO_API_IDS) | Assertion | Checks {s.api for s in APPROVED.values()} &lt;= set(LOCO_API_IDS). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 24 | assert 2001 not in LOCO_API_IDS.values()  # kMove: locomotion velocity belongs to teleop | Assertion | Checks 2001 not in LOCO_API_IDS.values(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | def test_no_low_level_command_or_process_launch_in_the_package(): | Function definition | Binds test_no_low_level_command_or_process_launch_in_the_package with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_no_low_level_command_or_process_launch_in_the_package |
| 28 | for path in sorted(PACKAGE.glob("*.py")): | Iteration | Binds path for members of sorted(PACKAGE.glob('*.py')). | Repeats the enclosed operations in test_no_low_level_command_or_process_launch_in_the_package. | Loop body |
| 29 | tree = ast.parse(path.read_text()) | API call | Invokes path.read_text with the resolved arguments. | path.read_text. Runs in test_no_low_level_command_or_process_launch_in_the_package. | path.read_text |
| 30 | for node in ast.walk(tree): | Iteration | Binds node for members of ast.walk(tree). | Repeats the enclosed operations in test_no_low_level_command_or_process_launch_in_the_package. | Loop body |
| 31 | name = node.id if isinstance(node, ast.Name) else node.attr if isinstance(node, ast.Attribute) else None | Assignment / annotation | Updates name from node.id if isinstance(node, ast.Name) else node.attr if isinstance(node, ast.Attribute) else None. | Evaluated in test_no_low_level_command_or_process_launch_in_the_package; state changes may affect later calls. | name |
| 32 | assert name not in FORBIDDEN_NAMES, (path.name, name) | Assertion | Checks name not in FORBIDDEN_NAMES. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 33 | if isinstance(node, (ast.Import, ast.ImportFrom)): | Conditional | Checks isinstance(node, (ast.Import, ast.ImportFrom)). | Only the matching branch executes in test_no_low_level_command_or_process_launch_in_the_package. | Branch body |
| 34 | mods = [node.module or ""] if isinstance(node, ast.ImportFrom) else [a.name for a in node.names] | Assignment / annotation | Updates mods from [node.module or ''] if isinstance(node, ast.ImportFrom) else [a.name for a in node.names]. | Evaluated in test_no_low_level_command_or_process_launch_in_the_package; state changes may affect later calls. | mods |
| 35 | for mod in mods: | Iteration | Binds mod for members of mods. | Repeats the enclosed operations in test_no_low_level_command_or_process_launch_in_the_package. | Loop body |
| 36 | assert not mod.startswith(("booster_robotics_sdk", "unitree", "subprocess", "os")), (path.name, mod) | Assertion | Checks not mod.startswith(('booster_robotics_sdk', 'unitree', 'subprocess', 'os')). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 37 | if isinstance(node, ast.Constant) and isinstance(node.value, str): | Conditional | Checks isinstance(node, ast.Constant) and isinstance(node.value, str). | Only the matching branch executes in test_no_low_level_command_or_process_launch_in_the_package. | Branch body |
| 38 | assert "lowcmd" not in node.value.lower() and "joint_ctrl" not in node.value, (path.name, node.value) | Assertion | Checks 'lowcmd' not in node.value.lower() and 'joint_ctrl' not in node.value. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 39 | assert "tools/booster_real" not in node.value, path.name | Assertion | Checks 'tools/booster_real' not in node.value. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | def test_import_loads_no_ros_or_sdk_in_a_fresh_interpreter(): | Function definition | Binds test_import_loads_no_ros_or_sdk_in_a_fresh_interpreter with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_import_loads_no_ros_or_sdk_in_a_fresh_interpreter |
| 43 | code = ( | Assignment / annotation | Updates code from "import sys; sys.path.insert(0, %r); import booster_t2_actions as b; p = b.create_port(); p.facts(); p.approved(); bad = [m for m in sys.modules if m.split('.'…. | Evaluated in test_import_loads_no_ros_or_sdk_in_a_fresh_interpreter; state changes may affect later calls. | code |
| 44 | "import sys; sys.path.insert(0, %r); import booster_t2_actions as b; " | Statement / continuation | Contributes "import sys; sys.path.insert(0, %r); import booster_t2_actions as b; " to the surrounding expression, declaration or configuration. | Interpreted in test_import_loads_no_ros_or_sdk_in_a_fresh_interpreter; effects depend on adjacent lines. | Enclosing construct |
| 45 | "p = b.create_port(); p.facts(); p.approved(); " | Statement / continuation | Contributes "p = b.create_port(); p.facts(); p.approved(); " to the surrounding expression, declaration or configuration. | Interpreted in test_import_loads_no_ros_or_sdk_in_a_fresh_interpreter; effects depend on adjacent lines. | Enclosing construct |
| 46 | "bad = [m for m in sys.modules if m.split('.')[0] in ('rclpy', 'booster_interface', 'booster_robotics_sdk_python')]; " | Statement / continuation | Contributes "bad = [m for m in sys.modules if m.split('.')[0] in ('rclpy', 'booster_interface', 'booster_robotics_sdk_python')]; " to the surrounding expression, declaration or configuration. | Interpreted in test_import_loads_no_ros_or_sdk_in_a_fresh_interpreter; effects depend on adjacent lines. | Enclosing construct |
| 47 | "print(bad)" % str(PYTHON_DIR) | Function or method call | Applies str to PYTHON_DIR. | Runs when test_import_loads_no_ros_or_sdk_in_a_fresh_interpreter reaches the expression. | str |
| 48 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True).stdout.strip() | API call | Invokes subprocess.run with the resolved arguments. | [sys.executable, '-c', code], capture_output=True, text=True, check=True. Runs in test_import_loads_no_ros_or_sdk_in_a_fresh_interpreter. | subprocess.run |
| 50 | assert out == "[]" | Assertion | Checks out == '[]'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | def test_only_the_rpc_backend_imports_ros_and_only_inside_a_function(): | Function definition | Binds test_only_the_rpc_backend_imports_ros_and_only_inside_a_function with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_only_the_rpc_backend_imports_ros_and_only_inside_a_function |
| 54 | for path in sorted(PACKAGE.glob("*.py")): | Iteration | Binds path for members of sorted(PACKAGE.glob('*.py')). | Repeats the enclosed operations in test_only_the_rpc_backend_imports_ros_and_only_inside_a_function. | Loop body |
| 55 | tree = ast.parse(path.read_text()) | API call | Invokes path.read_text with the resolved arguments. | path.read_text. Runs in test_only_the_rpc_backend_imports_ros_and_only_inside_a_function. | path.read_text |
| 56 | for node in ast.walk(tree): | Iteration | Binds node for members of ast.walk(tree). | Repeats the enclosed operations in test_only_the_rpc_backend_imports_ros_and_only_inside_a_function. | Loop body |
| 57 | if isinstance(node, (ast.Import, ast.ImportFrom)): | Conditional | Checks isinstance(node, (ast.Import, ast.ImportFrom)). | Only the matching branch executes in test_only_the_rpc_backend_imports_ros_and_only_inside_a_function. | Branch body |
| 58 | mods = [node.module or ""] if isinstance(node, ast.ImportFrom) else [a.name for a in node.names] | Assignment / annotation | Updates mods from [node.module or ''] if isinstance(node, ast.ImportFrom) else [a.name for a in node.names]. | Evaluated in test_only_the_rpc_backend_imports_ros_and_only_inside_a_function; state changes may affect later calls. | mods |
| 59 | if any(m.startswith(("rclpy", "booster_interface")) for m in mods): | Conditional | Checks any((m.startswith(('rclpy', 'booster_interface')) for m in mods)). | Only the matching branch executes in test_only_the_rpc_backend_imports_ros_and_only_inside_a_function. | Branch body |
| 60 | assert path.name == "rpc_backend.py" and node not in tree.body, (path.name, mods) | Assertion | Checks path.name == 'rpc_backend.py' and node not in tree.body. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-42928a4f3cd8d8"></a>

#### 10.956 Booster_T2/python/tests/test_lifecycle.py

- Package and format — · python · test/development. 30 lines.
- Role Every allowed and forbidden action-state transition..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/robots/unitree_r1/lifecycle.py](part_040.md#f-1899c265c24887), [Booster_T2/python/booster_t2_actions/lifecycle.py](part_076.md#f-1865fd5ba0c67d).
- Referenced by No incoming static filename match.
- Definitions test_transition_table L20, test_terminal_states_have_no_exit L28.

**Original source with line numbers**

```python
    1  """Every allowed and forbidden action-state transition."""
    2  
    3  from __future__ import annotations
    4  
    5  import itertools
    6  
    7  import pytest
    8  
    9  from booster_t2_actions.lifecycle import TERMINAL, TRANSITIONS, ActionState, InvalidTransition, check_transition
   10  
   11  S = ActionState
   12  ALLOWED = {
   13      (S.ACCEPTED, S.RUNNING), (S.ACCEPTED, S.COMPLETED), (S.ACCEPTED, S.FAILED), (S.ACCEPTED, S.TIMED_OUT),
   14      (S.ACCEPTED, S.UNCONFIRMED),
   15      (S.RUNNING, S.COMPLETED), (S.RUNNING, S.FAILED), (S.RUNNING, S.TIMED_OUT), (S.RUNNING, S.UNCONFIRMED),
   16  }
   17  
   18  
   19  @pytest.mark.parametrize("old,new", list(itertools.product(S, S)))
   20  def test_transition_table(old, new):
   21      if (old, new) in ALLOWED:
   22          check_transition(old, new)
   23      else:
   24          with pytest.raises(InvalidTransition):
   25              check_transition(old, new)
   26  
   27  
   28  def test_terminal_states_have_no_exit():
   29      assert all(TRANSITIONS[s] == frozenset() for s in TERMINAL)
   30      assert set(S) - TERMINAL == {S.ACCEPTED, S.RUNNING}
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Every allowed and forbidden action-state transition.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import itertools | Python import | import itertools | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from booster_t2_actions.lifecycle import TERMINAL, TRANSITIONS, ActionState, InvalidTransition, check_transition | Python import | from booster_t2_actions.lifecycle import TERMINAL, TRANSITIONS, ActionState, InvalidTransition, check_transition | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | S = ActionState | Assignment / annotation | Updates S from ActionState. | Evaluated in module / file scope; state changes may affect later calls. | S |
| 12 | ALLOWED = { | Assignment / annotation | Updates ALLOWED from {(S.ACCEPTED, S.RUNNING), (S.ACCEPTED, S.COMPLETED), (S.ACCEPTED, S.FAILED), (S.ACCEPTED, S.TIMED_OUT), (S.ACCEPTED, S.UNCONFIRMED), (S.RUNNING, S.COMPLETED), …. | Evaluated in module / file scope; state changes may affect later calls. | ALLOWED |
| 13 | (S.ACCEPTED, S.RUNNING), (S.ACCEPTED, S.COMPLETED), (S.ACCEPTED, S.FAILED), (S.ACCEPTED, S.TIMED_OUT), | Statement / continuation | Contributes (S.ACCEPTED, S.RUNNING), (S.ACCEPTED, S.COMPLETED), (S.ACCEPTED, S.FAILED), (S.ACCEPTED, S.TIMED_OUT), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | (S.ACCEPTED, S.UNCONFIRMED), | Statement / continuation | Contributes (S.ACCEPTED, S.UNCONFIRMED), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | (S.RUNNING, S.COMPLETED), (S.RUNNING, S.FAILED), (S.RUNNING, S.TIMED_OUT), (S.RUNNING, S.UNCONFIRMED), | Statement / continuation | Contributes (S.RUNNING, S.COMPLETED), (S.RUNNING, S.FAILED), (S.RUNNING, S.TIMED_OUT), (S.RUNNING, S.UNCONFIRMED), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | @pytest.mark.parametrize("old,new", list(itertools.product(S, S))) | Function or method call | Applies pytest.mark.parametrize to 'old,new', list(itertools.product(S, S)). | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 20 | def test_transition_table(old, new): | Function definition | Binds test_transition_table with arguments old, new . | Defines the callable during module or class initialization; body runs on invocation. | test_transition_table |
| 21 | if (old, new) in ALLOWED: | Conditional | Checks (old, new) in ALLOWED. | Only the matching branch executes in test_transition_table. | Branch body |
| 22 | check_transition(old, new) | Function or method call | Applies check_transition to old, new. | Runs when test_transition_table reaches the expression. | check_transition |
| 23 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in test_transition_table; effects depend on adjacent lines. | Enclosing construct |
| 24 | with pytest.raises(InvalidTransition): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 25 | check_transition(old, new) | Function or method call | Applies check_transition to old, new. | Runs when test_transition_table reaches the expression. | check_transition |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | def test_terminal_states_have_no_exit(): | Function definition | Binds test_terminal_states_have_no_exit with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_terminal_states_have_no_exit |
| 29 | assert all(TRANSITIONS[s] == frozenset() for s in TERMINAL) | Assertion | Checks all((TRANSITIONS[s] == frozenset() for s in TERMINAL)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 30 | assert set(S) - TERMINAL == {S.ACCEPTED, S.RUNNING} | Assertion | Checks set(S) - TERMINAL == {S.ACCEPTED, S.RUNNING}. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-5064b0991ef29e"></a>

#### 10.957 Booster_T2/python/tests/test_port.py

- Package and format — · python · test/development. 242 lines.
- Role BoosterActionPort: allowlist, policy, identity, lifecycle (deterministic, no hardware)..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions port_with L29, states L34, test_only_approved_actions_are_reachable L41, test_approved_actions_map_to_one_api_and_body L50, test_protected_actions_are_refused_before_any_backend L59, test_physical_is_refused_even_with_a_configured_rpc L70, test_create_port_cannot_enable_physical_execution L82, test_physical_when_enabled_reaches_only_the_rpc_backend L90, test_success_runs_then_completes_on_the_clock L109, test_scenarios_end_truthfully L131, test_reject_carries_the_robot_code L140, test_hang_times_out_and_a_late_result_never_rewrites_it L146, test_duplicate_and_foreign_reports_are_ignored L157, test_unavailable_backend_refuses_before_sending L167, test_duplicate_request_id_returns_the_same_request_without_a_second_start L177, test_same_request_id_for_another_request_is_a_conflict L187, test_one_action_at_a_time L198, test_cancel_is_not_supported L208, test_metadata_reads_never_reach_a_backend L216, test_a_time_jump_never_lets_a_late_result_beat_the_deadline L228, test_a_report_before_the_deadline_wins_even_in_one_jump L237, Exploding L217, no_call L221, start L218.

**Original source with line numbers**

```python
    1  """BoosterActionPort: allowlist, policy, identity, lifecycle (deterministic, no hardware)."""
    2  
    3  from __future__ import annotations
    4  
    5  import pytest
    6  
    7  from booster_t2_actions import (
    8      APPROVED,
    9      ActionBusy,
   10      ActionInterfaceUnavailable,
   11      ActionNotApproved,
   12      ActionProtected,
   13      ActionState,
   14      BackendUpdate,
   15      BoosterActionPort,
   16      CancelNotSupported,
   17      Hazard,
   18      MockActionBackend,
   19      PhysicalExecutionDisabled,
   20      RequestIdConflict,
   21      RosRpcActionBackend,
   22      Scenario,
   23      create_port,
   24  )
   25  
   26  S = ActionState
   27  
   28  
   29  def port_with(clock, scenario=Scenario.SUCCESS, **kw):
   30      sim = MockActionBackend(scenario, **kw)
   31      return BoosterActionPort(simulation=sim, hardware=RosRpcActionBackend(None), clock=clock), sim
   32  
   33  
   34  def states(record):
   35      return [e.state for e in record.events]
   36  
   37  
   38  # ---- allowlist ------------------------------------------------------------------------------
   39  
   40  
   41  def test_only_approved_actions_are_reachable(clock):
   42      port, sim = port_with(clock)
   43      for forbidden in ("WaveHand", "ChangeMode", "B1LocoClient::WaveHand", "Move", "LowCmd", "SetFsmId", "dance", "traj_load",
   44                        "wave_hand()", ""):
   45          with pytest.raises(ActionNotApproved):
   46              port.submit(f"r-{forbidden}", forbidden, "simulate")
   47      assert sim.starts == []
   48  
   49  
   50  def test_approved_actions_map_to_one_api_and_body(clock):
   51      port, sim = port_with(clock, Scenario.IMMEDIATE)
   52      for i, spec in enumerate(a for a in APPROVED.values() if a.hazard != Hazard.PROTECTED):
   53          record = port.submit(f"r{i}", spec.action_id, "simulate", **({"closure": 0.5} if "grasp" in spec.action_id else {}))
   54          assert record.state == S.COMPLETED and record.label == spec.label
   55      assert [a for _, a in sim.starts] == [a.action_id for a in APPROVED.values() if a.hazard != Hazard.PROTECTED]
   56      assert APPROVED["wave_hand"].api_id == 2005 and dict(APPROVED["wave_hand"].body) == {"hand_index": 1, "hand_action": 0}
   57  
   58  
   59  def test_protected_actions_are_refused_before_any_backend(clock):
   60      port, sim = port_with(clock)
   61      for action in ("mode_damping", "lie_down"):
   62          with pytest.raises(ActionProtected):
   63              port.submit("p", action, "simulate")
   64      assert sim.starts == []
   65  
   66  
   67  # ---- physical policy --------------------------------------------------------------------------
   68  
   69  
   70  def test_physical_is_refused_even_with_a_configured_rpc(clock):
   71      calls = []
   72      port = BoosterActionPort(
   73          simulation=MockActionBackend(),
   74          hardware=RosRpcActionBackend(lambda *a: calls.append(a) or (0, "")),
   75          clock=clock,
   76      )
   77      with pytest.raises(PhysicalExecutionDisabled):
   78          port.submit("h1", "wave_hand", "physical")
   79      assert calls == [] and port.facts().physical_enabled is False and port.facts().real_adapter is True
   80  
   81  
   82  def test_create_port_cannot_enable_physical_execution(clock, monkeypatch):
   83      for name in ("BOOSTER_PHYSICAL", "BOOSTER_T2_PHYSICAL_EXECUTION", "DASHBOARD_PHYSICAL_EXECUTION"):
   84          monkeypatch.setenv(name, "1")
   85      facts = create_port(clock=clock).facts()
   86      assert facts.physical_enabled is False and facts.hardware_reason and facts.simulation is True
   87      assert facts.cancel is False
   88  
   89  
   90  def test_physical_when_enabled_reaches_only_the_rpc_backend(clock):
   91      """The hardware path itself (enabled only here, in a test): acknowledgement, never completion."""
   92      sent = []
   93      port = BoosterActionPort(
   94          simulation=MockActionBackend(),
   95          hardware=RosRpcActionBackend(lambda api, body, t: sent.append((api, body)) or (0, "")),
   96          physical_enabled=True,
   97          clock=clock,
   98      )
   99      record = port.submit("h2", "wave_hand", "physical")
  100      assert sent == [(2005, '{"hand_action":0,"hand_index":1}')]
  101      assert record.state == S.ACKNOWLEDGED and record.terminal and record.backend == "hardware"
  102      clock.advance(100)
  103      assert port.get("h2").state == S.ACKNOWLEDGED  # nothing invents a completion
  104  
  105  
  106  # ---- simulated lifecycle -----------------------------------------------------------------------
  107  
  108  
  109  def test_success_runs_then_completes_on_the_clock(clock):
  110      port, _ = port_with(clock)
  111      record = port.submit("r1", "wave_hand", "simulate")
  112      assert record.state == S.RUNNING and record.started_at == clock.now and record.finished_at is None
  113      clock.advance(APPROVED["wave_hand"].simulated_duration_s - 0.01)
  114      assert port.get("r1").state == S.RUNNING
  115      clock.advance(0.02)
  116      done = port.get("r1")
  117      # The completion time is the backend's report time, not the time it was read.
  118      assert done.state == S.COMPLETED and done.finished_at == done.started_at + APPROVED["wave_hand"].simulated_duration_s
  119      assert states(done) == [S.RUNNING, S.COMPLETED]
  120  
  121  
  122  @pytest.mark.parametrize("scenario,first,final", [
  123      (Scenario.IMMEDIATE, S.COMPLETED, S.COMPLETED),
  124      (Scenario.REJECT, S.REJECTED, S.REJECTED),
  125      (Scenario.FAIL, S.RUNNING, S.FAILED),
  126      (Scenario.NO_RESPONSE, S.UNCONFIRMED, S.UNCONFIRMED),
  127      (Scenario.CONTACT_LOST, S.RUNNING, S.UNCONFIRMED),
  128      (Scenario.MALFORMED, S.RUNNING, S.UNCONFIRMED),
  129      (Scenario.ERROR, S.UNCONFIRMED, S.UNCONFIRMED),
  130  ])
  131  def test_scenarios_end_truthfully(clock, scenario, first, final):
  132      port, _ = port_with(clock, scenario)
  133      assert port.submit("r", "wave_hand", "simulate").state == first
  134      clock.advance(60)
  135      record = port.get("r")
  136      assert record.state == final and record.terminal
  137      assert S.COMPLETED not in states(record) or final == S.COMPLETED
  138  
  139  
  140  def test_reject_carries_the_robot_code(clock):
  141      port, _ = port_with(clock, Scenario.REJECT)
  142      record = port.submit("r", "get_up", "simulate")
  143      assert record.code == 502 and "StateTransitionFailed" in record.reason and record.started_at is None
  144  
  145  
  146  def test_hang_times_out_and_a_late_result_never_rewrites_it(clock):
  147      for scenario in (Scenario.HANG, Scenario.LATE_RESULT):
  148          port, _ = port_with(clock, scenario)
  149          port.submit("r", "head_center", "simulate")
  150          clock.advance(APPROVED["head_center"].timeout_s + 0.5)
  151          assert port.get("r").state == S.TIMED_OUT
  152          clock.advance(10)  # the late COMPLETED arrives
  153          assert port.get("r").state == S.TIMED_OUT
  154          assert port.ignored_reports == (1 if scenario == Scenario.LATE_RESULT else 0)
  155  
  156  
  157  def test_duplicate_and_foreign_reports_are_ignored(clock):
  158      port, sim = port_with(clock, Scenario.DUPLICATE_RESULT)
  159      port.submit("r", "wave_hand", "simulate")
  160      sim.inject("unknown-id", clock.now + 1, BackendUpdate(S.COMPLETED, "foreign"))
  161      clock.advance(30)
  162      record = port.get("r")
  163      assert record.state == S.COMPLETED and states(record) == [S.RUNNING, S.COMPLETED]
  164      assert port.ignored_reports == 2
  165  
  166  
  167  def test_unavailable_backend_refuses_before_sending(clock):
  168      port, sim = port_with(clock, Scenario.UNAVAILABLE)
  169      with pytest.raises(ActionInterfaceUnavailable):
  170          port.submit("r", "wave_hand", "simulate")
  171      assert sim.starts == [] and port.records() == [] and port.facts().simulation is False
  172  
  173  
  174  # ---- identity and concurrency --------------------------------------------------------------------
  175  
  176  
  177  def test_duplicate_request_id_returns_the_same_request_without_a_second_start(clock):
  178      port, sim = port_with(clock)
  179      first = port.submit("dup", "wave_hand", "simulate")
  180      again = port.submit("dup", "wave_hand", "simulate")
  181      assert again == first and sim.starts == [("dup", "wave_hand")]
  182      clock.advance(10)
  183      assert port.submit("dup", "wave_hand", "simulate").state == S.COMPLETED  # after completion too
  184      assert sim.starts == [("dup", "wave_hand")]
  185  
  186  
  187  def test_same_request_id_for_another_request_is_a_conflict(clock):
  188      port, sim = port_with(clock)
  189      port.submit("dup", "wave_hand", "simulate")
  190      for action, mode in (("handshake", "simulate"), ("wave_hand", "physical")):
  191          with pytest.raises((RequestIdConflict, PhysicalExecutionDisabled)):
  192              port.submit("dup", action, mode)
  193      with pytest.raises(RequestIdConflict):
  194          port.submit("dup", "handshake", "simulate")
  195      assert len(sim.starts) == 1
  196  
  197  
  198  def test_one_action_at_a_time(clock):
  199      port, sim = port_with(clock)
  200      port.submit("a", "dance_charleston", "simulate")
  201      with pytest.raises(ActionBusy) as busy:
  202          port.submit("b", "wave_hand", "simulate")
  203      assert busy.value.active_request_id == "a" and len(sim.starts) == 1
  204      clock.advance(APPROVED["dance_charleston"].simulated_duration_s + 0.1)
  205      assert port.submit("b", "wave_hand", "simulate").state == S.RUNNING
  206  
  207  
  208  def test_cancel_is_not_supported(clock):
  209      port, _ = port_with(clock)
  210      port.submit("a", "wave_hand", "simulate")
  211      with pytest.raises(CancelNotSupported):
  212          port.cancel("a")
  213      assert port.get("a").state == S.RUNNING  # untouched
  214  
  215  
  216  def test_metadata_reads_never_reach_a_backend(clock):
  217      class Exploding(MockActionBackend):
  218          def start(self, *a, **k):
  219              raise AssertionError("metadata read started an action")
  220  
  221      def no_call(*a):
  222          raise AssertionError("metadata read called the robot")
  223  
  224      port = BoosterActionPort(simulation=Exploding(), hardware=RosRpcActionBackend(no_call), clock=clock)
  225      port.facts(), port.approved(), port.spec("wave_hand"), port.records(), port.active(), port.get("x")
  226  
  227  
  228  def test_a_time_jump_never_lets_a_late_result_beat_the_deadline(clock):
  229      port, _ = port_with(clock, Scenario.LATE_RESULT)
  230      port.submit("r", "head_center", "simulate")
  231      clock.advance(APPROVED["head_center"].timeout_s + 5.0)  # one jump past the deadline and the late report
  232      record = port.get("r")
  233      assert record.state == S.TIMED_OUT and port.ignored_reports == 1
  234      assert record.finished_at == record.started_at + APPROVED["head_center"].timeout_s  # timed out at its deadline
  235  
  236  
  237  def test_a_report_before_the_deadline_wins_even_in_one_jump(clock):
  238      port, _ = port_with(clock)
  239      port.submit("r", "head_center", "simulate")
  240      clock.advance(APPROVED["head_center"].timeout_s + 5.0)
  241      record = port.get("r")
  242      assert record.state == S.COMPLETED and record.finished_at == record.started_at + APPROVED["head_center"].simulated_duration_s
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """BoosterActionPort: allowlist, policy, identity, lifecycle (deterministic, no hardware).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | from booster_t2_actions import ( | Python import | from booster_t2_actions import APPROVED, ActionBusy, ActionInterfaceUnavailable, ActionNotApproved, ActionProtected, ActionState, BackendUpdate, BoosterActionPort, CancelNotS… | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | APPROVED, | Statement / continuation | Contributes APPROVED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | ActionBusy, | Statement / continuation | Contributes ActionBusy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | ActionInterfaceUnavailable, | Statement / continuation | Contributes ActionInterfaceUnavailable, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | ActionNotApproved, | Statement / continuation | Contributes ActionNotApproved, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | ActionProtected, | Statement / continuation | Contributes ActionProtected, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | ActionState, | Statement / continuation | Contributes ActionState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | BackendUpdate, | Statement / continuation | Contributes BackendUpdate, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | BoosterActionPort, | Statement / continuation | Contributes BoosterActionPort, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | CancelNotSupported, | Statement / continuation | Contributes CancelNotSupported, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | Hazard, | Statement / continuation | Contributes Hazard, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | MockActionBackend, | Statement / continuation | Contributes MockActionBackend, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | PhysicalExecutionDisabled, | Statement / continuation | Contributes PhysicalExecutionDisabled, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | RequestIdConflict, | Statement / continuation | Contributes RequestIdConflict, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | RosRpcActionBackend, | Statement / continuation | Contributes RosRpcActionBackend, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | Scenario, | Statement / continuation | Contributes Scenario, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | create_port, | Statement / continuation | Contributes create_port, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | S = ActionState | Assignment / annotation | Updates S from ActionState. | Evaluated in module / file scope; state changes may affect later calls. | S |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | def port_with(clock, scenario=Scenario.SUCCESS, **kw): | Function definition | Binds port_with with arguments clock, scenario=Scenario.SUCCESS, **kw . | Defines the callable during module or class initialization; body runs on invocation. | port_with |
| 30 | sim = MockActionBackend(scenario, **kw) | Assignment / annotation | Updates sim from MockActionBackend(scenario, **kw). | Evaluated in port_with; state changes may affect later calls. | sim |
| 31 | return BoosterActionPort(simulation=sim, hardware=RosRpcActionBackend(None), clock=clock), sim | Return | Exits with (BoosterActionPort(simulation=sim, hardware=RosRpcActionBackend(None), clock=clock), sim). | Control and any result return to the caller. | Caller |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | def states(record): | Function definition | Binds states with arguments record . | Defines the callable during module or class initialization; body runs on invocation. | states |
| 35 | return [e.state for e in record.events] | Return | Exits with [e.state for e in record.events]. | Control and any result return to the caller. | Caller |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | # ---- allowlist ------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | def test_only_approved_actions_are_reachable(clock): | Function definition | Binds test_only_approved_actions_are_reachable with arguments clock . | Defines the callable during module or class initialization; body runs on invocation. | test_only_approved_actions_are_reachable |
| 42 | port, sim = port_with(clock) | Assignment / annotation | Updates (port, sim) from port_with(clock). | Evaluated in test_only_approved_actions_are_reachable; state changes may affect later calls. | (port, sim) |
| 43 | for forbidden in ("WaveHand", "ChangeMode", "B1LocoClient::WaveHand", "Move", "LowCmd", "SetFsmId", "dance", "traj_load", | Iteration | Binds forbidden for members of ('WaveHand', 'ChangeMode', 'B1LocoClient::WaveHand', 'Move', 'LowCmd', 'SetFsmId', 'dance', 'traj_load', 'wave_hand()', ''). | Repeats the enclosed operations in test_only_approved_actions_are_reachable. | Loop body |
| 44 | "wave_hand()", ""): | Statement / continuation | Contributes "wave_hand()", ""): to the surrounding expression, declaration or configuration. | Interpreted in test_only_approved_actions_are_reachable; effects depend on adjacent lines. | Enclosing construct |
| 45 | with pytest.raises(ActionNotApproved): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 46 | port.submit(f"r-{forbidden}", forbidden, "simulate") | Function or method call | Applies port.submit to f'r-{forbidden}', forbidden, 'simulate'. | Runs when test_only_approved_actions_are_reachable reaches the expression. | port.submit |
| 47 | assert sim.starts == [] | Assertion | Checks sim.starts == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | def test_approved_actions_map_to_one_api_and_body(clock): | Function definition | Binds test_approved_actions_map_to_one_api_and_body with arguments clock . | Defines the callable during module or class initialization; body runs on invocation. | test_approved_actions_map_to_one_api_and_body |
| 51 | port, sim = port_with(clock, Scenario.IMMEDIATE) | Assignment / annotation | Updates (port, sim) from port_with(clock, Scenario.IMMEDIATE). | Evaluated in test_approved_actions_map_to_one_api_and_body; state changes may affect later calls. | (port, sim) |
| 52 | for i, spec in enumerate(a for a in APPROVED.values() if a.hazard != Hazard.PROTECTED): | Iteration | Binds (i, spec) for members of enumerate((a for a in APPROVED.values() if a.hazard != Hazard.PROTECTED)). | Repeats the enclosed operations in test_approved_actions_map_to_one_api_and_body. | Loop body |
| 53 | record = port.submit(f"r{i}", spec.action_id, "simulate", **({"closure": 0.5} if "grasp" in spec.action_id else {})) | Assignment / annotation | Updates record from port.submit(f'r{i}', spec.action_id, 'simulate', **{'closure': 0.5} if 'grasp' in spec.action_id else {}). | Evaluated in test_approved_actions_map_to_one_api_and_body; state changes may affect later calls. | record |
| 54 | assert record.state == S.COMPLETED and record.label == spec.label | Assertion | Checks record.state == S.COMPLETED and record.label == spec.label. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 55 | assert [a for _, a in sim.starts] == [a.action_id for a in APPROVED.values() if a.hazard != Hazard.PROTECTED] | Assertion | Checks [a for _, a in sim.starts] == [a.action_id for a in APPROVED.values() if a.hazard != Hazard.PROTECTED]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 56 | assert APPROVED["wave_hand"].api_id == 2005 and dict(APPROVED["wave_hand"].body) == {"hand_index": 1, "hand_action": 0} | Assertion | Checks APPROVED['wave_hand'].api_id == 2005 and dict(APPROVED['wave_hand'].body) == {'hand_index': 1, 'hand_action': 0}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | def test_protected_actions_are_refused_before_any_backend(clock): | Function definition | Binds test_protected_actions_are_refused_before_any_backend with arguments clock . | Defines the callable during module or class initialization; body runs on invocation. | test_protected_actions_are_refused_before_any_backend |
| 60 | port, sim = port_with(clock) | Assignment / annotation | Updates (port, sim) from port_with(clock). | Evaluated in test_protected_actions_are_refused_before_any_backend; state changes may affect later calls. | (port, sim) |
| 61 | for action in ("mode_damping", "lie_down"): | Iteration | Binds action for members of ('mode_damping', 'lie_down'). | Repeats the enclosed operations in test_protected_actions_are_refused_before_any_backend. | Loop body |
| 62 | with pytest.raises(ActionProtected): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 63 | port.submit("p", action, "simulate") | Function or method call | Applies port.submit to 'p', action, 'simulate'. | Runs when test_protected_actions_are_refused_before_any_backend reaches the expression. | port.submit |
| 64 | assert sim.starts == [] | Assertion | Checks sim.starts == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | # ---- physical policy -------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | def test_physical_is_refused_even_with_a_configured_rpc(clock): | Function definition | Binds test_physical_is_refused_even_with_a_configured_rpc with arguments clock . | Defines the callable during module or class initialization; body runs on invocation. | test_physical_is_refused_even_with_a_configured_rpc |
| 71 | calls = [] | Assignment / annotation | Updates calls from []. | Evaluated in test_physical_is_refused_even_with_a_configured_rpc; state changes may affect later calls. | calls |
| 72 | port = BoosterActionPort( | Assignment / annotation | Updates port from BoosterActionPort(simulation=MockActionBackend(), hardware=RosRpcActionBackend(lambda *a: calls.append(a) or (0, '')), clock=clock). | Evaluated in test_physical_is_refused_even_with_a_configured_rpc; state changes may affect later calls. | port |
| 73 | simulation=MockActionBackend(), | Function or method call | Applies MockActionBackend to the configured arguments. | Runs when test_physical_is_refused_even_with_a_configured_rpc reaches the expression. | MockActionBackend |
| 74 | hardware=RosRpcActionBackend(lambda *a: calls.append(a) or (0, "")), | Function or method call | Applies RosRpcActionBackend to lambda *a: calls.append(a) or (0, ''). | Runs when test_physical_is_refused_even_with_a_configured_rpc reaches the expression. | RosRpcActionBackend |
| 75 | clock=clock, | Statement / continuation | Contributes clock=clock, to the surrounding expression, declaration or configuration. | Interpreted in test_physical_is_refused_even_with_a_configured_rpc; effects depend on adjacent lines. | Enclosing construct |
| 76 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 | with pytest.raises(PhysicalExecutionDisabled): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 78 | port.submit("h1", "wave_hand", "physical") | Function or method call | Applies port.submit to 'h1', 'wave_hand', 'physical'. | Runs when test_physical_is_refused_even_with_a_configured_rpc reaches the expression. | port.submit |
| 79 | assert calls == [] and port.facts().physical_enabled is False and port.facts().real_adapter is True | Assertion | Checks calls == [] and port.facts().physical_enabled is False and (port.facts().real_adapter is True). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | def test_create_port_cannot_enable_physical_execution(clock, monkeypatch): | Function definition | Binds test_create_port_cannot_enable_physical_execution with arguments clock, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_create_port_cannot_enable_physical_execution |
| 83 | for name in ("BOOSTER_PHYSICAL", "BOOSTER_T2_PHYSICAL_EXECUTION", "DASHBOARD_PHYSICAL_EXECUTION"): | Iteration | Binds name for members of ('BOOSTER_PHYSICAL', 'BOOSTER_T2_PHYSICAL_EXECUTION', 'DASHBOARD_PHYSICAL_EXECUTION'). | Repeats the enclosed operations in test_create_port_cannot_enable_physical_execution. | Loop body |
| 84 | monkeypatch.setenv(name, "1") | Function or method call | Applies monkeypatch.setenv to name, '1'. | Runs when test_create_port_cannot_enable_physical_execution reaches the expression. | monkeypatch.setenv |
| 85 | facts = create_port(clock=clock).facts() | Assignment / annotation | Updates facts from create_port(clock=clock).facts(). | Evaluated in test_create_port_cannot_enable_physical_execution; state changes may affect later calls. | facts |
| 86 | assert facts.physical_enabled is False and facts.hardware_reason and facts.simulation is True | Assertion | Checks facts.physical_enabled is False and facts.hardware_reason and (facts.simulation is True). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 87 | assert facts.cancel is False | Assertion | Checks facts.cancel is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | def test_physical_when_enabled_reaches_only_the_rpc_backend(clock): | Function definition | Binds test_physical_when_enabled_reaches_only_the_rpc_backend with arguments clock . | Defines the callable during module or class initialization; body runs on invocation. | test_physical_when_enabled_reaches_only_the_rpc_backend |
| 91 | """The hardware path itself (enabled only here, in a test): acknowledgement, never completion.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 92 | sent = [] | Assignment / annotation | Updates sent from []. | Evaluated in test_physical_when_enabled_reaches_only_the_rpc_backend; state changes may affect later calls. | sent |
| 93 | port = BoosterActionPort( | Assignment / annotation | Updates port from BoosterActionPort(simulation=MockActionBackend(), hardware=RosRpcActionBackend(lambda api, body, t: sent.append((api, body)) or (0, '')), physical_enabled=True…. | Evaluated in test_physical_when_enabled_reaches_only_the_rpc_backend; state changes may affect later calls. | port |
| 94 | simulation=MockActionBackend(), | Function or method call | Applies MockActionBackend to the configured arguments. | Runs when test_physical_when_enabled_reaches_only_the_rpc_backend reaches the expression. | MockActionBackend |
| 95 | hardware=RosRpcActionBackend(lambda api, body, t: sent.append((api, body)) or (0, "")), | Function or method call | Applies RosRpcActionBackend to lambda api, body, t: sent.append((api, body)) or (0, ''). | Runs when test_physical_when_enabled_reaches_only_the_rpc_backend reaches the expression. | RosRpcActionBackend |
| 96 | physical_enabled=True, | Statement / continuation | Contributes physical_enabled=True, to the surrounding expression, declaration or configuration. | Interpreted in test_physical_when_enabled_reaches_only_the_rpc_backend; effects depend on adjacent lines. | Enclosing construct |
| 97 | clock=clock, | Statement / continuation | Contributes clock=clock, to the surrounding expression, declaration or configuration. | Interpreted in test_physical_when_enabled_reaches_only_the_rpc_backend; effects depend on adjacent lines. | Enclosing construct |
| 98 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 | record = port.submit("h2", "wave_hand", "physical") | Assignment / annotation | Updates record from port.submit('h2', 'wave_hand', 'physical'). | Evaluated in test_physical_when_enabled_reaches_only_the_rpc_backend; state changes may affect later calls. | record |
| 100 | assert sent == [(2005, '{"hand_action":0,"hand_index":1}')] | Assertion | Checks sent == [(2005, '{"hand_action":0,"hand_index":1}')]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 101 | assert record.state == S.ACKNOWLEDGED and record.terminal and record.backend == "hardware" | Assertion | Checks record.state == S.ACKNOWLEDGED and record.terminal and (record.backend == 'hardware'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 102 | clock.advance(100) | Function or method call | Applies clock.advance to 100. | Runs when test_physical_when_enabled_reaches_only_the_rpc_backend reaches the expression. | clock.advance |
| 103 | assert port.get("h2").state == S.ACKNOWLEDGED  # nothing invents a completion | Assertion | Checks port.get('h2').state == S.ACKNOWLEDGED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | # ---- simulated lifecycle ----------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | def test_success_runs_then_completes_on_the_clock(clock): | Function definition | Binds test_success_runs_then_completes_on_the_clock with arguments clock . | Defines the callable during module or class initialization; body runs on invocation. | test_success_runs_then_completes_on_the_clock |
| 110 | port, _ = port_with(clock) | Assignment / annotation | Updates (port, _) from port_with(clock). | Evaluated in test_success_runs_then_completes_on_the_clock; state changes may affect later calls. | (port, _) |
| 111 | record = port.submit("r1", "wave_hand", "simulate") | Assignment / annotation | Updates record from port.submit('r1', 'wave_hand', 'simulate'). | Evaluated in test_success_runs_then_completes_on_the_clock; state changes may affect later calls. | record |
| 112 | assert record.state == S.RUNNING and record.started_at == clock.now and record.finished_at is None | Assertion | Checks record.state == S.RUNNING and record.started_at == clock.now and (record.finished_at is None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 113 | clock.advance(APPROVED["wave_hand"].simulated_duration_s - 0.01) | Function or method call | Applies clock.advance to APPROVED['wave_hand'].simulated_duration_s - 0.01. | Runs when test_success_runs_then_completes_on_the_clock reaches the expression. | clock.advance |
| 114 | assert port.get("r1").state == S.RUNNING | Assertion | Checks port.get('r1').state == S.RUNNING. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 115 | clock.advance(0.02) | Function or method call | Applies clock.advance to 0.02. | Runs when test_success_runs_then_completes_on_the_clock reaches the expression. | clock.advance |
| 116 | done = port.get("r1") | Assignment / annotation | Updates done from port.get('r1'). | Evaluated in test_success_runs_then_completes_on_the_clock; state changes may affect later calls. | done |
| 117 | # The completion time is the backend's report time, not the time it was read. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 118 | assert done.state == S.COMPLETED and done.finished_at == done.started_at + APPROVED["wave_hand"].simulated_duration_s | Assertion | Checks done.state == S.COMPLETED and done.finished_at == done.started_at + APPROVED['wave_hand'].simulated_duration_s. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 119 | assert states(done) == [S.RUNNING, S.COMPLETED] | Assertion | Checks states(done) == [S.RUNNING, S.COMPLETED]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | @pytest.mark.parametrize("scenario,first,final", [ | Function or method call | Applies pytest.mark.parametrize to 'scenario,first,final', [(Scenario.IMMEDIATE, S.COMPLETED, S.COMPLETED), (Scenario.REJECT, S.REJECTED, S.REJECTED), (Scenario.FAIL, S.RUNNING, S…. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 123 | (Scenario.IMMEDIATE, S.COMPLETED, S.COMPLETED), | Statement / continuation | Contributes (Scenario.IMMEDIATE, S.COMPLETED, S.COMPLETED), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | (Scenario.REJECT, S.REJECTED, S.REJECTED), | Statement / continuation | Contributes (Scenario.REJECT, S.REJECTED, S.REJECTED), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | (Scenario.FAIL, S.RUNNING, S.FAILED), | Statement / continuation | Contributes (Scenario.FAIL, S.RUNNING, S.FAILED), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | (Scenario.NO_RESPONSE, S.UNCONFIRMED, S.UNCONFIRMED), | Statement / continuation | Contributes (Scenario.NO_RESPONSE, S.UNCONFIRMED, S.UNCONFIRMED), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | (Scenario.CONTACT_LOST, S.RUNNING, S.UNCONFIRMED), | Statement / continuation | Contributes (Scenario.CONTACT_LOST, S.RUNNING, S.UNCONFIRMED), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | (Scenario.MALFORMED, S.RUNNING, S.UNCONFIRMED), | Statement / continuation | Contributes (Scenario.MALFORMED, S.RUNNING, S.UNCONFIRMED), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | (Scenario.ERROR, S.UNCONFIRMED, S.UNCONFIRMED), | Statement / continuation | Contributes (Scenario.ERROR, S.UNCONFIRMED, S.UNCONFIRMED), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | def test_scenarios_end_truthfully(clock, scenario, first, final): | Function definition | Binds test_scenarios_end_truthfully with arguments clock, scenario, first, final . | Defines the callable during module or class initialization; body runs on invocation. | test_scenarios_end_truthfully |
| 132 | port, _ = port_with(clock, scenario) | Assignment / annotation | Updates (port, _) from port_with(clock, scenario). | Evaluated in test_scenarios_end_truthfully; state changes may affect later calls. | (port, _) |
| 133 | assert port.submit("r", "wave_hand", "simulate").state == first | Assertion | Checks port.submit('r', 'wave_hand', 'simulate').state == first. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 134 | clock.advance(60) | Function or method call | Applies clock.advance to 60. | Runs when test_scenarios_end_truthfully reaches the expression. | clock.advance |
| 135 | record = port.get("r") | Assignment / annotation | Updates record from port.get('r'). | Evaluated in test_scenarios_end_truthfully; state changes may affect later calls. | record |
| 136 | assert record.state == final and record.terminal | Assertion | Checks record.state == final and record.terminal. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 137 | assert S.COMPLETED not in states(record) or final == S.COMPLETED | Assertion | Checks S.COMPLETED not in states(record) or final == S.COMPLETED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | def test_reject_carries_the_robot_code(clock): | Function definition | Binds test_reject_carries_the_robot_code with arguments clock . | Defines the callable during module or class initialization; body runs on invocation. | test_reject_carries_the_robot_code |
| 141 | port, _ = port_with(clock, Scenario.REJECT) | Assignment / annotation | Updates (port, _) from port_with(clock, Scenario.REJECT). | Evaluated in test_reject_carries_the_robot_code; state changes may affect later calls. | (port, _) |
| 142 | record = port.submit("r", "get_up", "simulate") | Assignment / annotation | Updates record from port.submit('r', 'get_up', 'simulate'). | Evaluated in test_reject_carries_the_robot_code; state changes may affect later calls. | record |
| 143 | assert record.code == 502 and "StateTransitionFailed" in record.reason and record.started_at is None | Assertion | Checks record.code == 502 and 'StateTransitionFailed' in record.reason and (record.started_at is None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | def test_hang_times_out_and_a_late_result_never_rewrites_it(clock): | Function definition | Binds test_hang_times_out_and_a_late_result_never_rewrites_it with arguments clock . | Defines the callable during module or class initialization; body runs on invocation. | test_hang_times_out_and_a_late_result_never_rewrites_it |
| 147 | for scenario in (Scenario.HANG, Scenario.LATE_RESULT): | Iteration | Binds scenario for members of (Scenario.HANG, Scenario.LATE_RESULT). | Repeats the enclosed operations in test_hang_times_out_and_a_late_result_never_rewrites_it. | Loop body |
| 148 | port, _ = port_with(clock, scenario) | Assignment / annotation | Updates (port, _) from port_with(clock, scenario). | Evaluated in test_hang_times_out_and_a_late_result_never_rewrites_it; state changes may affect later calls. | (port, _) |
| 149 | port.submit("r", "head_center", "simulate") | Function or method call | Applies port.submit to 'r', 'head_center', 'simulate'. | Runs when test_hang_times_out_and_a_late_result_never_rewrites_it reaches the expression. | port.submit |
| 150 | clock.advance(APPROVED["head_center"].timeout_s + 0.5) | Function or method call | Applies clock.advance to APPROVED['head_center'].timeout_s + 0.5. | Runs when test_hang_times_out_and_a_late_result_never_rewrites_it reaches the expression. | clock.advance |
| 151 | assert port.get("r").state == S.TIMED_OUT | Assertion | Checks port.get('r').state == S.TIMED_OUT. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 152 | clock.advance(10)  # the late COMPLETED arrives | Function or method call | Applies clock.advance to 10. | Runs when test_hang_times_out_and_a_late_result_never_rewrites_it reaches the expression. | clock.advance |
| 153 | assert port.get("r").state == S.TIMED_OUT | Assertion | Checks port.get('r').state == S.TIMED_OUT. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 154 | assert port.ignored_reports == (1 if scenario == Scenario.LATE_RESULT else 0) | Assertion | Checks port.ignored_reports == (1 if scenario == Scenario.LATE_RESULT else 0). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | def test_duplicate_and_foreign_reports_are_ignored(clock): | Function definition | Binds test_duplicate_and_foreign_reports_are_ignored with arguments clock . | Defines the callable during module or class initialization; body runs on invocation. | test_duplicate_and_foreign_reports_are_ignored |
| 158 | port, sim = port_with(clock, Scenario.DUPLICATE_RESULT) | Assignment / annotation | Updates (port, sim) from port_with(clock, Scenario.DUPLICATE_RESULT). | Evaluated in test_duplicate_and_foreign_reports_are_ignored; state changes may affect later calls. | (port, sim) |
| 159 | port.submit("r", "wave_hand", "simulate") | Function or method call | Applies port.submit to 'r', 'wave_hand', 'simulate'. | Runs when test_duplicate_and_foreign_reports_are_ignored reaches the expression. | port.submit |
| 160 | sim.inject("unknown-id", clock.now + 1, BackendUpdate(S.COMPLETED, "foreign")) | Function or method call | Applies sim.inject to 'unknown-id', clock.now + 1, BackendUpdate(S.COMPLETED, 'foreign'). | Runs when test_duplicate_and_foreign_reports_are_ignored reaches the expression. | sim.inject |
| 161 | clock.advance(30) | Function or method call | Applies clock.advance to 30. | Runs when test_duplicate_and_foreign_reports_are_ignored reaches the expression. | clock.advance |
| 162 | record = port.get("r") | Assignment / annotation | Updates record from port.get('r'). | Evaluated in test_duplicate_and_foreign_reports_are_ignored; state changes may affect later calls. | record |
| 163 | assert record.state == S.COMPLETED and states(record) == [S.RUNNING, S.COMPLETED] | Assertion | Checks record.state == S.COMPLETED and states(record) == [S.RUNNING, S.COMPLETED]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 164 | assert port.ignored_reports == 2 | Assertion | Checks port.ignored_reports == 2. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | def test_unavailable_backend_refuses_before_sending(clock): | Function definition | Binds test_unavailable_backend_refuses_before_sending with arguments clock . | Defines the callable during module or class initialization; body runs on invocation. | test_unavailable_backend_refuses_before_sending |
| 168 | port, sim = port_with(clock, Scenario.UNAVAILABLE) | Assignment / annotation | Updates (port, sim) from port_with(clock, Scenario.UNAVAILABLE). | Evaluated in test_unavailable_backend_refuses_before_sending; state changes may affect later calls. | (port, sim) |
| 169 | with pytest.raises(ActionInterfaceUnavailable): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 170 | port.submit("r", "wave_hand", "simulate") | Function or method call | Applies port.submit to 'r', 'wave_hand', 'simulate'. | Runs when test_unavailable_backend_refuses_before_sending reaches the expression. | port.submit |
| 171 | assert sim.starts == [] and port.records() == [] and port.facts().simulation is False | Assertion | Checks sim.starts == [] and port.records() == [] and (port.facts().simulation is False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | # ---- identity and concurrency -------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | def test_duplicate_request_id_returns_the_same_request_without_a_second_start(clock): | Function definition | Binds test_duplicate_request_id_returns_the_same_request_without_a_second_start with arguments clock . | Defines the callable during module or class initialization; body runs on invocation. | test_duplicate_request_id_returns_the_same_request_without_a_second_start |
| 178 | port, sim = port_with(clock) | Assignment / annotation | Updates (port, sim) from port_with(clock). | Evaluated in test_duplicate_request_id_returns_the_same_request_without_a_second_start; state changes may affect later calls. | (port, sim) |
| 179 | first = port.submit("dup", "wave_hand", "simulate") | Assignment / annotation | Updates first from port.submit('dup', 'wave_hand', 'simulate'). | Evaluated in test_duplicate_request_id_returns_the_same_request_without_a_second_start; state changes may affect later calls. | first |
| 180 | again = port.submit("dup", "wave_hand", "simulate") | Assignment / annotation | Updates again from port.submit('dup', 'wave_hand', 'simulate'). | Evaluated in test_duplicate_request_id_returns_the_same_request_without_a_second_start; state changes may affect later calls. | again |
| 181 | assert again == first and sim.starts == [("dup", "wave_hand")] | Assertion | Checks again == first and sim.starts == [('dup', 'wave_hand')]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 182 | clock.advance(10) | Function or method call | Applies clock.advance to 10. | Runs when test_duplicate_request_id_returns_the_same_request_without_a_second_start reaches the expression. | clock.advance |
| 183 | assert port.submit("dup", "wave_hand", "simulate").state == S.COMPLETED  # after completion too | Assertion | Checks port.submit('dup', 'wave_hand', 'simulate').state == S.COMPLETED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 184 | assert sim.starts == [("dup", "wave_hand")] | Assertion | Checks sim.starts == [('dup', 'wave_hand')]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 | def test_same_request_id_for_another_request_is_a_conflict(clock): | Function definition | Binds test_same_request_id_for_another_request_is_a_conflict with arguments clock . | Defines the callable during module or class initialization; body runs on invocation. | test_same_request_id_for_another_request_is_a_conflict |
| 188 | port, sim = port_with(clock) | Assignment / annotation | Updates (port, sim) from port_with(clock). | Evaluated in test_same_request_id_for_another_request_is_a_conflict; state changes may affect later calls. | (port, sim) |
| 189 | port.submit("dup", "wave_hand", "simulate") | Function or method call | Applies port.submit to 'dup', 'wave_hand', 'simulate'. | Runs when test_same_request_id_for_another_request_is_a_conflict reaches the expression. | port.submit |
| 190 | for action, mode in (("handshake", "simulate"), ("wave_hand", "physical")): | Iteration | Binds (action, mode) for members of (('handshake', 'simulate'), ('wave_hand', 'physical')). | Repeats the enclosed operations in test_same_request_id_for_another_request_is_a_conflict. | Loop body |
| 191 | with pytest.raises((RequestIdConflict, PhysicalExecutionDisabled)): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 192 | port.submit("dup", action, mode) | Function or method call | Applies port.submit to 'dup', action, mode. | Runs when test_same_request_id_for_another_request_is_a_conflict reaches the expression. | port.submit |
| 193 | with pytest.raises(RequestIdConflict): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 194 | port.submit("dup", "handshake", "simulate") | Function or method call | Applies port.submit to 'dup', 'handshake', 'simulate'. | Runs when test_same_request_id_for_another_request_is_a_conflict reaches the expression. | port.submit |
| 195 | assert len(sim.starts) == 1 | Assertion | Checks len(sim.starts) == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | def test_one_action_at_a_time(clock): | Function definition | Binds test_one_action_at_a_time with arguments clock . | Defines the callable during module or class initialization; body runs on invocation. | test_one_action_at_a_time |
| 199 | port, sim = port_with(clock) | Assignment / annotation | Updates (port, sim) from port_with(clock). | Evaluated in test_one_action_at_a_time; state changes may affect later calls. | (port, sim) |
| 200 | port.submit("a", "dance_charleston", "simulate") | Function or method call | Applies port.submit to 'a', 'dance_charleston', 'simulate'. | Runs when test_one_action_at_a_time reaches the expression. | port.submit |
| 201 | with pytest.raises(ActionBusy) as busy: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 202 | port.submit("b", "wave_hand", "simulate") | Function or method call | Applies port.submit to 'b', 'wave_hand', 'simulate'. | Runs when test_one_action_at_a_time reaches the expression. | port.submit |
| 203 | assert busy.value.active_request_id == "a" and len(sim.starts) == 1 | Assertion | Checks busy.value.active_request_id == 'a' and len(sim.starts) == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 204 | clock.advance(APPROVED["dance_charleston"].simulated_duration_s + 0.1) | Function or method call | Applies clock.advance to APPROVED['dance_charleston'].simulated_duration_s + 0.1. | Runs when test_one_action_at_a_time reaches the expression. | clock.advance |
| 205 | assert port.submit("b", "wave_hand", "simulate").state == S.RUNNING | Assertion | Checks port.submit('b', 'wave_hand', 'simulate').state == S.RUNNING. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | def test_cancel_is_not_supported(clock): | Function definition | Binds test_cancel_is_not_supported with arguments clock . | Defines the callable during module or class initialization; body runs on invocation. | test_cancel_is_not_supported |
| 209 | port, _ = port_with(clock) | Assignment / annotation | Updates (port, _) from port_with(clock). | Evaluated in test_cancel_is_not_supported; state changes may affect later calls. | (port, _) |
| 210 | port.submit("a", "wave_hand", "simulate") | Function or method call | Applies port.submit to 'a', 'wave_hand', 'simulate'. | Runs when test_cancel_is_not_supported reaches the expression. | port.submit |
| 211 | with pytest.raises(CancelNotSupported): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 212 | port.cancel("a") | Function or method call | Applies port.cancel to 'a'. | Runs when test_cancel_is_not_supported reaches the expression. | port.cancel |
| 213 | assert port.get("a").state == S.RUNNING  # untouched | Assertion | Checks port.get('a').state == S.RUNNING. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | def test_metadata_reads_never_reach_a_backend(clock): | Function definition | Binds test_metadata_reads_never_reach_a_backend with arguments clock . | Defines the callable during module or class initialization; body runs on invocation. | test_metadata_reads_never_reach_a_backend |
| 217 | class Exploding(MockActionBackend): | Class definition | Binds Exploding with bases MockActionBackend. | Class body is evaluated when the definition is reached. | Exploding |
| 218 | def start(self, *a, **k): | Function definition | Binds start with arguments self, *a, **k . | Defines the callable during module or class initialization; body runs on invocation. | start |
| 219 | raise AssertionError("metadata read started an action") | Exception | Raises AssertionError('metadata read started an action'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 221 | def no_call(*a): | Function definition | Binds no_call with arguments *a . | Defines the callable during module or class initialization; body runs on invocation. | no_call |
| 222 | raise AssertionError("metadata read called the robot") | Exception | Raises AssertionError('metadata read called the robot'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | port = BoosterActionPort(simulation=Exploding(), hardware=RosRpcActionBackend(no_call), clock=clock) | Assignment / annotation | Updates port from BoosterActionPort(simulation=Exploding(), hardware=RosRpcActionBackend(no_call), clock=clock). | Evaluated in test_metadata_reads_never_reach_a_backend; state changes may affect later calls. | port |
| 225 | port.facts(), port.approved(), port.spec("wave_hand"), port.records(), port.active(), port.get("x") | Function or method call | Applies port.facts to the configured arguments. | Runs when test_metadata_reads_never_reach_a_backend reaches the expression. | port.facts |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | def test_a_time_jump_never_lets_a_late_result_beat_the_deadline(clock): | Function definition | Binds test_a_time_jump_never_lets_a_late_result_beat_the_deadline with arguments clock . | Defines the callable during module or class initialization; body runs on invocation. | test_a_time_jump_never_lets_a_late_result_beat_the_deadline |
| 229 | port, _ = port_with(clock, Scenario.LATE_RESULT) | Assignment / annotation | Updates (port, _) from port_with(clock, Scenario.LATE_RESULT). | Evaluated in test_a_time_jump_never_lets_a_late_result_beat_the_deadline; state changes may affect later calls. | (port, _) |
| 230 | port.submit("r", "head_center", "simulate") | Function or method call | Applies port.submit to 'r', 'head_center', 'simulate'. | Runs when test_a_time_jump_never_lets_a_late_result_beat_the_deadline reaches the expression. | port.submit |
| 231 | clock.advance(APPROVED["head_center"].timeout_s + 5.0)  # one jump past the deadline and the late report | Function or method call | Applies clock.advance to APPROVED['head_center'].timeout_s + 5.0. | Runs when test_a_time_jump_never_lets_a_late_result_beat_the_deadline reaches the expression. | clock.advance |
| 232 | record = port.get("r") | Assignment / annotation | Updates record from port.get('r'). | Evaluated in test_a_time_jump_never_lets_a_late_result_beat_the_deadline; state changes may affect later calls. | record |
| 233 | assert record.state == S.TIMED_OUT and port.ignored_reports == 1 | Assertion | Checks record.state == S.TIMED_OUT and port.ignored_reports == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 234 | assert record.finished_at == record.started_at + APPROVED["head_center"].timeout_s  # timed out at its deadline | Assertion | Checks record.finished_at == record.started_at + APPROVED['head_center'].timeout_s. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 237 | def test_a_report_before_the_deadline_wins_even_in_one_jump(clock): | Function definition | Binds test_a_report_before_the_deadline_wins_even_in_one_jump with arguments clock . | Defines the callable during module or class initialization; body runs on invocation. | test_a_report_before_the_deadline_wins_even_in_one_jump |
| 238 | port, _ = port_with(clock) | Assignment / annotation | Updates (port, _) from port_with(clock). | Evaluated in test_a_report_before_the_deadline_wins_even_in_one_jump; state changes may affect later calls. | (port, _) |
| 239 | port.submit("r", "head_center", "simulate") | Function or method call | Applies port.submit to 'r', 'head_center', 'simulate'. | Runs when test_a_report_before_the_deadline_wins_even_in_one_jump reaches the expression. | port.submit |
| 240 | clock.advance(APPROVED["head_center"].timeout_s + 5.0) | Function or method call | Applies clock.advance to APPROVED['head_center'].timeout_s + 5.0. | Runs when test_a_report_before_the_deadline_wins_even_in_one_jump reaches the expression. | clock.advance |
| 241 | record = port.get("r") | Assignment / annotation | Updates record from port.get('r'). | Evaluated in test_a_report_before_the_deadline_wins_even_in_one_jump; state changes may affect later calls. | record |
| 242 | assert record.state == S.COMPLETED and record.finished_at == record.started_at + APPROVED["head_center"].simulated_duration_s | Assertion | Checks record.state == S.COMPLETED and record.finished_at == record.started_at + APPROVED['head_center'].simulated_duration_s. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-955217f97a0a10"></a>

#### 10.958 Booster_T2/python/tests/test_rpc_backend.py

- Package and format — · python · test/development. 107 lines.
- Role The hardware backend with injected transports: no ROS, no robot..
- Entry Python import / console entry point if registered.
- References [Booster_T2/python/booster_t2_actions/rpc_backend.py](#f-7157800e38d463).
- Referenced by No incoming static filename match.
- Definitions test_rpc_status_maps_to_a_truthful_state L17, test_sends_the_approved_api_id_and_body_only L23, test_unconfigured_or_unreachable_service_sends_nothing L32, test_no_response_is_unconfirmed_not_failed L43, FakeSrv L50, FakeFuture L56, FakeClient L71, FakeNode L84, test_rclpy_transport_contract_with_fakes L93, down L36, silent L44, Request L51, __init__ L57, done L61, result L64, cancel L67, __init__ L72, wait_for_service L75, call_async L78, __init__ L85, create_client L88, __init__ L52.

**Original source with line numbers**

```python
    1  """The hardware backend with injected transports: no ROS, no robot."""
    2  
    3  from __future__ import annotations
    4  
    5  import pytest
    6  
    7  from booster_t2_actions import APPROVED, ActionState, BackendUnavailable, RosRpcActionBackend
    8  from booster_t2_actions.rpc_backend import RpcNoResponse, RpcServiceUnavailable, rclpy_rpc_call, status_update
    9  
   10  S = ActionState
   11  
   12  
   13  @pytest.mark.parametrize("status,state", [
   14      (0, S.ACKNOWLEDGED), (100, S.UNCONFIRMED), (400, S.REJECTED), (409, S.REJECTED), (429, S.REJECTED),
   15      (501, S.REJECTED), (502, S.REJECTED), (500, S.FAILED), (-1, S.FAILED), (777, S.FAILED),
   16  ])
   17  def test_rpc_status_maps_to_a_truthful_state(status, state):
   18      update = status_update(status, "Wave Hand")
   19      assert update.state == state and update.code == status
   20      assert update.state != S.COMPLETED  # an RPC status never means the motion finished
   21  
   22  
   23  def test_sends_the_approved_api_id_and_body_only():
   24      sent = []
   25      backend = RosRpcActionBackend(lambda api, body, timeout: sent.append((api, body, timeout)) or (0, ""))
   26      backend.start("r", APPROVED["get_up_walking"], 0.0)
   27      backend.start("r2", APPROVED["lie_down"], 0.0)
   28      assert sent == [(2025, '{"mode":2,"version":0}', 1.0), (2007, "", 1.0)]
   29      assert backend.drain(99.0) == []
   30  
   31  
   32  def test_unconfigured_or_unreachable_service_sends_nothing():
   33      with pytest.raises(BackendUnavailable):
   34          RosRpcActionBackend(None).start("r", APPROVED["wave_hand"], 0.0)
   35  
   36      def down(*a):
   37          raise RpcServiceUnavailable("service down")
   38  
   39      with pytest.raises(BackendUnavailable):
   40          RosRpcActionBackend(down).start("r", APPROVED["wave_hand"], 0.0)
   41  
   42  
   43  def test_no_response_is_unconfirmed_not_failed():
   44      def silent(*a):
   45          raise RpcNoResponse("no response")
   46  
   47      assert RosRpcActionBackend(silent).start("r", APPROVED["wave_hand"], 0.0).state == S.UNCONFIRMED
   48  
   49  
   50  class FakeSrv:
   51      class Request:
   52          def __init__(self):
   53              self.msg = type("Msg", (), {"api_id": 0, "body": ""})()
   54  
   55  
   56  class FakeFuture:
   57      def __init__(self, result=None):
   58          self._result = result
   59          self.cancelled = False
   60  
   61      def done(self):
   62          return self._result is not None
   63  
   64      def result(self):
   65          return self._result
   66  
   67      def cancel(self):
   68          self.cancelled = True
   69  
   70  
   71  class FakeClient:
   72      def __init__(self, ready=True, response=None):
   73          self.ready, self.response, self.requests = ready, response, []
   74  
   75      def wait_for_service(self, timeout_sec):
   76          return self.ready
   77  
   78      def call_async(self, request):
   79          self.requests.append((request.msg.api_id, request.msg.body))
   80          self.future = FakeFuture(self.response)
   81          return self.future
   82  
   83  
   84  class FakeNode:
   85      def __init__(self, client):
   86          self.client, self.created = client, []
   87  
   88      def create_client(self, srv, name):
   89          self.created.append((srv, name))
   90          return self.client
   91  
   92  
   93  def test_rclpy_transport_contract_with_fakes():
   94      response = type("Resp", (), {"msg": type("M", (), {"status": 502, "body": "{}"})()})()
   95      node = FakeNode(FakeClient(response=response))
   96      call = rclpy_rpc_call(node, "/booster/rpc", srv_type=FakeSrv)
   97      assert call(2005, '{"x":1}', 0.1) == (502, "{}")
   98      assert node.created == [(FakeSrv, "/booster/rpc")] and node.client.requests == [(2005, '{"x":1}')]
   99  
  100      with pytest.raises(RpcServiceUnavailable):
  101          rclpy_rpc_call(FakeNode(FakeClient(ready=False)), "/booster/rpc", srv_type=FakeSrv)(2005, "", 0.1)
  102      silent = FakeNode(FakeClient(response=None))
  103      with pytest.raises(RpcNoResponse):
  104          rclpy_rpc_call(silent, "/booster/rpc", srv_type=FakeSrv)(2005, "", 0.02)
  105      assert silent.client.future.cancelled
  106      with pytest.raises(ValueError):
  107          rclpy_rpc_call(node, "", srv_type=FakeSrv)  # never guessed
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """The hardware backend with injected transports: no ROS, no robot.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | from booster_t2_actions import APPROVED, ActionState, BackendUnavailable, RosRpcActionBackend | Python import | from booster_t2_actions import APPROVED, ActionState, BackendUnavailable, RosRpcActionBackend | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from booster_t2_actions.rpc_backend import RpcNoResponse, RpcServiceUnavailable, rclpy_rpc_call, status_update | Python import | from booster_t2_actions.rpc_backend import RpcNoResponse, RpcServiceUnavailable, rclpy_rpc_call, status_update | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | S = ActionState | Assignment / annotation | Updates S from ActionState. | Evaluated in module / file scope; state changes may affect later calls. | S |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | @pytest.mark.parametrize("status,state", [ | Function or method call | Applies pytest.mark.parametrize to 'status,state', [(0, S.ACKNOWLEDGED), (100, S.UNCONFIRMED), (400, S.REJECTED), (409, S.REJECTED), (429, S.REJECTED), (501, S.REJECTED), (502, S.…. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 14 | (0, S.ACKNOWLEDGED), (100, S.UNCONFIRMED), (400, S.REJECTED), (409, S.REJECTED), (429, S.REJECTED), | Statement / continuation | Contributes (0, S.ACKNOWLEDGED), (100, S.UNCONFIRMED), (400, S.REJECTED), (409, S.REJECTED), (429, S.REJECTED), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | (501, S.REJECTED), (502, S.REJECTED), (500, S.FAILED), (-1, S.FAILED), (777, S.FAILED), | Statement / continuation | Contributes (501, S.REJECTED), (502, S.REJECTED), (500, S.FAILED), (-1, S.FAILED), (777, S.FAILED), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | def test_rpc_status_maps_to_a_truthful_state(status, state): | Function definition | Binds test_rpc_status_maps_to_a_truthful_state with arguments status, state . | Defines the callable during module or class initialization; body runs on invocation. | test_rpc_status_maps_to_a_truthful_state |
| 18 | update = status_update(status, "Wave Hand") | Assignment / annotation | Updates update from status_update(status, 'Wave Hand'). | Evaluated in test_rpc_status_maps_to_a_truthful_state; state changes may affect later calls. | update |
| 19 | assert update.state == state and update.code == status | Assertion | Checks update.state == state and update.code == status. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 20 | assert update.state != S.COMPLETED  # an RPC status never means the motion finished | Assertion | Checks update.state != S.COMPLETED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | def test_sends_the_approved_api_id_and_body_only(): | Function definition | Binds test_sends_the_approved_api_id_and_body_only with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_sends_the_approved_api_id_and_body_only |
| 24 | sent = [] | Assignment / annotation | Updates sent from []. | Evaluated in test_sends_the_approved_api_id_and_body_only; state changes may affect later calls. | sent |
| 25 | backend = RosRpcActionBackend(lambda api, body, timeout: sent.append((api, body, timeout)) or (0, "")) | Assignment / annotation | Updates backend from RosRpcActionBackend(lambda api, body, timeout: sent.append((api, body, timeout)) or (0, '')). | Evaluated in test_sends_the_approved_api_id_and_body_only; state changes may affect later calls. | backend |
| 26 | backend.start("r", APPROVED["get_up_walking"], 0.0) | Function or method call | Applies backend.start to 'r', APPROVED['get_up_walking'], 0.0. | Runs when test_sends_the_approved_api_id_and_body_only reaches the expression. | backend.start |
| 27 | backend.start("r2", APPROVED["lie_down"], 0.0) | Function or method call | Applies backend.start to 'r2', APPROVED['lie_down'], 0.0. | Runs when test_sends_the_approved_api_id_and_body_only reaches the expression. | backend.start |
| 28 | assert sent == [(2025, '{"mode":2,"version":0}', 1.0), (2007, "", 1.0)] | Assertion | Checks sent == [(2025, '{"mode":2,"version":0}', 1.0), (2007, '', 1.0)]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 29 | assert backend.drain(99.0) == [] | Assertion | Checks backend.drain(99.0) == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | def test_unconfigured_or_unreachable_service_sends_nothing(): | Function definition | Binds test_unconfigured_or_unreachable_service_sends_nothing with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unconfigured_or_unreachable_service_sends_nothing |
| 33 | with pytest.raises(BackendUnavailable): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 34 | RosRpcActionBackend(None).start("r", APPROVED["wave_hand"], 0.0) | Function or method call | Applies RosRpcActionBackend(None).start to 'r', APPROVED['wave_hand'], 0.0. | Runs when test_unconfigured_or_unreachable_service_sends_nothing reaches the expression. | RosRpcActionBackend(None).start |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | def down(*a): | Function definition | Binds down with arguments *a . | Defines the callable during module or class initialization; body runs on invocation. | down |
| 37 | raise RpcServiceUnavailable("service down") | Exception | Raises RpcServiceUnavailable('service down'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | with pytest.raises(BackendUnavailable): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 40 | RosRpcActionBackend(down).start("r", APPROVED["wave_hand"], 0.0) | Function or method call | Applies RosRpcActionBackend(down).start to 'r', APPROVED['wave_hand'], 0.0. | Runs when test_unconfigured_or_unreachable_service_sends_nothing reaches the expression. | RosRpcActionBackend(down).start |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | def test_no_response_is_unconfirmed_not_failed(): | Function definition | Binds test_no_response_is_unconfirmed_not_failed with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_no_response_is_unconfirmed_not_failed |
| 44 | def silent(*a): | Function definition | Binds silent with arguments *a . | Defines the callable during module or class initialization; body runs on invocation. | silent |
| 45 | raise RpcNoResponse("no response") | Exception | Raises RpcNoResponse('no response'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | assert RosRpcActionBackend(silent).start("r", APPROVED["wave_hand"], 0.0).state == S.UNCONFIRMED | Assertion | Checks RosRpcActionBackend(silent).start('r', APPROVED['wave_hand'], 0.0).state == S.UNCONFIRMED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | class FakeSrv: | Class definition | Binds FakeSrv with bases object. | Class body is evaluated when the definition is reached. | FakeSrv |
| 51 | class Request: | Class definition | Binds Request with bases object. | Class body is evaluated when the definition is reached. | Request |
| 52 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 53 | self.msg = type("Msg", (), {"api_id": 0, "body": ""})() | Assignment / annotation | Updates self.msg from type('Msg', (), {'api_id': 0, 'body': ''})(). | Evaluated in FakeSrv.Request.__init__; state changes may affect later calls. | self.msg |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | class FakeFuture: | Class definition | Binds FakeFuture with bases object. | Class body is evaluated when the definition is reached. | FakeFuture |
| 57 | def __init__(self, result=None): | Function definition | Binds __init__ with arguments self, result=None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 58 | self._result = result | Assignment / annotation | Updates self._result from result. | Evaluated in FakeFuture.__init__; state changes may affect later calls. | self._result |
| 59 | self.cancelled = False | Assignment / annotation | Updates self.cancelled from False. | Evaluated in FakeFuture.__init__; state changes may affect later calls. | self.cancelled |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | def done(self): | Function definition | Binds done with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | done |
| 62 | return self._result is not None | Return | Exits with self._result is not None. | Control and any result return to the caller. | Caller |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def result(self): | Function definition | Binds result with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | result |
| 65 | return self._result | Return | Exits with self._result. | Control and any result return to the caller. | Caller |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | def cancel(self): | Function definition | Binds cancel with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | cancel |
| 68 | self.cancelled = True | Assignment / annotation | Updates self.cancelled from True. | Evaluated in FakeFuture.cancel; state changes may affect later calls. | self.cancelled |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | class FakeClient: | Class definition | Binds FakeClient with bases object. | Class body is evaluated when the definition is reached. | FakeClient |
| 72 | def __init__(self, ready=True, response=None): | Function definition | Binds __init__ with arguments self, ready=True, response=None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 73 | self.ready, self.response, self.requests = ready, response, [] | Assignment / annotation | Updates (self.ready, self.response, self.requests) from (ready, response, []). | Evaluated in FakeClient.__init__; state changes may affect later calls. | (self.ready, self.response, self.requests) |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | def wait_for_service(self, timeout_sec): | Function definition | Binds wait_for_service with arguments self, timeout_sec . | Defines the callable during module or class initialization; body runs on invocation. | wait_for_service |
| 76 | return self.ready | Return | Exits with self.ready. | Control and any result return to the caller. | Caller |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | def call_async(self, request): | Function definition | Binds call_async with arguments self, request . | Defines the callable during module or class initialization; body runs on invocation. | call_async |
| 79 | self.requests.append((request.msg.api_id, request.msg.body)) | Function or method call | Applies self.requests.append to (request.msg.api_id, request.msg.body). | Runs when FakeClient.call_async reaches the expression. | self.requests.append |
| 80 | self.future = FakeFuture(self.response) | Assignment / annotation | Updates self.future from FakeFuture(self.response). | Evaluated in FakeClient.call_async; state changes may affect later calls. | self.future |
| 81 | return self.future | Return | Exits with self.future. | Control and any result return to the caller. | Caller |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | class FakeNode: | Class definition | Binds FakeNode with bases object. | Class body is evaluated when the definition is reached. | FakeNode |
| 85 | def __init__(self, client): | Function definition | Binds __init__ with arguments self, client . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 86 | self.client, self.created = client, [] | Assignment / annotation | Updates (self.client, self.created) from (client, []). | Evaluated in FakeNode.__init__; state changes may affect later calls. | (self.client, self.created) |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | def create_client(self, srv, name): | Function definition | Binds create_client with arguments self, srv, name . | Defines the callable during module or class initialization; body runs on invocation. | create_client |
| 89 | self.created.append((srv, name)) | Function or method call | Applies self.created.append to (srv, name). | Runs when FakeNode.create_client reaches the expression. | self.created.append |
| 90 | return self.client | Return | Exits with self.client. | Control and any result return to the caller. | Caller |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | def test_rclpy_transport_contract_with_fakes(): | Function definition | Binds test_rclpy_transport_contract_with_fakes with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_rclpy_transport_contract_with_fakes |
| 94 | response = type("Resp", (), {"msg": type("M", (), {"status": 502, "body": "{}"})()})() | Assignment / annotation | Updates response from type('Resp', (), {'msg': type('M', (), {'status': 502, 'body': '{}'})()})(). | Evaluated in test_rclpy_transport_contract_with_fakes; state changes may affect later calls. | response |
| 95 | node = FakeNode(FakeClient(response=response)) | Assignment / annotation | Updates node from FakeNode(FakeClient(response=response)). | Evaluated in test_rclpy_transport_contract_with_fakes; state changes may affect later calls. | node |
| 96 | call = rclpy_rpc_call(node, "/booster/rpc", srv_type=FakeSrv) | Assignment / annotation | Updates call from rclpy_rpc_call(node, '/booster/rpc', srv_type=FakeSrv). | Evaluated in test_rclpy_transport_contract_with_fakes; state changes may affect later calls. | call |
| 97 | assert call(2005, '{"x":1}', 0.1) == (502, "{}") | Assertion | Checks call(2005, '{"x":1}', 0.1) == (502, '{}'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 98 | assert node.created == [(FakeSrv, "/booster/rpc")] and node.client.requests == [(2005, '{"x":1}')] | Assertion | Checks node.created == [(FakeSrv, '/booster/rpc')] and node.client.requests == [(2005, '{"x":1}')]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | with pytest.raises(RpcServiceUnavailable): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 101 | rclpy_rpc_call(FakeNode(FakeClient(ready=False)), "/booster/rpc", srv_type=FakeSrv)(2005, "", 0.1) | Function or method call | Applies rclpy_rpc_call(FakeNode(FakeClient(ready=False)), '/booster/rpc', srv_type=FakeSrv) to 2005, '', 0.1. | Runs when test_rclpy_transport_contract_with_fakes reaches the expression. | rclpy_rpc_call(FakeNode(FakeClient(ready=False)), '/booster/rpc', srv_type=FakeSrv) |
| 102 | silent = FakeNode(FakeClient(response=None)) | Assignment / annotation | Updates silent from FakeNode(FakeClient(response=None)). | Evaluated in test_rclpy_transport_contract_with_fakes; state changes may affect later calls. | silent |
| 103 | with pytest.raises(RpcNoResponse): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 104 | rclpy_rpc_call(silent, "/booster/rpc", srv_type=FakeSrv)(2005, "", 0.02) | Function or method call | Applies rclpy_rpc_call(silent, '/booster/rpc', srv_type=FakeSrv) to 2005, '', 0.02. | Runs when test_rclpy_transport_contract_with_fakes reaches the expression. | rclpy_rpc_call(silent, '/booster/rpc', srv_type=FakeSrv) |
| 105 | assert silent.client.future.cancelled | Assertion | Checks silent.client.future.cancelled. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 106 | with pytest.raises(ValueError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 107 | rclpy_rpc_call(node, "", srv_type=FakeSrv)  # never guessed | Function or method call | Applies rclpy_rpc_call to node, ''. | Runs when test_rclpy_transport_contract_with_fakes reaches the expression. | rclpy_rpc_call |

<a id="f-2021e1e0364539"></a>

#### 10.959 Booster_T2/python/tests/test_sdk_contract.py

- Package and format — · python · test/development. 94 lines.
- Role The allowlist against the vendored Booster SDK headers and ROS 2 interface (no build, no robot)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/python/booster_t2_actions/catalog.py](part_076.md#f-a59af477ce8769), [Booster_T2/ros2_ws/src/booster_ros2_interface/msg/BoosterApiReqMsg.msg](part_001.md#f-8d2fcf11be7d9a), [Booster_T2/ros2_ws/src/booster_ros2_interface/msg/BoosterApiRespMsg.msg](part_001.md#f-938ab7ed8aaad0), [Booster_T2/ros2_ws/src/booster_ros2_interface/srv/RpcService.srv](part_001.md#f-b4569e7927d16f), [Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/catalog.py](part_013.md#f-0e1886ac927b62), [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/action_payloads.hpp](part_013.md#f-66a3cb02d1e10a).
- Referenced by No incoming static filename match.
- Definitions enum_values L30, to_json_keys L35, test_api_ids_match_the_sdk L48, test_every_approved_api_is_a_b1_loco_client_method L54, test_bodies_match_the_sdk_parameter_serialization L59, test_enum_values_match_the_sdk L67, test_rpc_status_codes_match_the_sdk L77, test_rpc_service_shape_matches_the_transport L82, test_ros_bridge_payloads_match_every_approved_action L90.

**Original source with line numbers**

```python
    1  """The allowlist against the vendored Booster SDK headers and ROS 2 interface (no build, no robot)."""
    2  
    3  from __future__ import annotations
    4  
    5  import re
    6  
    7  from booster_t2_actions.catalog import (
    8      APPROVED,
    9      GET_UP_V1,
   10      HAND_ACTION_OPEN,
   11      HAND_INDEX_RIGHT,
   12      LOCO_API_IDS,
   13      ROBOT_MODE,
   14      RPC_STATUS,
   15      WHOLE_BODY_DANCE,
   16  )
   17  from pathlib import Path
   18  
   19  REPO = Path(__file__).resolve().parents[2]
   20  
   21  SDK = REPO / "sdk" / "booster_robotics_sdk" / "include" / "booster" / "robot"
   22  LOCO_API = (SDK / "b1" / "b1_loco_api.hpp").read_text()
   23  LOCO_CLIENT = (SDK / "b1" / "b1_loco_client.hpp").read_text()
   24  API_CONST = (SDK / "b1" / "b1_api_const.hpp").read_text()
   25  SHARED = (SDK / "common" / "robot_shared.hpp").read_text()
   26  ERRORS = (SDK / "rpc" / "error.hpp").read_text()
   27  IFACE = REPO / "ros2_ws" / "src" / "booster_ros2_interface"
   28  
   29  
   30  def enum_values(text: str, name: str) -> dict[str, int]:
   31      body = re.search(r"enum (?:class )?" + name + r"\b[^{]*\{(.*?)\};", text, re.S).group(1)
   32      return {k: int(v) for k, v in re.findall(r"(k\w+)\s*=\s*(-?\d+)", body)}
   33  
   34  
   35  def to_json_keys(cls: str) -> set[str]:
   36      block = re.search(r"class " + cls + r"\b.*?nlohmann::json ToJson\(\) const \{(.*?)return json;", LOCO_API, re.S).group(1)
   37      return set(re.findall(r'json\["(\w+)"\]', block))
   38  
   39  
   40  PARAMETER = {
   41      "ChangeMode": "ChangeModeParameter", "GetUp": "GetUpParameter", "GetUpWithMode": "GetUpWithModeParameter",
   42      "WaveHand": "WaveHandParameter", "Handshake": "HandshakeParameter", "HandOnChestGreeting": "HandOnChestGreetingParameter",
   43      "WholeBodyDance": "WholeBodyDanceParameter", "RotateHead": "RotateHeadParameter",
   44      "ControlGripper": "ControlGripperParameter", "ControlDexterousHand": "ControlDexterousHandParameter",
   45  }
   46  
   47  
   48  def test_api_ids_match_the_sdk():
   49      sdk_ids = enum_values(LOCO_API, "LocoApiId")
   50      for api, number in LOCO_API_IDS.items():
   51          assert sdk_ids[f"k{api}"] == number, api
   52  
   53  
   54  def test_every_approved_api_is_a_b1_loco_client_method():
   55      for spec in APPROVED.values():
   56          assert re.search(r"int32_t\s+" + spec.api + r"\(", LOCO_CLIENT), spec.api
   57  
   58  
   59  def test_bodies_match_the_sdk_parameter_serialization():
   60      for spec in APPROVED.values():
   61          if spec.api in ("LieDown", "GetTrainedTrajStatus"):
   62              assert dict(spec.body) == {}  # LieDown() takes no parameter
   63              continue
   64          assert set(spec.body) == to_json_keys(PARAMETER[spec.api]), spec.action_id
   65  
   66  
   67  def test_enum_values_match_the_sdk():
   68      modes = enum_values(SHARED, "RobotMode")
   69      assert {k: modes[k] for k in ROBOT_MODE} == dict(ROBOT_MODE)
   70      assert enum_values(API_CONST, "HandIndex")["kRightHand"] == HAND_INDEX_RIGHT
   71      assert enum_values(API_CONST, "HandAction")["kHandOpen"] == HAND_ACTION_OPEN
   72      assert enum_values(LOCO_API, "GetUpVersion")["kV1"] == GET_UP_V1
   73      dances = enum_values(LOCO_API, "WholeBodyDanceId")
   74      assert {k: dances[k] for k in WHOLE_BODY_DANCE} == dict(WHOLE_BODY_DANCE)
   75  
   76  
   77  def test_rpc_status_codes_match_the_sdk():
   78      codes = {int(v) for v in re.findall(r"kRpcStatusCode\w+\s*=\s*(-?\d+);", ERRORS)}
   79      assert codes == set(RPC_STATUS)
   80  
   81  
   82  def test_rpc_service_shape_matches_the_transport():
   83      srv = (IFACE / "srv" / "RpcService.srv").read_text().split("---")
   84      assert srv[0].split() == ["booster_interface/BoosterApiReqMsg", "msg"]
   85      assert srv[1].split() == ["booster_interface/BoosterApiRespMsg", "msg"]
   86      assert (IFACE / "msg" / "BoosterApiReqMsg.msg").read_text().split() == ["int64", "api_id", "string", "body"]
   87      assert (IFACE / "msg" / "BoosterApiRespMsg.msg").read_text().split() == ["int64", "status", "string", "body"]
   88  
   89  
   90  def test_ros_bridge_payloads_match_every_approved_action():
   91      import json
   92      header = (REPO / "ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/action_payloads.hpp").read_text()
   93      entries = json.loads(header.split('R"CATALOG(', 1)[1].split(')CATALOG"', 1)[0])
   94      assert entries == [{"api_id": s.api_id, "body": dict(s.body)} for s in APPROVED.values()]
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """The allowlist against the vendored Booster SDK headers and ROS 2 interface (no build, no robot).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import re | Python import | import re | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | from booster_t2_actions.catalog import ( | Python import | from booster_t2_actions.catalog import APPROVED, GET_UP_V1, HAND_ACTION_OPEN, HAND_INDEX_RIGHT, LOCO_API_IDS, ROBOT_MODE, RPC_STATUS, WHOLE_BODY_DANCE | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | APPROVED, | Statement / continuation | Contributes APPROVED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | GET_UP_V1, | Statement / continuation | Contributes GET_UP_V1, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | HAND_ACTION_OPEN, | Statement / continuation | Contributes HAND_ACTION_OPEN, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | HAND_INDEX_RIGHT, | Statement / continuation | Contributes HAND_INDEX_RIGHT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | LOCO_API_IDS, | Statement / continuation | Contributes LOCO_API_IDS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | ROBOT_MODE, | Statement / continuation | Contributes ROBOT_MODE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | RPC_STATUS, | Statement / continuation | Contributes RPC_STATUS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | WHOLE_BODY_DANCE, | Statement / continuation | Contributes WHOLE_BODY_DANCE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | REPO = Path(__file__).resolve().parents[2] | Assignment / annotation | Updates REPO from Path(__file__).resolve().parents[2]. | Evaluated in module / file scope; state changes may affect later calls. | REPO |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | SDK = REPO / "sdk" / "booster_robotics_sdk" / "include" / "booster" / "robot" | Assignment / annotation | Updates SDK from REPO / 'sdk' / 'booster_robotics_sdk' / 'include' / 'booster' / 'robot'. | Evaluated in module / file scope; state changes may affect later calls. | SDK |
| 22 | LOCO_API = (SDK / "b1" / "b1_loco_api.hpp").read_text() | API call | Invokes (SDK / 'b1' / 'b1_loco_api.hpp').read_text with the resolved arguments. | (SDK / 'b1' / 'b1_loco_api.hpp').read_text. Runs in module / file scope. | (SDK / 'b1' / 'b1_loco_api.hpp').read_text |
| 23 | LOCO_CLIENT = (SDK / "b1" / "b1_loco_client.hpp").read_text() | API call | Invokes (SDK / 'b1' / 'b1_loco_client.hpp').read_text with the resolved arguments. | (SDK / 'b1' / 'b1_loco_client.hpp').read_text. Runs in module / file scope. | (SDK / 'b1' / 'b1_loco_client.hpp').read_text |
| 24 | API_CONST = (SDK / "b1" / "b1_api_const.hpp").read_text() | API call | Invokes (SDK / 'b1' / 'b1_api_const.hpp').read_text with the resolved arguments. | (SDK / 'b1' / 'b1_api_const.hpp').read_text. Runs in module / file scope. | (SDK / 'b1' / 'b1_api_const.hpp').read_text |
| 25 | SHARED = (SDK / "common" / "robot_shared.hpp").read_text() | API call | Invokes (SDK / 'common' / 'robot_shared.hpp').read_text with the resolved arguments. | (SDK / 'common' / 'robot_shared.hpp').read_text. Runs in module / file scope. | (SDK / 'common' / 'robot_shared.hpp').read_text |
| 26 | ERRORS = (SDK / "rpc" / "error.hpp").read_text() | API call | Invokes (SDK / 'rpc' / 'error.hpp').read_text with the resolved arguments. | (SDK / 'rpc' / 'error.hpp').read_text. Runs in module / file scope. | (SDK / 'rpc' / 'error.hpp').read_text |
| 27 | IFACE = REPO / "ros2_ws" / "src" / "booster_ros2_interface" | Assignment / annotation | Updates IFACE from REPO / 'ros2_ws' / 'src' / 'booster_ros2_interface'. | Evaluated in module / file scope; state changes may affect later calls. | IFACE |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | def enum_values(text: str, name: str) -&gt; dict[str, int]: | Function definition | Binds enum_values with arguments text: str, name: str . | Defines the callable during module or class initialization; body runs on invocation. | enum_values |
| 31 | body = re.search(r"enum (?:class )?" + name + r"\\b[^{]*\\{(.*?)\\};", text, re.S).group(1) | Assignment / annotation | Updates body from re.search('enum (?:class )?' + name + '\\\\b[^{]*\\\\{(.*?)\\\\};', text, re.S).group(1). | Evaluated in enum_values; state changes may affect later calls. | body |
| 32 | return {k: int(v) for k, v in re.findall(r"(k\\w+)\\s*=\\s*(-?\\d+)", body)} | Return | Exits with {k: int(v) for k, v in re.findall('(k\\\\w+)\\\\s*=\\\\s*(-?\\\\d+)', body)}. | Control and any result return to the caller. | Caller |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | def to_json_keys(cls: str) -&gt; set[str]: | Function definition | Binds to_json_keys with arguments cls: str . | Defines the callable during module or class initialization; body runs on invocation. | to_json_keys |
| 36 | block = re.search(r"class " + cls + r"\\b.*?nlohmann::json ToJson\\(\\) const \\{(.*?)return json;", LOCO_API, re.S).group(1) | Assignment / annotation | Updates block from re.search('class ' + cls + '\\\\b.*?nlohmann::json ToJson\\\\(\\\\) const \\\\{(.*?)return json;', LOCO_API, re.S).group(1). | Evaluated in to_json_keys; state changes may affect later calls. | block |
| 37 | return set(re.findall(r'json\\["(\\w+)"\\]', block)) | Return | Exits with set(re.findall('json\\\\["(\\\\w+)"\\\\]', block)). | Control and any result return to the caller. | Caller |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | PARAMETER = { | Assignment / annotation | Updates PARAMETER from {'ChangeMode': 'ChangeModeParameter', 'GetUp': 'GetUpParameter', 'GetUpWithMode': 'GetUpWithModeParameter', 'WaveHand': 'WaveHandParameter', 'Handshake': 'Hand…. | Evaluated in module / file scope; state changes may affect later calls. | PARAMETER |
| 41 | "ChangeMode": "ChangeModeParameter", "GetUp": "GetUpParameter", "GetUpWithMode": "GetUpWithModeParameter", | Statement / continuation | Contributes "ChangeMode": "ChangeModeParameter", "GetUp": "GetUpParameter", "GetUpWithMode": "GetUpWithModeParameter", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | "WaveHand": "WaveHandParameter", "Handshake": "HandshakeParameter", "HandOnChestGreeting": "HandOnChestGreetingParameter", | Statement / continuation | Contributes "WaveHand": "WaveHandParameter", "Handshake": "HandshakeParameter", "HandOnChestGreeting": "HandOnChestGreetingParameter", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | "WholeBodyDance": "WholeBodyDanceParameter", "RotateHead": "RotateHeadParameter", | Statement / continuation | Contributes "WholeBodyDance": "WholeBodyDanceParameter", "RotateHead": "RotateHeadParameter", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | "ControlGripper": "ControlGripperParameter", "ControlDexterousHand": "ControlDexterousHandParameter", | Statement / continuation | Contributes "ControlGripper": "ControlGripperParameter", "ControlDexterousHand": "ControlDexterousHandParameter", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | def test_api_ids_match_the_sdk(): | Function definition | Binds test_api_ids_match_the_sdk with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_api_ids_match_the_sdk |
| 49 | sdk_ids = enum_values(LOCO_API, "LocoApiId") | Assignment / annotation | Updates sdk_ids from enum_values(LOCO_API, 'LocoApiId'). | Evaluated in test_api_ids_match_the_sdk; state changes may affect later calls. | sdk_ids |
| 50 | for api, number in LOCO_API_IDS.items(): | Iteration | Binds (api, number) for members of LOCO_API_IDS.items(). | Repeats the enclosed operations in test_api_ids_match_the_sdk. | Loop body |
| 51 | assert sdk_ids[f"k{api}"] == number, api | Assertion | Checks sdk_ids[f'k{api}'] == number. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | def test_every_approved_api_is_a_b1_loco_client_method(): | Function definition | Binds test_every_approved_api_is_a_b1_loco_client_method with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_every_approved_api_is_a_b1_loco_client_method |
| 55 | for spec in APPROVED.values(): | Iteration | Binds spec for members of APPROVED.values(). | Repeats the enclosed operations in test_every_approved_api_is_a_b1_loco_client_method. | Loop body |
| 56 | assert re.search(r"int32_t\\s+" + spec.api + r"\\(", LOCO_CLIENT), spec.api | Assertion | Checks re.search('int32_t\\\\s+' + spec.api + '\\\\(', LOCO_CLIENT). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | def test_bodies_match_the_sdk_parameter_serialization(): | Function definition | Binds test_bodies_match_the_sdk_parameter_serialization with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_bodies_match_the_sdk_parameter_serialization |
| 60 | for spec in APPROVED.values(): | Iteration | Binds spec for members of APPROVED.values(). | Repeats the enclosed operations in test_bodies_match_the_sdk_parameter_serialization. | Loop body |
| 61 | if spec.api in ("LieDown", "GetTrainedTrajStatus"): | Conditional | Checks spec.api in ('LieDown', 'GetTrainedTrajStatus'). | Only the matching branch executes in test_bodies_match_the_sdk_parameter_serialization. | Branch body |
| 62 | assert dict(spec.body) == {}  # LieDown() takes no parameter | Assertion | Checks dict(spec.body) == {}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 63 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in test_bodies_match_the_sdk_parameter_serialization; effects depend on adjacent lines. | Enclosing construct |
| 64 | assert set(spec.body) == to_json_keys(PARAMETER[spec.api]), spec.action_id | Assertion | Checks set(spec.body) == to_json_keys(PARAMETER[spec.api]). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | def test_enum_values_match_the_sdk(): | Function definition | Binds test_enum_values_match_the_sdk with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_enum_values_match_the_sdk |
| 68 | modes = enum_values(SHARED, "RobotMode") | Assignment / annotation | Updates modes from enum_values(SHARED, 'RobotMode'). | Evaluated in test_enum_values_match_the_sdk; state changes may affect later calls. | modes |
| 69 | assert {k: modes[k] for k in ROBOT_MODE} == dict(ROBOT_MODE) | Assertion | Checks {k: modes[k] for k in ROBOT_MODE} == dict(ROBOT_MODE). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 70 | assert enum_values(API_CONST, "HandIndex")["kRightHand"] == HAND_INDEX_RIGHT | Assertion | Checks enum_values(API_CONST, 'HandIndex')['kRightHand'] == HAND_INDEX_RIGHT. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 71 | assert enum_values(API_CONST, "HandAction")["kHandOpen"] == HAND_ACTION_OPEN | Assertion | Checks enum_values(API_CONST, 'HandAction')['kHandOpen'] == HAND_ACTION_OPEN. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 72 | assert enum_values(LOCO_API, "GetUpVersion")["kV1"] == GET_UP_V1 | Assertion | Checks enum_values(LOCO_API, 'GetUpVersion')['kV1'] == GET_UP_V1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 73 | dances = enum_values(LOCO_API, "WholeBodyDanceId") | Assignment / annotation | Updates dances from enum_values(LOCO_API, 'WholeBodyDanceId'). | Evaluated in test_enum_values_match_the_sdk; state changes may affect later calls. | dances |
| 74 | assert {k: dances[k] for k in WHOLE_BODY_DANCE} == dict(WHOLE_BODY_DANCE) | Assertion | Checks {k: dances[k] for k in WHOLE_BODY_DANCE} == dict(WHOLE_BODY_DANCE). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | def test_rpc_status_codes_match_the_sdk(): | Function definition | Binds test_rpc_status_codes_match_the_sdk with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_rpc_status_codes_match_the_sdk |
| 78 | codes = {int(v) for v in re.findall(r"kRpcStatusCode\\w+\\s*=\\s*(-?\\d+);", ERRORS)} | Assignment / annotation | Updates codes from {int(v) for v in re.findall('kRpcStatusCode\\\\w+\\\\s*=\\\\s*(-?\\\\d+);', ERRORS)}. | Evaluated in test_rpc_status_codes_match_the_sdk; state changes may affect later calls. | codes |
| 79 | assert codes == set(RPC_STATUS) | Assertion | Checks codes == set(RPC_STATUS). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | def test_rpc_service_shape_matches_the_transport(): | Function definition | Binds test_rpc_service_shape_matches_the_transport with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_rpc_service_shape_matches_the_transport |
| 83 | srv = (IFACE / "srv" / "RpcService.srv").read_text().split("---") | API call | Invokes (IFACE / 'srv' / 'RpcService.srv').read_text with the resolved arguments. | (IFACE / 'srv' / 'RpcService.srv').read_text. Runs in test_rpc_service_shape_matches_the_transport. | (IFACE / 'srv' / 'RpcService.srv').read_text |
| 84 | assert srv[0].split() == ["booster_interface/BoosterApiReqMsg", "msg"] | Assertion | Checks srv[0].split() == ['booster_interface/BoosterApiReqMsg', 'msg']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 85 | assert srv[1].split() == ["booster_interface/BoosterApiRespMsg", "msg"] | Assertion | Checks srv[1].split() == ['booster_interface/BoosterApiRespMsg', 'msg']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 86 | assert (IFACE / "msg" / "BoosterApiReqMsg.msg").read_text().split() == ["int64", "api_id", "string", "body"] | API call | Invokes (IFACE / 'msg' / 'BoosterApiReqMsg.msg').read_text with the resolved arguments. | (IFACE / 'msg' / 'BoosterApiReqMsg.msg').read_text. Runs in test_rpc_service_shape_matches_the_transport. | (IFACE / 'msg' / 'BoosterApiReqMsg.msg').read_text |
| 87 | assert (IFACE / "msg" / "BoosterApiRespMsg.msg").read_text().split() == ["int64", "status", "string", "body"] | API call | Invokes (IFACE / 'msg' / 'BoosterApiRespMsg.msg').read_text with the resolved arguments. | (IFACE / 'msg' / 'BoosterApiRespMsg.msg').read_text. Runs in test_rpc_service_shape_matches_the_transport. | (IFACE / 'msg' / 'BoosterApiRespMsg.msg').read_text |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | def test_ros_bridge_payloads_match_every_approved_action(): | Function definition | Binds test_ros_bridge_payloads_match_every_approved_action with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_ros_bridge_payloads_match_every_approved_action |
| 91 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 92 | header = (REPO / "ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/action_payloads.hpp").read_text() | API call | Invokes (REPO / 'ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/action_payloads.hpp').read_text with the resolved arguments. | (REPO / 'ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/action_payloads.hpp').read_text. Runs in test_ros_bridge_payloads_match_every_approved_action. | (REPO / 'ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/action_payloads.hpp').read_text |
| 93 | entries = json.loads(header.split('R"CATALOG(', 1)[1].split(')CATALOG"', 1)[0]) | Assignment / annotation | Updates entries from json.loads(header.split('R"CATALOG(', 1)[1].split(')CATALOG"', 1)[0]). | Evaluated in test_ros_bridge_payloads_match_every_approved_action; state changes may affect later calls. | entries |
| 94 | assert entries == [{"api_id": s.api_id, "body": dict(s.body)} for s in APPROVED.values()] | Assertion | Checks entries == [{'api_id': s.api_id, 'body': dict(s.body)} for s in APPROVED.values()]. | Raises AssertionError on false when assertions are enabled. | Test/caller |


### Source group revo2_setup

<a id="f-26bfae2de2f621"></a>

#### 10.960 Booster_T2/revo2_setup/.gitignore

- Package and format — · text · mode depends on caller. 3 lines.
- Role .gitignore — Revo2 offline/online dependency staging or deployment reference.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  /01_online/
    2  /03_validation/download_venv/
    3  /03_validation/reports/
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /01_online/ | Statement / continuation | Contributes /01_online/ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | /03_validation/download_venv/ | Statement / continuation | Contributes /03_validation/download_venv/ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | /03_validation/reports/ | Statement / continuation | Contributes /03_validation/reports/ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-bb3b5ca10c8079"></a>

#### 10.961 Booster_T2/revo2_setup/03_validation/scripts/check_layout.sh

- Package and format — · bash · mode depends on caller. 18 lines.
- Role check layout — Revo2 offline/online dependency staging or deployment reference.
- Entry Bash script or sourced environment.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```bash
    1  #!/usr/bin/env bash
    2  set -euo pipefail
    3  setup="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)"
    4  offline="$setup/02_offline"
    5  python="$setup/03_validation/download_venv/bin/python"
    6  "$setup/03_validation/download_venv/bin/pip" --version
    7  for directory in debs/amd64 debs/arm64 wheels/amd64_py312 wheels/arm64_py312; do
    8      files=("$offline/$directory"/*)
    9      test -f "${files[0]}"
   10      printf '%s has %s files\n' "$directory" "${#files[@]}"
   11  done
   12  while read -r package revision; do
   13      test -d "$offline/source/$package"
   14      test "$(git -C "$setup/01_online/source/$package" rev-parse HEAD)" = "$revision"
   15  done < "$offline/source-revisions.txt"
   16  env -u PYTHONPATH "$python" -m pip --disable-pip-version-check install \
   17      --no-cache-dir --dry-run --ignore-installed --no-index --find-links "$offline/wheels/amd64_py312" \
   18      -r "$offline/requirements.txt"
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env bash | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | set -euo pipefail | Shell command / continuation | Assembles or runs set -euo pipefail. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 3 | setup="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)" | Shell variable assignment | Sets setup after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 4 | offline="$setup/02_offline" | Shell variable assignment | Sets offline after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 5 | python="$setup/03_validation/download_venv/bin/python" | Shell variable assignment | Sets python after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 6 | "$setup/03_validation/download_venv/bin/pip" --version | Shell command / continuation | Assembles or runs "$setup/03_validation/download_venv/bin/pip" --version. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 7 | for directory in debs/amd64 debs/arm64 wheels/amd64_py312 wheels/arm64_py312; do | Shell control flow | Controls execution with for directory in debs/amd64 debs/arm64 wheels/amd64_py312 wheels/arm64_py312; do. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 8 | files=("$offline/$directory"/*) | Shell variable assignment | Sets files after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 9 | test -f "${files[0]}" | Shell command / continuation | Assembles or runs test -f "${files[0]}". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 10 | printf '%s has %s files\\n' "$directory" "${#files[@]}" | Shell command / continuation | Assembles or runs printf '%s has %s files\\n' "$directory" "${#files[@]}". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 11 | done | Shell control flow | Controls execution with done. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 12 | while read -r package revision; do | Shell control flow | Controls execution with while read -r package revision; do. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 13 | test -d "$offline/source/$package" | Shell command / continuation | Assembles or runs test -d "$offline/source/$package". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 14 | test "$(git -C "$setup/01_online/source/$package" rev-parse HEAD)" = "$revision" | Shell command / continuation | Assembles or runs test "$(git -C "$setup/01_online/source/$package" rev-parse HEAD)" = "$revision". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 15 | done &lt; "$offline/source-revisions.txt" | Shell control flow | Controls execution with done &lt; "$offline/source-revisions.txt". | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 16 | env -u PYTHONPATH "$python" -m pip --disable-pip-version-check install \\ | Shell command / continuation | Assembles or runs env -u PYTHONPATH "$python" -m pip --disable-pip-version-check install \\. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 17 | --no-cache-dir --dry-run --ignore-installed --no-index --find-links "$offline/wheels/amd64_py312" \\ | Shell command / continuation | Assembles or runs --no-cache-dir --dry-run --ignore-installed --no-index --find-links "$offline/wheels/amd64_py312" \\. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 18 | -r "$offline/requirements.txt" | Shell command / continuation | Assembles or runs -r "$offline/requirements.txt". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |


### Source group src

<a id="f-dba08e2c2ccf01"></a>

#### 10.962 Booster_T2/src/core/action_sequence.cpp

- Package and format — · cpp · mode depends on caller. 83 lines.
- Role action sequence — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/action_sequence.hpp](part_074.md#f-b33b4e80207cff).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/action_sequence.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char*
    6  actionSequenceStatusToString(
    7      ActionSequenceStatus status)
    8  {
    9      switch (status)
   10      {
   11          case ActionSequenceStatus::IDLE:
   12              return "IDLE";
   13  
   14          case ActionSequenceStatus::READY:
   15              return "READY";
   16  
   17          case ActionSequenceStatus::RUNNING:
   18              return "RUNNING";
   19  
   20          case ActionSequenceStatus::COMPLETED:
   21              return "COMPLETED";
   22  
   23          case ActionSequenceStatus::
   24              BLOCKED_VALIDATION:
   25              return "BLOCKED_VALIDATION";
   26  
   27          case ActionSequenceStatus::
   28              FAILED_EXECUTION:
   29              return "FAILED_EXECUTION";
   30  
   31          case ActionSequenceStatus::
   32              FAILED_TIMEOUT:
   33              return "FAILED_TIMEOUT";
   34  
   35          case ActionSequenceStatus::
   36              FAILED_SEQUENCE:
   37              return "FAILED_SEQUENCE";
   38      }
   39  
   40      return "UNKNOWN";
   41  }
   42  
   43  ActionSequenceDefinition
   44  makeDemoActionSequence()
   45  {
   46      ActionSequenceDefinition sequence;
   47  
   48      sequence.name =
   49          "t2_demo_sequence";
   50  
   51      sequence.steps = {
   52          {
   53              "wave",
   54              ExtendedAction::WAVE_HAND,
   55              5000,
   56              false,
   57              false,
   58              false
   59          },
   60          {
   61              "greeting",
   62              ExtendedAction::
   63                  HAND_ON_CHEST_GREETING,
   64              5000,
   65              false,
   66              false,
   67              false
   68          },
   69          {
   70              "charleston",
   71              ExtendedAction::
   72                  WHOLE_BODY_DANCE,
   73              15000,
   74              false,
   75              false,
   76              false
   77          }
   78      };
   79  
   80      return sequence;
   81  }
   82  
   83  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/action_sequence.hpp" | Preprocessor directive | Applies #include "booster_t2/action_sequence.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | actionSequenceStatusToString( | Call, signature or argument list | Uses actionSequenceStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | actionSequenceStatusToString |
| 7 | ActionSequenceStatus status) | Statement / continuation | Contributes ActionSequenceStatus status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | switch (status) | Branch, loop or handler | Controls the following block with switch (status). | Can change which calls and state updates execute. | Enclosing implementation |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | case ActionSequenceStatus::IDLE: | Branch, loop or handler | Controls the following block with case ActionSequenceStatus::IDLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | return "IDLE"; | Control transfer | Executes return "IDLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | case ActionSequenceStatus::READY: | Branch, loop or handler | Controls the following block with case ActionSequenceStatus::READY:. | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | return "READY"; | Control transfer | Executes return "READY"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | case ActionSequenceStatus::RUNNING: | Branch, loop or handler | Controls the following block with case ActionSequenceStatus::RUNNING:. | Can change which calls and state updates execute. | Enclosing implementation |
| 18 | return "RUNNING"; | Control transfer | Executes return "RUNNING"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | case ActionSequenceStatus::COMPLETED: | Branch, loop or handler | Controls the following block with case ActionSequenceStatus::COMPLETED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 21 | return "COMPLETED"; | Control transfer | Executes return "COMPLETED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | case ActionSequenceStatus:: | Branch, loop or handler | Controls the following block with case ActionSequenceStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 24 | BLOCKED_VALIDATION: | Statement / continuation | Contributes BLOCKED_VALIDATION: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | return "BLOCKED_VALIDATION"; | Control transfer | Executes return "BLOCKED_VALIDATION"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | case ActionSequenceStatus:: | Branch, loop or handler | Controls the following block with case ActionSequenceStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 28 | FAILED_EXECUTION: | Statement / continuation | Contributes FAILED_EXECUTION: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | return "FAILED_EXECUTION"; | Control transfer | Executes return "FAILED_EXECUTION"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | case ActionSequenceStatus:: | Branch, loop or handler | Controls the following block with case ActionSequenceStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 32 | FAILED_TIMEOUT: | Statement / continuation | Contributes FAILED_TIMEOUT: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | return "FAILED_TIMEOUT"; | Control transfer | Executes return "FAILED_TIMEOUT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | case ActionSequenceStatus:: | Branch, loop or handler | Controls the following block with case ActionSequenceStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 36 | FAILED_SEQUENCE: | Statement / continuation | Contributes FAILED_SEQUENCE: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | return "FAILED_SEQUENCE"; | Control transfer | Executes return "FAILED_SEQUENCE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | ActionSequenceDefinition | Statement / continuation | Contributes ActionSequenceDefinition to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | makeDemoActionSequence() | Call, signature or argument list | Uses makeDemoActionSequence in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | makeDemoActionSequence |
| 45 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 | ActionSequenceDefinition sequence; | Statement / continuation | Contributes ActionSequenceDefinition sequence; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | sequence.name = | Statement / continuation | Contributes sequence.name = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | "t2_demo_sequence"; | Statement / continuation | Contributes "t2_demo_sequence"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | sequence.steps = { | Assignment / declaration | Sets or initializes state with sequence.steps = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | "wave", | Statement / continuation | Contributes "wave", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | ExtendedAction::WAVE_HAND, | Statement / continuation | Contributes ExtendedAction::WAVE_HAND, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | 5000, | Statement / continuation | Contributes 5000, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | "greeting", | Statement / continuation | Contributes "greeting", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | ExtendedAction:: | Statement / continuation | Contributes ExtendedAction:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | HAND_ON_CHEST_GREETING, | Statement / continuation | Contributes HAND_ON_CHEST_GREETING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | 5000, | Statement / continuation | Contributes 5000, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | "charleston", | Statement / continuation | Contributes "charleston", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | ExtendedAction:: | Statement / continuation | Contributes ExtendedAction:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | WHOLE_BODY_DANCE, | Statement / continuation | Contributes WHOLE_BODY_DANCE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | 15000, | Statement / continuation | Contributes 15000, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | return sequence; | Control transfer | Executes return sequence; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 81 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-f87526a8b7077c"></a>

#### 10.963 Booster_T2/src/core/action_sequence_executor.cpp

- Package and format — · cpp · mode depends on caller. 170 lines.
- Role action sequence executor — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/action_sequence_executor.hpp](part_074.md#f-1572ee944bd55d), [Booster_T2/include/booster_t2/action_validation_service.hpp](part_074.md#f-c82f54df7664e7).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/action_sequence_executor.hpp"
    2  
    3  #include "booster_t2/action_validation_service.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  ActionSequenceResult
    8  ActionSequenceExecutor::execute(
    9      const ActionSequenceDefinition& sequence,
   10      const ActionValidationRequest& base_request,
   11      ActionSequenceBackend& backend) const
   12  {
   13      ActionSequenceResult result;
   14  
   15      result.sequence_name =
   16          sequence.name;
   17  
   18      if (sequence.steps.empty())
   19      {
   20          result.status =
   21              ActionSequenceStatus::
   22                  FAILED_SEQUENCE;
   23  
   24          result.reason =
   25              "Sequence has no steps";
   26  
   27          return result;
   28      }
   29  
   30      result.status =
   31          ActionSequenceStatus::RUNNING;
   32  
   33      ActionValidationService validation_service;
   34  
   35      for (
   36          std::size_t index = 0;
   37          index < sequence.steps.size();
   38          ++index)
   39      {
   40          const auto& step =
   41              sequence.steps[index];
   42  
   43          ActionSequenceStepResult step_result;
   44  
   45          step_result.index = index;
   46          step_result.name = step.name;
   47          step_result.action = step.action;
   48  
   49          ActionValidationRequest request =
   50              base_request;
   51  
   52          request.action =
   53              step.action;
   54  
   55          if (step.requires_artifact)
   56          {
   57              request.artifact_available =
   58                  base_request.artifact_available;
   59          }
   60  
   61          if (step.requires_trajectory_id)
   62          {
   63              request.trajectory_id_available =
   64                  base_request.trajectory_id_available;
   65          }
   66  
   67          if (step.requires_configuration)
   68          {
   69              request.configuration_verified =
   70                  base_request.configuration_verified;
   71          }
   72  
   73          const auto validation =
   74              validation_service.evaluate(
   75                  request);
   76  
   77          if (!validation.authorized)
   78          {
   79              step_result.validation_passed =
   80                  false;
   81  
   82              step_result.reason =
   83                  validation.reason;
   84  
   85              result.steps.push_back(
   86                  step_result);
   87  
   88              result.status =
   89                  ActionSequenceStatus::
   90                      BLOCKED_VALIDATION;
   91  
   92              result.reason =
   93                  "Sequence stopped by action validation";
   94  
   95              return result;
   96          }
   97  
   98          step_result.validation_passed =
   99              true;
  100  
  101          step_result.execution_attempted =
  102              true;
  103  
  104          const auto execution =
  105              backend.execute(step);
  106  
  107          if (execution.timed_out)
  108          {
  109              step_result.execution_succeeded =
  110                  false;
  111  
  112              step_result.reason =
  113                  execution.reason;
  114  
  115              result.steps.push_back(
  116                  step_result);
  117  
  118              result.status =
  119                  ActionSequenceStatus::
  120                      FAILED_TIMEOUT;
  121  
  122              result.reason =
  123                  "Sequence stopped by timeout";
  124  
  125              return result;
  126          }
  127  
  128          if (!execution.success)
  129          {
  130              step_result.execution_succeeded =
  131                  false;
  132  
  133              step_result.reason =
  134                  execution.reason;
  135  
  136              result.steps.push_back(
  137                  step_result);
  138  
  139              result.status =
  140                  ActionSequenceStatus::
  141                      FAILED_EXECUTION;
  142  
  143              result.reason =
  144                  "Sequence stopped by execution failure";
  145  
  146              return result;
  147          }
  148  
  149          step_result.execution_succeeded =
  150              true;
  151  
  152          step_result.reason =
  153              execution.reason;
  154  
  155          result.steps.push_back(
  156              step_result);
  157  
  158          ++result.completed_steps;
  159      }
  160  
  161      result.status =
  162          ActionSequenceStatus::COMPLETED;
  163  
  164      result.reason =
  165          "All sequence steps completed";
  166  
  167      return result;
  168  }
  169  
  170  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/action_sequence_executor.hpp" | Preprocessor directive | Applies #include "booster_t2/action_sequence_executor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/action_validation_service.hpp" | Preprocessor directive | Applies #include "booster_t2/action_validation_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | ActionSequenceResult | Statement / continuation | Contributes ActionSequenceResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | ActionSequenceExecutor::execute( | Call, signature or argument list | Uses ActionSequenceExecutor::execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ActionSequenceExecutor::execute |
| 9 | const ActionSequenceDefinition& sequence, | Statement / continuation | Contributes const ActionSequenceDefinition& sequence, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | const ActionValidationRequest& base_request, | Statement / continuation | Contributes const ActionValidationRequest& base_request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | ActionSequenceBackend& backend) const | Statement / continuation | Contributes ActionSequenceBackend& backend) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | ActionSequenceResult result; | Statement / continuation | Contributes ActionSequenceResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | result.sequence_name = | Statement / continuation | Contributes result.sequence_name = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | sequence.name; | Statement / continuation | Contributes sequence.name; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | if (sequence.steps.empty()) | Branch, loop or handler | Controls the following block with if (sequence.steps.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | ActionSequenceStatus:: | Statement / continuation | Contributes ActionSequenceStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | FAILED_SEQUENCE; | Statement / continuation | Contributes FAILED_SEQUENCE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | "Sequence has no steps"; | Statement / continuation | Contributes "Sequence has no steps"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | ActionSequenceStatus::RUNNING; | Statement / continuation | Contributes ActionSequenceStatus::RUNNING; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | ActionValidationService validation_service; | Statement / continuation | Contributes ActionValidationService validation_service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | for ( | Branch, loop or handler | Controls the following block with for (. | Can change which calls and state updates execute. | Enclosing implementation |
| 36 | std::size_t index = 0; | Assignment / declaration | Sets or initializes state with std::size_t index = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | index &lt; sequence.steps.size(); | Call, signature or argument list | Uses sequence.steps.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sequence.steps.size |
| 38 | ++index) | Statement / continuation | Contributes ++index) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | const auto& step = | Statement / continuation | Contributes const auto& step = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | sequence.steps[index]; | Statement / continuation | Contributes sequence.steps[index]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | ActionSequenceStepResult step_result; | Statement / continuation | Contributes ActionSequenceStepResult step_result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | step_result.index = index; | Assignment / declaration | Sets or initializes state with step_result.index = index;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | step_result.name = step.name; | Assignment / declaration | Sets or initializes state with step_result.name = step.name;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | step_result.action = step.action; | Assignment / declaration | Sets or initializes state with step_result.action = step.action;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | ActionValidationRequest request = | Statement / continuation | Contributes ActionValidationRequest request = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | base_request; | Statement / continuation | Contributes base_request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | request.action = | Statement / continuation | Contributes request.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | step.action; | Statement / continuation | Contributes step.action; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | if (step.requires_artifact) | Branch, loop or handler | Controls the following block with if (step.requires_artifact). | Can change which calls and state updates execute. | Enclosing implementation |
| 56 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | request.artifact_available = | Statement / continuation | Contributes request.artifact_available = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | base_request.artifact_available; | Statement / continuation | Contributes base_request.artifact_available; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | if (step.requires_trajectory_id) | Branch, loop or handler | Controls the following block with if (step.requires_trajectory_id). | Can change which calls and state updates execute. | Enclosing implementation |
| 62 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | request.trajectory_id_available = | Statement / continuation | Contributes request.trajectory_id_available = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | base_request.trajectory_id_available; | Statement / continuation | Contributes base_request.trajectory_id_available; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | if (step.requires_configuration) | Branch, loop or handler | Controls the following block with if (step.requires_configuration). | Can change which calls and state updates execute. | Enclosing implementation |
| 68 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | request.configuration_verified = | Statement / continuation | Contributes request.configuration_verified = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | base_request.configuration_verified; | Statement / continuation | Contributes base_request.configuration_verified; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | const auto validation = | Statement / continuation | Contributes const auto validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | validation_service.evaluate( | Call, signature or argument list | Uses validation_service.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validation_service.evaluate |
| 75 | request); | Statement / continuation | Contributes request); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | if (!validation.authorized) | Branch, loop or handler | Controls the following block with if (!validation.authorized). | Can change which calls and state updates execute. | Enclosing implementation |
| 78 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | step_result.validation_passed = | Statement / continuation | Contributes step_result.validation_passed = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | step_result.reason = | Statement / continuation | Contributes step_result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | validation.reason; | Statement / continuation | Contributes validation.reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | result.steps.push_back( | Call, signature or argument list | Uses result.steps.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | result.steps.push_back |
| 86 | step_result); | Statement / continuation | Contributes step_result); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | ActionSequenceStatus:: | Statement / continuation | Contributes ActionSequenceStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | BLOCKED_VALIDATION; | Statement / continuation | Contributes BLOCKED_VALIDATION; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | "Sequence stopped by action validation"; | Statement / continuation | Contributes "Sequence stopped by action validation"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 96 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | step_result.validation_passed = | Statement / continuation | Contributes step_result.validation_passed = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | step_result.execution_attempted = | Statement / continuation | Contributes step_result.execution_attempted = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | const auto execution = | Statement / continuation | Contributes const auto execution = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | backend.execute(step); | Call, signature or argument list | Uses backend.execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | backend.execute |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | if (execution.timed_out) | Branch, loop or handler | Controls the following block with if (execution.timed_out). | Can change which calls and state updates execute. | Enclosing implementation |
| 108 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 | step_result.execution_succeeded = | Statement / continuation | Contributes step_result.execution_succeeded = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | step_result.reason = | Statement / continuation | Contributes step_result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | execution.reason; | Statement / continuation | Contributes execution.reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | result.steps.push_back( | Call, signature or argument list | Uses result.steps.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | result.steps.push_back |
| 116 | step_result); | Statement / continuation | Contributes step_result); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | ActionSequenceStatus:: | Statement / continuation | Contributes ActionSequenceStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | FAILED_TIMEOUT; | Statement / continuation | Contributes FAILED_TIMEOUT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | "Sequence stopped by timeout"; | Statement / continuation | Contributes "Sequence stopped by timeout"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 126 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | if (!execution.success) | Branch, loop or handler | Controls the following block with if (!execution.success). | Can change which calls and state updates execute. | Enclosing implementation |
| 129 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 | step_result.execution_succeeded = | Statement / continuation | Contributes step_result.execution_succeeded = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | step_result.reason = | Statement / continuation | Contributes step_result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | execution.reason; | Statement / continuation | Contributes execution.reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | result.steps.push_back( | Call, signature or argument list | Uses result.steps.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | result.steps.push_back |
| 137 | step_result); | Statement / continuation | Contributes step_result); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | ActionSequenceStatus:: | Statement / continuation | Contributes ActionSequenceStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | FAILED_EXECUTION; | Statement / continuation | Contributes FAILED_EXECUTION; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | "Sequence stopped by execution failure"; | Statement / continuation | Contributes "Sequence stopped by execution failure"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 147 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | step_result.execution_succeeded = | Statement / continuation | Contributes step_result.execution_succeeded = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | step_result.reason = | Statement / continuation | Contributes step_result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | execution.reason; | Statement / continuation | Contributes execution.reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | result.steps.push_back( | Call, signature or argument list | Uses result.steps.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | result.steps.push_back |
| 156 | step_result); | Statement / continuation | Contributes step_result); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | ++result.completed_steps; | Statement / continuation | Contributes ++result.completed_steps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | ActionSequenceStatus::COMPLETED; | Statement / continuation | Contributes ActionSequenceStatus::COMPLETED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | "All sequence steps completed"; | Statement / continuation | Contributes "All sequence steps completed"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 168 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-94c3c80928e57d"></a>

#### 10.964 Booster_T2/src/core/action_sequence_formatter.cpp

- Package and format — · cpp · mode depends on caller. 143 lines.
- Role action sequence formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/action_sequence_formatter.hpp](part_074.md#f-f2beaad711a6ad).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/action_sequence_formatter.hpp"
    2  
    3  #include <sstream>
    4  
    5  namespace booster_t2 {
    6  
    7  std::string
    8  ActionSequenceFormatter::toText(
    9      const ActionSequenceResult& result) const
   10  {
   11      std::ostringstream out;
   12  
   13      out
   14          << "sequence="
   15          << result.sequence_name
   16          << "\n"
   17  
   18          << "status="
   19          << actionSequenceStatusToString(
   20                 result.status)
   21          << "\n"
   22  
   23          << "completed_steps="
   24          << result.completed_steps
   25          << "\n";
   26  
   27      for (const auto& step : result.steps)
   28      {
   29          out
   30              << "step["
   31              << step.index
   32              << "] "
   33              << step.name
   34              << " action="
   35              << extendedActionToString(
   36                     step.action)
   37              << " validation="
   38              << (
   39                  step.validation_passed
   40                      ? "PASS"
   41                      : "BLOCKED"
   42                 )
   43              << " execution="
   44              << (
   45                  step.execution_succeeded
   46                      ? "SUCCESS"
   47                      : (
   48                          step.execution_attempted
   49                              ? "FAILED"
   50                              : "NOT_ATTEMPTED"
   51                        )
   52                 )
   53              << "\n";
   54      }
   55  
   56      out
   57          << "reason="
   58          << result.reason
   59          << "\n";
   60  
   61      return out.str();
   62  }
   63  
   64  std::string
   65  ActionSequenceFormatter::toJson(
   66      const ActionSequenceResult& result) const
   67  {
   68      std::ostringstream out;
   69  
   70      out
   71          << "{"
   72  
   73          << "\"sequence\":\""
   74          << result.sequence_name
   75          << "\","
   76  
   77          << "\"status\":\""
   78          << actionSequenceStatusToString(
   79                 result.status)
   80          << "\","
   81  
   82          << "\"completed_steps\":"
   83          << result.completed_steps
   84          << ","
   85  
   86          << "\"steps\":[";
   87  
   88      for (
   89          std::size_t i = 0;
   90          i < result.steps.size();
   91          ++i)
   92      {
   93          if (i != 0)
   94          {
   95              out << ",";
   96          }
   97  
   98          const auto& step =
   99              result.steps[i];
  100  
  101          out
  102              << "{"
  103              << "\"index\":"
  104              << step.index
  105              << ","
  106              << "\"name\":\""
  107              << step.name
  108              << "\","
  109              << "\"action\":\""
  110              << extendedActionToString(
  111                     step.action)
  112              << "\","
  113              << "\"validation_passed\":"
  114              << (
  115                  step.validation_passed
  116                      ? "true"
  117                      : "false"
  118                 )
  119              << ","
  120              << "\"execution_attempted\":"
  121              << (
  122                  step.execution_attempted
  123                      ? "true"
  124                      : "false"
  125                 )
  126              << ","
  127              << "\"execution_succeeded\":"
  128              << (
  129                  step.execution_succeeded
  130                      ? "true"
  131                      : "false"
  132                 )
  133              << "}";
  134      }
  135  
  136      out
  137          << "]"
  138          << "}";
  139  
  140      return out.str();
  141  }
  142  
  143  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/action_sequence_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/action_sequence_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | ActionSequenceFormatter::toText( | Call, signature or argument list | Uses ActionSequenceFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ActionSequenceFormatter::toText |
| 9 | const ActionSequenceResult& result) const | Statement / continuation | Contributes const ActionSequenceResult& result) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | &lt;&lt; "sequence=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "sequence=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | &lt;&lt; result.sequence_name | JSX or markup | Contributes &lt;&lt; result.sequence_name to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | &lt;&lt; "status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | &lt;&lt; actionSequenceStatusToString( | Call, signature or argument list | Uses actionSequenceStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | actionSequenceStatusToString |
| 20 | result.status) | Statement / continuation | Contributes result.status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | &lt;&lt; "completed_steps=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "completed_steps=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | &lt;&lt; result.completed_steps | JSX or markup | Contributes &lt;&lt; result.completed_steps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | for (const auto& step : result.steps) | Branch, loop or handler | Controls the following block with for (const auto& step : result.steps). | Can change which calls and state updates execute. | Enclosing implementation |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | &lt;&lt; "step[" | JSX or markup | Contributes &lt;&lt; "step[" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 | &lt;&lt; step.index | JSX or markup | Contributes &lt;&lt; step.index to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 | &lt;&lt; "] " | JSX or markup | Contributes &lt;&lt; "] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 | &lt;&lt; step.name | JSX or markup | Contributes &lt;&lt; step.name to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; " action=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " action=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | &lt;&lt; extendedActionToString( | Call, signature or argument list | Uses extendedActionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | extendedActionToString |
| 36 | step.action) | Statement / continuation | Contributes step.action) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | &lt;&lt; " validation=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " validation=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 | step.validation_passed | Statement / continuation | Contributes step.validation_passed to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | ? "PASS" | Statement / continuation | Contributes ? "PASS" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | : "BLOCKED" | Statement / continuation | Contributes : "BLOCKED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | &lt;&lt; " execution=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " execution=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 45 | step.execution_succeeded | Statement / continuation | Contributes step.execution_succeeded to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | ? "SUCCESS" | Statement / continuation | Contributes ? "SUCCESS" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 48 | step.execution_attempted | Statement / continuation | Contributes step.execution_attempted to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | ? "FAILED" | Statement / continuation | Contributes ? "FAILED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | : "NOT_ATTEMPTED" | Statement / continuation | Contributes : "NOT_ATTEMPTED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 54 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | &lt;&lt; "reason=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "reason=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | &lt;&lt; result.reason | JSX or markup | Contributes &lt;&lt; result.reason to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 59 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | ActionSequenceFormatter::toJson( | Call, signature or argument list | Uses ActionSequenceFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ActionSequenceFormatter::toJson |
| 66 | const ActionSequenceResult& result) const | Statement / continuation | Contributes const ActionSequenceResult& result) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | &lt;&lt; "\\"sequence\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"sequence\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 74 | &lt;&lt; result.sequence_name | JSX or markup | Contributes &lt;&lt; result.sequence_name to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 75 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | &lt;&lt; "\\"status\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"status\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 78 | &lt;&lt; actionSequenceStatusToString( | Call, signature or argument list | Uses actionSequenceStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | actionSequenceStatusToString |
| 79 | result.status) | Statement / continuation | Contributes result.status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | &lt;&lt; "\\"completed_steps\\":" | JSX or markup | Contributes &lt;&lt; "\\"completed_steps\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 | &lt;&lt; result.completed_steps | JSX or markup | Contributes &lt;&lt; result.completed_steps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | &lt;&lt; "\\"steps\\":["; | JSX or markup | Contributes &lt;&lt; "\\"steps\\":["; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | for ( | Branch, loop or handler | Controls the following block with for (. | Can change which calls and state updates execute. | Enclosing implementation |
| 89 | std::size_t i = 0; | Assignment / declaration | Sets or initializes state with std::size_t i = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 90 | i &lt; result.steps.size(); | Call, signature or argument list | Uses result.steps.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | result.steps.size |
| 91 | ++i) | Statement / continuation | Contributes ++i) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | if (i != 0) | Branch, loop or handler | Controls the following block with if (i != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 94 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | out &lt;&lt; ","; | Statement / continuation | Contributes out &lt;&lt; ","; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | const auto& step = | Statement / continuation | Contributes const auto& step = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | result.steps[i]; | Statement / continuation | Contributes result.steps[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 103 | &lt;&lt; "\\"index\\":" | JSX or markup | Contributes &lt;&lt; "\\"index\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 | &lt;&lt; step.index | JSX or markup | Contributes &lt;&lt; step.index to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 105 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 | &lt;&lt; "\\"name\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"name\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 | &lt;&lt; step.name | JSX or markup | Contributes &lt;&lt; step.name to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 109 | &lt;&lt; "\\"action\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"action\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 | &lt;&lt; extendedActionToString( | Call, signature or argument list | Uses extendedActionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | extendedActionToString |
| 111 | step.action) | Statement / continuation | Contributes step.action) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 113 | &lt;&lt; "\\"validation_passed\\":" | JSX or markup | Contributes &lt;&lt; "\\"validation_passed\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 | step.validation_passed | Statement / continuation | Contributes step.validation_passed to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | : "false" | Statement / continuation | Contributes : "false" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 120 | &lt;&lt; "\\"execution_attempted\\":" | JSX or markup | Contributes &lt;&lt; "\\"execution_attempted\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 121 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 | step.execution_attempted | Statement / continuation | Contributes step.execution_attempted to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | : "false" | Statement / continuation | Contributes : "false" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 127 | &lt;&lt; "\\"execution_succeeded\\":" | JSX or markup | Contributes &lt;&lt; "\\"execution_succeeded\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 128 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 129 | step.execution_succeeded | Statement / continuation | Contributes step.execution_succeeded to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | : "false" | Statement / continuation | Contributes : "false" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 134 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | &lt;&lt; "]" | JSX or markup | Contributes &lt;&lt; "]" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 138 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 141 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-26474997cca06d"></a>

#### 10.965 Booster_T2/src/core/action_sequence_store.cpp

- Package and format — · cpp · mode depends on caller. 24 lines.
- Role action sequence store — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/action_sequence_store.hpp](part_074.md#f-b288f1de144eb0).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/action_sequence_store.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  void
    6  ActionSequenceStore::update(
    7      const ActionSequenceResult& result)
    8  {
    9      std::lock_guard<std::mutex> lock(
   10          mutex_);
   11  
   12      result_ = result;
   13  }
   14  
   15  ActionSequenceResult
   16  ActionSequenceStore::snapshot() const
   17  {
   18      std::lock_guard<std::mutex> lock(
   19          mutex_);
   20  
   21      return result_;
   22  }
   23  
   24  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/action_sequence_store.hpp" | Preprocessor directive | Applies #include "booster_t2/action_sequence_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | void | Statement / continuation | Contributes void to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | ActionSequenceStore::update( | Call, signature or argument list | Uses ActionSequenceStore::update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ActionSequenceStore::update |
| 7 | const ActionSequenceResult& result) | Statement / continuation | Contributes const ActionSequenceResult& result) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | std::lock_guard&lt;std::mutex&gt; lock( | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 10 | mutex_); | Statement / continuation | Contributes mutex_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | result_ = result; | Assignment / declaration | Sets or initializes state with result_ = result;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | ActionSequenceResult | Statement / continuation | Contributes ActionSequenceResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | ActionSequenceStore::snapshot() const | Call, signature or argument list | Uses ActionSequenceStore::snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ActionSequenceStore::snapshot |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | std::lock_guard&lt;std::mutex&gt; lock( | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 19 | mutex_); | Statement / continuation | Contributes mutex_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | return result_; | Control transfer | Executes return result_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-24828fa5682a02"></a>

#### 10.966 Booster_T2/src/core/action_validation.cpp

- Package and format — · cpp · mode depends on caller. 65 lines.
- Role action validation — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/action_validation.hpp](part_074.md#f-722ed5f88799e0).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/action_validation.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char*
    6  actionValidationStatusToString(
    7      ActionValidationStatus status)
    8  {
    9      switch (status)
   10      {
   11          case ActionValidationStatus::UNKNOWN:
   12              return "UNKNOWN";
   13  
   14          case ActionValidationStatus::AUTHORIZED:
   15              return "AUTHORIZED";
   16  
   17          case ActionValidationStatus::
   18              BLOCKED_UNSUPPORTED_T2:
   19              return "BLOCKED_UNSUPPORTED_T2";
   20  
   21          case ActionValidationStatus::
   22              BLOCKED_POLICY:
   23              return "BLOCKED_POLICY";
   24  
   25          case ActionValidationStatus::
   26              BLOCKED_ALREADY_COVERED:
   27              return "BLOCKED_ALREADY_COVERED";
   28  
   29          case ActionValidationStatus::
   30              BLOCKED_COMMANDS_DISABLED:
   31              return "BLOCKED_COMMANDS_DISABLED";
   32  
   33          case ActionValidationStatus::
   34              BLOCKED_EXECUTE_NOT_CONFIRMED:
   35              return "BLOCKED_EXECUTE_NOT_CONFIRMED";
   36  
   37          case ActionValidationStatus::
   38              BLOCKED_SERVICE_UNAVAILABLE:
   39              return "BLOCKED_SERVICE_UNAVAILABLE";
   40  
   41          case ActionValidationStatus::
   42              BLOCKED_MODE_UNKNOWN:
   43              return "BLOCKED_MODE_UNKNOWN";
   44  
   45          case ActionValidationStatus::
   46              BLOCKED_MODE_UNACCEPTABLE:
   47              return "BLOCKED_MODE_UNACCEPTABLE";
   48  
   49          case ActionValidationStatus::
   50              BLOCKED_MISSING_ARTIFACT:
   51              return "BLOCKED_MISSING_ARTIFACT";
   52  
   53          case ActionValidationStatus::
   54              BLOCKED_MISSING_TID:
   55              return "BLOCKED_MISSING_TID";
   56  
   57          case ActionValidationStatus::
   58              BLOCKED_CONFIGURATION_UNVERIFIED:
   59              return "BLOCKED_CONFIGURATION_UNVERIFIED";
   60      }
   61  
   62      return "UNKNOWN";
   63  }
   64  
   65  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/action_validation.hpp" | Preprocessor directive | Applies #include "booster_t2/action_validation.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | actionValidationStatusToString( | Call, signature or argument list | Uses actionValidationStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | actionValidationStatusToString |
| 7 | ActionValidationStatus status) | Statement / continuation | Contributes ActionValidationStatus status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | switch (status) | Branch, loop or handler | Controls the following block with switch (status). | Can change which calls and state updates execute. | Enclosing implementation |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | case ActionValidationStatus::UNKNOWN: | Branch, loop or handler | Controls the following block with case ActionValidationStatus::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | case ActionValidationStatus::AUTHORIZED: | Branch, loop or handler | Controls the following block with case ActionValidationStatus::AUTHORIZED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | return "AUTHORIZED"; | Control transfer | Executes return "AUTHORIZED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | case ActionValidationStatus:: | Branch, loop or handler | Controls the following block with case ActionValidationStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 18 | BLOCKED_UNSUPPORTED_T2: | Statement / continuation | Contributes BLOCKED_UNSUPPORTED_T2: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | return "BLOCKED_UNSUPPORTED_T2"; | Control transfer | Executes return "BLOCKED_UNSUPPORTED_T2"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | case ActionValidationStatus:: | Branch, loop or handler | Controls the following block with case ActionValidationStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 22 | BLOCKED_POLICY: | Statement / continuation | Contributes BLOCKED_POLICY: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | return "BLOCKED_POLICY"; | Control transfer | Executes return "BLOCKED_POLICY"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | case ActionValidationStatus:: | Branch, loop or handler | Controls the following block with case ActionValidationStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 26 | BLOCKED_ALREADY_COVERED: | Statement / continuation | Contributes BLOCKED_ALREADY_COVERED: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | return "BLOCKED_ALREADY_COVERED"; | Control transfer | Executes return "BLOCKED_ALREADY_COVERED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | case ActionValidationStatus:: | Branch, loop or handler | Controls the following block with case ActionValidationStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 30 | BLOCKED_COMMANDS_DISABLED: | Statement / continuation | Contributes BLOCKED_COMMANDS_DISABLED: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | return "BLOCKED_COMMANDS_DISABLED"; | Control transfer | Executes return "BLOCKED_COMMANDS_DISABLED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | case ActionValidationStatus:: | Branch, loop or handler | Controls the following block with case ActionValidationStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 34 | BLOCKED_EXECUTE_NOT_CONFIRMED: | Statement / continuation | Contributes BLOCKED_EXECUTE_NOT_CONFIRMED: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | return "BLOCKED_EXECUTE_NOT_CONFIRMED"; | Control transfer | Executes return "BLOCKED_EXECUTE_NOT_CONFIRMED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | case ActionValidationStatus:: | Branch, loop or handler | Controls the following block with case ActionValidationStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | BLOCKED_SERVICE_UNAVAILABLE: | Statement / continuation | Contributes BLOCKED_SERVICE_UNAVAILABLE: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | return "BLOCKED_SERVICE_UNAVAILABLE"; | Control transfer | Executes return "BLOCKED_SERVICE_UNAVAILABLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | case ActionValidationStatus:: | Branch, loop or handler | Controls the following block with case ActionValidationStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 42 | BLOCKED_MODE_UNKNOWN: | Statement / continuation | Contributes BLOCKED_MODE_UNKNOWN: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | return "BLOCKED_MODE_UNKNOWN"; | Control transfer | Executes return "BLOCKED_MODE_UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | case ActionValidationStatus:: | Branch, loop or handler | Controls the following block with case ActionValidationStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 46 | BLOCKED_MODE_UNACCEPTABLE: | Statement / continuation | Contributes BLOCKED_MODE_UNACCEPTABLE: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | return "BLOCKED_MODE_UNACCEPTABLE"; | Control transfer | Executes return "BLOCKED_MODE_UNACCEPTABLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | case ActionValidationStatus:: | Branch, loop or handler | Controls the following block with case ActionValidationStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 50 | BLOCKED_MISSING_ARTIFACT: | Statement / continuation | Contributes BLOCKED_MISSING_ARTIFACT: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | return "BLOCKED_MISSING_ARTIFACT"; | Control transfer | Executes return "BLOCKED_MISSING_ARTIFACT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | case ActionValidationStatus:: | Branch, loop or handler | Controls the following block with case ActionValidationStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 54 | BLOCKED_MISSING_TID: | Statement / continuation | Contributes BLOCKED_MISSING_TID: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | return "BLOCKED_MISSING_TID"; | Control transfer | Executes return "BLOCKED_MISSING_TID"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | case ActionValidationStatus:: | Branch, loop or handler | Controls the following block with case ActionValidationStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 58 | BLOCKED_CONFIGURATION_UNVERIFIED: | Statement / continuation | Contributes BLOCKED_CONFIGURATION_UNVERIFIED: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | return "BLOCKED_CONFIGURATION_UNVERIFIED"; | Control transfer | Executes return "BLOCKED_CONFIGURATION_UNVERIFIED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 60 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 63 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-158e77ae40bbda"></a>

#### 10.967 Booster_T2/src/core/action_validation_formatter.cpp

- Package and format — · cpp · mode depends on caller. 79 lines.
- Role action validation formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/action_validation_formatter.hpp](part_074.md#f-f92280cbe3eee7).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/action_validation_formatter.hpp"
    2  
    3  #include <sstream>
    4  
    5  namespace booster_t2 {
    6  
    7  std::string
    8  ActionValidationFormatter::toText(
    9      const ActionValidationResult& result) const
   10  {
   11      std::ostringstream out;
   12  
   13      out
   14          << "action="
   15          << extendedActionToString(result.action)
   16          << "\n"
   17  
   18          << "capability_state="
   19          << actionCapabilityStateToString(
   20                 result.capability_state)
   21          << "\n"
   22  
   23          << "status="
   24          << actionValidationStatusToString(
   25                 result.status)
   26          << "\n"
   27  
   28          << "authorized="
   29          << (result.authorized ? "true" : "false")
   30          << "\n"
   31  
   32          << "sdk_method="
   33          << result.sdk_method
   34          << "\n"
   35  
   36          << "reason="
   37          << result.reason
   38          << "\n";
   39  
   40      return out.str();
   41  }
   42  
   43  std::string
   44  ActionValidationFormatter::toJson(
   45      const ActionValidationResult& result) const
   46  {
   47      std::ostringstream out;
   48  
   49      out
   50          << "{"
   51  
   52          << "\"action\":\""
   53          << extendedActionToString(result.action)
   54          << "\","
   55  
   56          << "\"capability_state\":\""
   57          << actionCapabilityStateToString(
   58                 result.capability_state)
   59          << "\","
   60  
   61          << "\"status\":\""
   62          << actionValidationStatusToString(
   63                 result.status)
   64          << "\","
   65  
   66          << "\"authorized\":"
   67          << (result.authorized ? "true" : "false")
   68          << ","
   69  
   70          << "\"sdk_method\":\""
   71          << result.sdk_method
   72          << "\""
   73  
   74          << "}";
   75  
   76      return out.str();
   77  }
   78  
   79  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/action_validation_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/action_validation_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | ActionValidationFormatter::toText( | Call, signature or argument list | Uses ActionValidationFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ActionValidationFormatter::toText |
| 9 | const ActionValidationResult& result) const | Statement / continuation | Contributes const ActionValidationResult& result) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | &lt;&lt; "action=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "action=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | &lt;&lt; extendedActionToString(result.action) | Call, signature or argument list | Uses extendedActionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | extendedActionToString |
| 16 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | &lt;&lt; "capability_state=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "capability_state=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | &lt;&lt; actionCapabilityStateToString( | Call, signature or argument list | Uses actionCapabilityStateToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | actionCapabilityStateToString |
| 20 | result.capability_state) | Statement / continuation | Contributes result.capability_state) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | &lt;&lt; "status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | &lt;&lt; actionValidationStatusToString( | Call, signature or argument list | Uses actionValidationStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | actionValidationStatusToString |
| 25 | result.status) | Statement / continuation | Contributes result.status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | &lt;&lt; "authorized=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "authorized=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | &lt;&lt; (result.authorized ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (result.authorized ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | &lt;&lt; "sdk_method=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "sdk_method=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 | &lt;&lt; result.sdk_method | JSX or markup | Contributes &lt;&lt; result.sdk_method to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | &lt;&lt; "reason=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "reason=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | &lt;&lt; result.reason | JSX or markup | Contributes &lt;&lt; result.reason to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 38 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | ActionValidationFormatter::toJson( | Call, signature or argument list | Uses ActionValidationFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ActionValidationFormatter::toJson |
| 45 | const ActionValidationResult& result) const | Statement / continuation | Contributes const ActionValidationResult& result) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | &lt;&lt; "\\"action\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"action\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 | &lt;&lt; extendedActionToString(result.action) | Call, signature or argument list | Uses extendedActionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | extendedActionToString |
| 54 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | &lt;&lt; "\\"capability_state\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"capability_state\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 | &lt;&lt; actionCapabilityStateToString( | Call, signature or argument list | Uses actionCapabilityStateToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | actionCapabilityStateToString |
| 58 | result.capability_state) | Statement / continuation | Contributes result.capability_state) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | &lt;&lt; "\\"status\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"status\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 62 | &lt;&lt; actionValidationStatusToString( | Call, signature or argument list | Uses actionValidationStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | actionValidationStatusToString |
| 63 | result.status) | Statement / continuation | Contributes result.status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | &lt;&lt; "\\"authorized\\":" | JSX or markup | Contributes &lt;&lt; "\\"authorized\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 67 | &lt;&lt; (result.authorized ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (result.authorized ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 68 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | &lt;&lt; "\\"sdk_method\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"sdk_method\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 71 | &lt;&lt; result.sdk_method | JSX or markup | Contributes &lt;&lt; result.sdk_method to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 72 | &lt;&lt; "\\"" | JSX or markup | Contributes &lt;&lt; "\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 77 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-80f9c9d1406401"></a>

#### 10.968 Booster_T2/src/core/action_validation_service.cpp

- Package and format — · cpp · mode depends on caller. 16 lines.
- Role action validation service — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/action_validation_service.hpp](part_074.md#f-c82f54df7664e7), [Booster_T2/include/booster_t2/action_validator.hpp](part_074.md#f-8e00678f4e6de9).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/action_validation_service.hpp"
    2  
    3  #include "booster_t2/action_validator.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  ActionValidationResult
    8  ActionValidationService::evaluate(
    9      const ActionValidationRequest& request) const
   10  {
   11      ActionValidator validator;
   12  
   13      return validator.validate(request);
   14  }
   15  
   16  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/action_validation_service.hpp" | Preprocessor directive | Applies #include "booster_t2/action_validation_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/action_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/action_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | ActionValidationResult | Statement / continuation | Contributes ActionValidationResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | ActionValidationService::evaluate( | Call, signature or argument list | Uses ActionValidationService::evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ActionValidationService::evaluate |
| 9 | const ActionValidationRequest& request) const | Statement / continuation | Contributes const ActionValidationRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | ActionValidator validator; | Statement / continuation | Contributes ActionValidator validator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | return validator.validate(request); | Control transfer | Executes return validator.validate(request); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 14 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-770a69b168ecde"></a>

#### 10.969 Booster_T2/src/core/action_validation_store.cpp

- Package and format — · cpp · mode depends on caller. 22 lines.
- Role action validation store — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/action_validation_store.hpp](part_074.md#f-b570e5d4696f58).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/action_validation_store.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  void
    6  ActionValidationStore::update(
    7      const ActionValidationResult& result)
    8  {
    9      std::lock_guard<std::mutex> lock(mutex_);
   10  
   11      result_ = result;
   12  }
   13  
   14  ActionValidationResult
   15  ActionValidationStore::snapshot() const
   16  {
   17      std::lock_guard<std::mutex> lock(mutex_);
   18  
   19      return result_;
   20  }
   21  
   22  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/action_validation_store.hpp" | Preprocessor directive | Applies #include "booster_t2/action_validation_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | void | Statement / continuation | Contributes void to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | ActionValidationStore::update( | Call, signature or argument list | Uses ActionValidationStore::update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ActionValidationStore::update |
| 7 | const ActionValidationResult& result) | Statement / continuation | Contributes const ActionValidationResult& result) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | result_ = result; | Assignment / declaration | Sets or initializes state with result_ = result;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | ActionValidationResult | Statement / continuation | Contributes ActionValidationResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | ActionValidationStore::snapshot() const | Call, signature or argument list | Uses ActionValidationStore::snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ActionValidationStore::snapshot |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | return result_; | Control transfer | Executes return result_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-6a6f0c890ab2d8"></a>

#### 10.970 Booster_T2/src/core/action_validator.cpp

- Package and format — · cpp · mode depends on caller. 223 lines.
- Role action validator — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/action_validator.hpp](part_074.md#f-8e00678f4e6de9).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/action_validator.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  ActionValidationResult
    6  ActionValidator::validate(
    7      const ActionValidationRequest& request) const
    8  {
    9      ActionValidationResult result;
   10  
   11      result.action = request.action;
   12  
   13      const auto catalog =
   14          makeT2ExtendedActionCatalog();
   15  
   16      const auto* capability =
   17          findExtendedActionCapability(
   18              catalog,
   19              request.action);
   20  
   21      if (capability == nullptr)
   22      {
   23          result.status =
   24              ActionValidationStatus::
   25                  BLOCKED_UNSUPPORTED_T2;
   26  
   27          result.reason =
   28              "Action not present in T2 capability catalog";
   29  
   30          return result;
   31      }
   32  
   33      result.capability_state =
   34          capability->state;
   35  
   36      result.sdk_method =
   37          capability->sdk_method;
   38  
   39      switch (capability->state)
   40      {
   41          case ActionCapabilityState::
   42              NOT_T2_SUPPORTED:
   43          {
   44              result.status =
   45                  ActionValidationStatus::
   46                      BLOCKED_UNSUPPORTED_T2;
   47  
   48              result.reason =
   49                  "Capability catalog marks action as not supported on T2";
   50  
   51              return result;
   52          }
   53  
   54          case ActionCapabilityState::
   55              EXCLUDED_BY_POLICY:
   56          {
   57              result.status =
   58                  ActionValidationStatus::
   59                      BLOCKED_POLICY;
   60  
   61              result.reason =
   62                  "Action excluded by Booster T2 project architecture";
   63  
   64              return result;
   65          }
   66  
   67          case ActionCapabilityState::
   68              COVERED_OTHER_SECTION:
   69          {
   70              result.status =
   71                  ActionValidationStatus::
   72                      BLOCKED_ALREADY_COVERED;
   73  
   74              result.reason =
   75                  "Action belongs to a dedicated project section";
   76  
   77              return result;
   78          }
   79  
   80          case ActionCapabilityState::
   81              ALREADY_IMPLEMENTED:
   82          case ActionCapabilityState::
   83              T2_SUPPORTED:
   84          case ActionCapabilityState::
   85              T2_SUPPORTED_REQUIRES_ARTIFACT:
   86          case ActionCapabilityState::
   87              CONFIGURATION_DEPENDENT:
   88              break;
   89      }
   90  
   91      if (
   92          !request.hardware_enabled ||
   93          !request.commands_enabled)
   94      {
   95          result.status =
   96              ActionValidationStatus::
   97                  BLOCKED_COMMANDS_DISABLED;
   98  
   99          result.reason =
  100              "Hardware or command execution disabled";
  101  
  102          return result;
  103      }
  104  
  105      if (!request.explicit_execute)
  106      {
  107          result.status =
  108              ActionValidationStatus::
  109                  BLOCKED_EXECUTE_NOT_CONFIRMED;
  110  
  111          result.reason =
  112              "Explicit execute confirmation required";
  113  
  114          return result;
  115      }
  116  
  117      if (!request.service_available)
  118      {
  119          result.status =
  120              ActionValidationStatus::
  121                  BLOCKED_SERVICE_UNAVAILABLE;
  122  
  123          result.reason =
  124              "B1LocoClient service unavailable";
  125  
  126          return result;
  127      }
  128  
  129      if (!request.mode_known)
  130      {
  131          result.status =
  132              ActionValidationStatus::
  133                  BLOCKED_MODE_UNKNOWN;
  134  
  135          result.reason =
  136              "Robot mode has not been confirmed";
  137  
  138          return result;
  139      }
  140  
  141      if (!request.mode_acceptable)
  142      {
  143          result.status =
  144              ActionValidationStatus::
  145                  BLOCKED_MODE_UNACCEPTABLE;
  146  
  147          result.reason =
  148              "Current mode not accepted for requested action";
  149  
  150          return result;
  151      }
  152  
  153      if (
  154          capability->state ==
  155          ActionCapabilityState::
  156              T2_SUPPORTED_REQUIRES_ARTIFACT)
  157      {
  158          if (
  159              request.action ==
  160              ExtendedAction::
  161                  LOAD_CUSTOM_TRAINED_TRAJ &&
  162              !request.artifact_available)
  163          {
  164              result.status =
  165                  ActionValidationStatus::
  166                      BLOCKED_MISSING_ARTIFACT;
  167  
  168              result.reason =
  169                  "Custom trained trajectory artifact required";
  170  
  171              return result;
  172          }
  173  
  174          if (
  175              (
  176                  request.action ==
  177                      ExtendedAction::
  178                          ACTIVATE_CUSTOM_TRAINED_TRAJ ||
  179                  request.action ==
  180                      ExtendedAction::
  181                          UNLOAD_CUSTOM_TRAINED_TRAJ
  182              ) &&
  183              !request.trajectory_id_available)
  184          {
  185              result.status =
  186                  ActionValidationStatus::
  187                      BLOCKED_MISSING_TID;
  188  
  189              result.reason =
  190                  "Service-assigned trajectory ID required";
  191  
  192              return result;
  193          }
  194      }
  195  
  196      if (
  197          capability->state ==
  198              ActionCapabilityState::
  199                  CONFIGURATION_DEPENDENT &&
  200          !request.configuration_verified)
  201      {
  202          result.status =
  203              ActionValidationStatus::
  204                  BLOCKED_CONFIGURATION_UNVERIFIED;
  205  
  206          result.reason =
  207              "Underlying factory motion/configuration not verified";
  208  
  209          return result;
  210      }
  211  
  212      result.status =
  213          ActionValidationStatus::AUTHORIZED;
  214  
  215      result.authorized = true;
  216  
  217      result.reason =
  218          "Action request passed application validation";
  219  
  220      return result;
  221  }
  222  
  223  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/action_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/action_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | ActionValidationResult | Statement / continuation | Contributes ActionValidationResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | ActionValidator::validate( | Call, signature or argument list | Uses ActionValidator::validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ActionValidator::validate |
| 7 | const ActionValidationRequest& request) const | Statement / continuation | Contributes const ActionValidationRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | ActionValidationResult result; | Statement / continuation | Contributes ActionValidationResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | result.action = request.action; | Assignment / declaration | Sets or initializes state with result.action = request.action;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | const auto catalog = | Statement / continuation | Contributes const auto catalog = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | makeT2ExtendedActionCatalog(); | Call, signature or argument list | Uses makeT2ExtendedActionCatalog in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | makeT2ExtendedActionCatalog |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | const auto* capability = | Statement / continuation | Contributes const auto* capability = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | findExtendedActionCapability( | Call, signature or argument list | Uses findExtendedActionCapability in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | findExtendedActionCapability |
| 18 | catalog, | Statement / continuation | Contributes catalog, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | request.action); | Statement / continuation | Contributes request.action); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | if (capability == nullptr) | Branch, loop or handler | Controls the following block with if (capability == nullptr). | Can change which calls and state updates execute. | Enclosing implementation |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | ActionValidationStatus:: | Statement / continuation | Contributes ActionValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | BLOCKED_UNSUPPORTED_T2; | Statement / continuation | Contributes BLOCKED_UNSUPPORTED_T2; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | "Action not present in T2 capability catalog"; | Statement / continuation | Contributes "Action not present in T2 capability catalog"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 31 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | result.capability_state = | Statement / continuation | Contributes result.capability_state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | capability-&gt;state; | Statement / continuation | Contributes capability-&gt;state; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | result.sdk_method = | Statement / continuation | Contributes result.sdk_method = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | capability-&gt;sdk_method; | Statement / continuation | Contributes capability-&gt;sdk_method; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | switch (capability-&gt;state) | Branch, loop or handler | Controls the following block with switch (capability-&gt;state). | Can change which calls and state updates execute. | Enclosing implementation |
| 40 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | case ActionCapabilityState:: | Branch, loop or handler | Controls the following block with case ActionCapabilityState::. | Can change which calls and state updates execute. | Enclosing implementation |
| 42 | NOT_T2_SUPPORTED: | Statement / continuation | Contributes NOT_T2_SUPPORTED: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | ActionValidationStatus:: | Statement / continuation | Contributes ActionValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | BLOCKED_UNSUPPORTED_T2; | Statement / continuation | Contributes BLOCKED_UNSUPPORTED_T2; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | "Capability catalog marks action as not supported on T2"; | Statement / continuation | Contributes "Capability catalog marks action as not supported on T2"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | case ActionCapabilityState:: | Branch, loop or handler | Controls the following block with case ActionCapabilityState::. | Can change which calls and state updates execute. | Enclosing implementation |
| 55 | EXCLUDED_BY_POLICY: | Statement / continuation | Contributes EXCLUDED_BY_POLICY: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | ActionValidationStatus:: | Statement / continuation | Contributes ActionValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | BLOCKED_POLICY; | Statement / continuation | Contributes BLOCKED_POLICY; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | "Action excluded by Booster T2 project architecture"; | Statement / continuation | Contributes "Action excluded by Booster T2 project architecture"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | case ActionCapabilityState:: | Branch, loop or handler | Controls the following block with case ActionCapabilityState::. | Can change which calls and state updates execute. | Enclosing implementation |
| 68 | COVERED_OTHER_SECTION: | Statement / continuation | Contributes COVERED_OTHER_SECTION: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | ActionValidationStatus:: | Statement / continuation | Contributes ActionValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | BLOCKED_ALREADY_COVERED; | Statement / continuation | Contributes BLOCKED_ALREADY_COVERED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | "Action belongs to a dedicated project section"; | Statement / continuation | Contributes "Action belongs to a dedicated project section"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 78 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | case ActionCapabilityState:: | Branch, loop or handler | Controls the following block with case ActionCapabilityState::. | Can change which calls and state updates execute. | Enclosing implementation |
| 81 | ALREADY_IMPLEMENTED: | Statement / continuation | Contributes ALREADY_IMPLEMENTED: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | case ActionCapabilityState:: | Branch, loop or handler | Controls the following block with case ActionCapabilityState::. | Can change which calls and state updates execute. | Enclosing implementation |
| 83 | T2_SUPPORTED: | Statement / continuation | Contributes T2_SUPPORTED: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | case ActionCapabilityState:: | Branch, loop or handler | Controls the following block with case ActionCapabilityState::. | Can change which calls and state updates execute. | Enclosing implementation |
| 85 | T2_SUPPORTED_REQUIRES_ARTIFACT: | Statement / continuation | Contributes T2_SUPPORTED_REQUIRES_ARTIFACT: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | case ActionCapabilityState:: | Branch, loop or handler | Controls the following block with case ActionCapabilityState::. | Can change which calls and state updates execute. | Enclosing implementation |
| 87 | CONFIGURATION_DEPENDENT: | Statement / continuation | Contributes CONFIGURATION_DEPENDENT: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 89 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 92 | !request.hardware_enabled \|\| | Statement / continuation | Contributes !request.hardware_enabled \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | !request.commands_enabled) | Statement / continuation | Contributes !request.commands_enabled) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | ActionValidationStatus:: | Statement / continuation | Contributes ActionValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | BLOCKED_COMMANDS_DISABLED; | Statement / continuation | Contributes BLOCKED_COMMANDS_DISABLED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | "Hardware or command execution disabled"; | Statement / continuation | Contributes "Hardware or command execution disabled"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 103 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | if (!request.explicit_execute) | Branch, loop or handler | Controls the following block with if (!request.explicit_execute). | Can change which calls and state updates execute. | Enclosing implementation |
| 106 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | ActionValidationStatus:: | Statement / continuation | Contributes ActionValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | BLOCKED_EXECUTE_NOT_CONFIRMED; | Statement / continuation | Contributes BLOCKED_EXECUTE_NOT_CONFIRMED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | "Explicit execute confirmation required"; | Statement / continuation | Contributes "Explicit execute confirmation required"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 115 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | if (!request.service_available) | Branch, loop or handler | Controls the following block with if (!request.service_available). | Can change which calls and state updates execute. | Enclosing implementation |
| 118 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | ActionValidationStatus:: | Statement / continuation | Contributes ActionValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | BLOCKED_SERVICE_UNAVAILABLE; | Statement / continuation | Contributes BLOCKED_SERVICE_UNAVAILABLE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | "B1LocoClient service unavailable"; | Statement / continuation | Contributes "B1LocoClient service unavailable"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 127 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | if (!request.mode_known) | Branch, loop or handler | Controls the following block with if (!request.mode_known). | Can change which calls and state updates execute. | Enclosing implementation |
| 130 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | ActionValidationStatus:: | Statement / continuation | Contributes ActionValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | BLOCKED_MODE_UNKNOWN; | Statement / continuation | Contributes BLOCKED_MODE_UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | "Robot mode has not been confirmed"; | Statement / continuation | Contributes "Robot mode has not been confirmed"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 139 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | if (!request.mode_acceptable) | Branch, loop or handler | Controls the following block with if (!request.mode_acceptable). | Can change which calls and state updates execute. | Enclosing implementation |
| 142 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 143 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | ActionValidationStatus:: | Statement / continuation | Contributes ActionValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | BLOCKED_MODE_UNACCEPTABLE; | Statement / continuation | Contributes BLOCKED_MODE_UNACCEPTABLE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | "Current mode not accepted for requested action"; | Statement / continuation | Contributes "Current mode not accepted for requested action"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 151 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 154 | capability-&gt;state == | Statement / continuation | Contributes capability-&gt;state == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | ActionCapabilityState:: | Statement / continuation | Contributes ActionCapabilityState:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | T2_SUPPORTED_REQUIRES_ARTIFACT) | Statement / continuation | Contributes T2_SUPPORTED_REQUIRES_ARTIFACT) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 159 | request.action == | Statement / continuation | Contributes request.action == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | ExtendedAction:: | Statement / continuation | Contributes ExtendedAction:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 | LOAD_CUSTOM_TRAINED_TRAJ && | Statement / continuation | Contributes LOAD_CUSTOM_TRAINED_TRAJ && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | !request.artifact_available) | Statement / continuation | Contributes !request.artifact_available) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 164 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | ActionValidationStatus:: | Statement / continuation | Contributes ActionValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | BLOCKED_MISSING_ARTIFACT; | Statement / continuation | Contributes BLOCKED_MISSING_ARTIFACT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | "Custom trained trajectory artifact required"; | Statement / continuation | Contributes "Custom trained trajectory artifact required"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 172 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 175 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 | request.action == | Statement / continuation | Contributes request.action == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | ExtendedAction:: | Statement / continuation | Contributes ExtendedAction:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | ACTIVATE_CUSTOM_TRAINED_TRAJ \|\| | Statement / continuation | Contributes ACTIVATE_CUSTOM_TRAINED_TRAJ \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | request.action == | Statement / continuation | Contributes request.action == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | ExtendedAction:: | Statement / continuation | Contributes ExtendedAction:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | UNLOAD_CUSTOM_TRAINED_TRAJ | Statement / continuation | Contributes UNLOAD_CUSTOM_TRAINED_TRAJ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | ) && | Statement / continuation | Contributes ) && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | !request.trajectory_id_available) | Statement / continuation | Contributes !request.trajectory_id_available) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 185 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | ActionValidationStatus:: | Statement / continuation | Contributes ActionValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | BLOCKED_MISSING_TID; | Statement / continuation | Contributes BLOCKED_MISSING_TID; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | "Service-assigned trajectory ID required"; | Statement / continuation | Contributes "Service-assigned trajectory ID required"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 193 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 197 | capability-&gt;state == | Statement / continuation | Contributes capability-&gt;state == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | ActionCapabilityState:: | Statement / continuation | Contributes ActionCapabilityState:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | CONFIGURATION_DEPENDENT && | Statement / continuation | Contributes CONFIGURATION_DEPENDENT && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | !request.configuration_verified) | Statement / continuation | Contributes !request.configuration_verified) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 202 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | ActionValidationStatus:: | Statement / continuation | Contributes ActionValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 | BLOCKED_CONFIGURATION_UNVERIFIED; | Statement / continuation | Contributes BLOCKED_CONFIGURATION_UNVERIFIED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 | "Underlying factory motion/configuration not verified"; | Statement / continuation | Contributes "Underlying factory motion/configuration not verified"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 210 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | ActionValidationStatus::AUTHORIZED; | Statement / continuation | Contributes ActionValidationStatus::AUTHORIZED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 | result.authorized = true; | Assignment / declaration | Sets or initializes state with result.authorized = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | "Action request passed application validation"; | Statement / continuation | Contributes "Action request passed application validation"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 221 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-dbf8449a6ae943"></a>

#### 10.971 Booster_T2/src/core/application.cpp

- Package and format — · cpp · mode depends on caller. 150 lines.
- Role application — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/application.hpp](part_074.md#f-c5b00b3181e157), [Booster_T2/include/booster_t2/booster_sdk_robot.hpp](part_075.md#f-b37410d3f4cd2b), [Booster_T2/include/booster_t2/mock_robot.hpp](part_076.md#f-4cd4ad8c36087e).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/application.hpp"
    2  
    3  #include <memory>
    4  
    5  #include "booster_t2/booster_sdk_robot.hpp"
    6  #include "booster_t2/mock_robot.hpp"
    7  
    8  namespace booster_t2 {
    9  
   10  const char* toString(
   11      StartupStatus status)
   12  {
   13      switch (status)
   14      {
   15          case StartupStatus::READY:
   16              return "READY";
   17  
   18          case StartupStatus::HARDWARE_PENDING:
   19              return "HARDWARE_PENDING";
   20  
   21          case StartupStatus::COMMAND_PROFILE_BLOCKED:
   22              return "COMMAND_PROFILE_BLOCKED";
   23  
   24          case StartupStatus::CONFIG_ERROR:
   25              return "CONFIG_ERROR";
   26  
   27          case StartupStatus::INITIALIZATION_ERROR:
   28              return "INITIALIZATION_ERROR";
   29      }
   30  
   31      return "UNKNOWN";
   32  }
   33  
   34  ApplicationContext ApplicationFactory::create(
   35      const ProfileConfig& config) const
   36  {
   37      ApplicationContext context;
   38  
   39      context.profile = config.profile;
   40      context.config = config;
   41  
   42      /*
   43       * MOCK
   44       *
   45       * Fully available during development.
   46       */
   47      if (
   48          config.profile ==
   49          StartupProfile::MOCK)
   50      {
   51          auto robot =
   52              std::make_unique<MockRobot>();
   53  
   54          if (!robot->initialize(config.robot))
   55          {
   56              context.status =
   57                  StartupStatus::INITIALIZATION_ERROR;
   58  
   59              context.message =
   60                  "MockRobot initialization failed";
   61  
   62              return context;
   63          }
   64  
   65          context.command =
   66              dynamic_cast<CommandInterface*>(
   67                  robot.get());
   68  
   69          context.robot =
   70              std::move(robot);
   71  
   72          context.status =
   73              StartupStatus::READY;
   74  
   75          context.message =
   76              "Mock backend initialized";
   77  
   78          return context;
   79      }
   80  
   81      /*
   82       * REAL READ-ONLY
   83       *
   84       * We recognize the profile, but we intentionally
   85       * do NOT initialize Booster DDS because no physical
   86       * T2 is currently available.
   87       */
   88      if (
   89          config.profile ==
   90          StartupProfile::REAL_READONLY)
   91      {
   92          auto robot =
   93              std::make_unique<BoosterSdkRobot>();
   94  
   95          /*
   96           * Do NOT call robot->initialize() yet.
   97           *
   98           * Current BoosterSdkRobot initialization with
   99           * enable_hardware=true is intentionally the
  100           * hardware-pending path.
  101           */
  102  
  103          context.command =
  104              dynamic_cast<CommandInterface*>(
  105                  robot.get());
  106  
  107          context.robot =
  108              std::move(robot);
  109  
  110          context.status =
  111              StartupStatus::HARDWARE_PENDING;
  112  
  113          context.message =
  114              "Physical Booster T2 required for real-readonly startup";
  115  
  116          return context;
  117      }
  118  
  119      /*
  120       * REAL COMMAND
  121       *
  122       * Stronger gate:
  123       *
  124       * this profile must not even initialize the real
  125       * robot backend until physical read-only validation
  126       * has passed.
  127       */
  128      if (
  129          config.profile ==
  130          StartupProfile::REAL_COMMAND)
  131      {
  132          context.status =
  133              StartupStatus::COMMAND_PROFILE_BLOCKED;
  134  
  135          context.message =
  136              "real-command is blocked until physical Booster T2 validation";
  137  
  138          return context;
  139      }
  140  
  141      context.status =
  142          StartupStatus::CONFIG_ERROR;
  143  
  144      context.message =
  145          "Unknown startup profile";
  146  
  147      return context;
  148  }
  149  
  150  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/application.hpp" | Preprocessor directive | Applies #include "booster_t2/application.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;memory&gt; | Preprocessor directive | Applies #include &lt;memory&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/booster_sdk_robot.hpp" | Preprocessor directive | Applies #include "booster_t2/booster_sdk_robot.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/mock_robot.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_robot.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | const char* toString( | Call, signature or argument list | Uses toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toString |
| 11 | StartupStatus status) | Statement / continuation | Contributes StartupStatus status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | switch (status) | Branch, loop or handler | Controls the following block with switch (status). | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | case StartupStatus::READY: | Branch, loop or handler | Controls the following block with case StartupStatus::READY:. | Can change which calls and state updates execute. | Enclosing implementation |
| 16 | return "READY"; | Control transfer | Executes return "READY"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | case StartupStatus::HARDWARE_PENDING: | Branch, loop or handler | Controls the following block with case StartupStatus::HARDWARE_PENDING:. | Can change which calls and state updates execute. | Enclosing implementation |
| 19 | return "HARDWARE_PENDING"; | Control transfer | Executes return "HARDWARE_PENDING"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | case StartupStatus::COMMAND_PROFILE_BLOCKED: | Branch, loop or handler | Controls the following block with case StartupStatus::COMMAND_PROFILE_BLOCKED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 22 | return "COMMAND_PROFILE_BLOCKED"; | Control transfer | Executes return "COMMAND_PROFILE_BLOCKED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | case StartupStatus::CONFIG_ERROR: | Branch, loop or handler | Controls the following block with case StartupStatus::CONFIG_ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 25 | return "CONFIG_ERROR"; | Control transfer | Executes return "CONFIG_ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | case StartupStatus::INITIALIZATION_ERROR: | Branch, loop or handler | Controls the following block with case StartupStatus::INITIALIZATION_ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 28 | return "INITIALIZATION_ERROR"; | Control transfer | Executes return "INITIALIZATION_ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 29 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 32 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | ApplicationContext ApplicationFactory::create( | Call, signature or argument list | Uses ApplicationFactory::create in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApplicationFactory::create |
| 35 | const ProfileConfig& config) const | Statement / continuation | Contributes const ProfileConfig& config) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | ApplicationContext context; | Statement / continuation | Contributes ApplicationContext context; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | context.profile = config.profile; | Assignment / declaration | Sets or initializes state with context.profile = config.profile;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | context.config = config; | Assignment / declaration | Sets or initializes state with context.config = config;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | * MOCK | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | * Fully available during development. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 46 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 47 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 48 | config.profile == | Statement / continuation | Contributes config.profile == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | StartupProfile::MOCK) | Statement / continuation | Contributes StartupProfile::MOCK) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | auto robot = | Statement / continuation | Contributes auto robot = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | std::make_unique&lt;MockRobot&gt;(); | Call, signature or argument list | Uses MockRobot&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockRobot&gt; |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | if (!robot-&gt;initialize(config.robot)) | Branch, loop or handler | Controls the following block with if (!robot-&gt;initialize(config.robot)). | Can change which calls and state updates execute. | Enclosing implementation |
| 55 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | context.status = | Statement / continuation | Contributes context.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | StartupStatus::INITIALIZATION_ERROR; | Statement / continuation | Contributes StartupStatus::INITIALIZATION_ERROR; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | context.message = | Statement / continuation | Contributes context.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | "MockRobot initialization failed"; | Statement / continuation | Contributes "MockRobot initialization failed"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | return context; | Control transfer | Executes return context; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 63 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | context.command = | Statement / continuation | Contributes context.command = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | dynamic_cast&lt;CommandInterface*&gt;( | Call, signature or argument list | Uses &gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt; |
| 67 | robot.get()); | Call, signature or argument list | Uses robot.get in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | robot.get |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | context.robot = | Statement / continuation | Contributes context.robot = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | std::move(robot); | Call, signature or argument list | Uses std::move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::move |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | context.status = | Statement / continuation | Contributes context.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | StartupStatus::READY; | Statement / continuation | Contributes StartupStatus::READY; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | context.message = | Statement / continuation | Contributes context.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | "Mock backend initialized"; | Statement / continuation | Contributes "Mock backend initialized"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | return context; | Control transfer | Executes return context; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 79 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 | * REAL READ-ONLY | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 83 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | * We recognize the profile, but we intentionally | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 85 | * do NOT initialize Booster DDS because no physical | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 86 | * T2 is currently available. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 87 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 88 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 89 | config.profile == | Statement / continuation | Contributes config.profile == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | StartupProfile::REAL_READONLY) | Statement / continuation | Contributes StartupProfile::REAL_READONLY) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 | auto robot = | Statement / continuation | Contributes auto robot = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | std::make_unique&lt;BoosterSdkRobot&gt;(); | Call, signature or argument list | Uses BoosterSdkRobot&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterSdkRobot&gt; |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 96 | * Do NOT call robot-&gt;initialize() yet. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 97 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | * Current BoosterSdkRobot initialization with | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 99 | * enable_hardware=true is intentionally the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 100 | * hardware-pending path. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 101 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | context.command = | Statement / continuation | Contributes context.command = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | dynamic_cast&lt;CommandInterface*&gt;( | Call, signature or argument list | Uses &gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt; |
| 105 | robot.get()); | Call, signature or argument list | Uses robot.get in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | robot.get |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | context.robot = | Statement / continuation | Contributes context.robot = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | std::move(robot); | Call, signature or argument list | Uses std::move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::move |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | context.status = | Statement / continuation | Contributes context.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | StartupStatus::HARDWARE_PENDING; | Statement / continuation | Contributes StartupStatus::HARDWARE_PENDING; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | context.message = | Statement / continuation | Contributes context.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | "Physical Booster T2 required for real-readonly startup"; | Statement / continuation | Contributes "Physical Booster T2 required for real-readonly startup"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | return context; | Control transfer | Executes return context; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 117 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 120 | * REAL COMMAND | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 121 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | * Stronger gate: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 123 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | * this profile must not even initialize the real | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 125 | * robot backend until physical read-only validation | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 126 | * has passed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 127 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 128 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 129 | config.profile == | Statement / continuation | Contributes config.profile == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | StartupProfile::REAL_COMMAND) | Statement / continuation | Contributes StartupProfile::REAL_COMMAND) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 | context.status = | Statement / continuation | Contributes context.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | StartupStatus::COMMAND_PROFILE_BLOCKED; | Statement / continuation | Contributes StartupStatus::COMMAND_PROFILE_BLOCKED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | context.message = | Statement / continuation | Contributes context.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | "real-command is blocked until physical Booster T2 validation"; | Statement / continuation | Contributes "real-command is blocked until physical Booster T2 validation"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | return context; | Control transfer | Executes return context; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 139 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | context.status = | Statement / continuation | Contributes context.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | StartupStatus::CONFIG_ERROR; | Statement / continuation | Contributes StartupStatus::CONFIG_ERROR; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | context.message = | Statement / continuation | Contributes context.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | "Unknown startup profile"; | Statement / continuation | Contributes "Unknown startup profile"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | return context; | Control transfer | Executes return context; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 148 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-6e2c307c748d59"></a>

#### 10.972 Booster_T2/src/core/application_state_formatter.cpp

- Package and format — · cpp · mode depends on caller. 132 lines.
- Role application state formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/application_state_formatter.hpp](part_074.md#f-296e857018250d).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/application_state_formatter.hpp"
    2  
    3  #include <sstream>
    4  
    5  
    6  namespace booster_t2
    7  {
    8  
    9  
   10  namespace
   11  {
   12  
   13  
   14  std::string EscapeJson(
   15      const std::string& input
   16  )
   17  {
   18      std::ostringstream out;
   19  
   20  
   21      for(const char c : input)
   22      {
   23          switch(c)
   24          {
   25              case '\\':
   26                  out << "\\\\";
   27                  break;
   28  
   29              case '"':
   30                  out << "\\\"";
   31                  break;
   32  
   33              case '\n':
   34                  out << "\\n";
   35                  break;
   36  
   37              case '\r':
   38                  out << "\\r";
   39                  break;
   40  
   41              case '\t':
   42                  out << "\\t";
   43                  break;
   44  
   45              default:
   46                  out << c;
   47                  break;
   48          }
   49      }
   50  
   51  
   52      return out.str();
   53  }
   54  
   55  
   56  }
   57  
   58  
   59  std::string
   60  ApplicationStateFormatter::FormatState(
   61      const ApplicationStateMachine& machine
   62  )
   63  {
   64      std::ostringstream out;
   65  
   66  
   67      out
   68          << "{"
   69          << "\"state\":\""
   70          << ApplicationStateMachine::StateName(
   71                 machine.State())
   72          << "\","
   73          << "\"terminal\":"
   74          << (
   75              machine.IsTerminal()
   76                  ? "true"
   77                  : "false"
   78             )
   79          << ","
   80          << "\"last_reason\":\""
   81          << EscapeJson(
   82                 machine.LastReason())
   83          << "\","
   84          << "\"transition_count\":"
   85          << machine.History().size()
   86          << "}";
   87  
   88  
   89      return out.str();
   90  }
   91  
   92  
   93  std::string
   94  ApplicationStateFormatter::FormatTransition(
   95      const ApplicationTransition& transition
   96  )
   97  {
   98      std::ostringstream out;
   99  
  100  
  101      out
  102          << "{"
  103          << "\"sequence\":"
  104          << transition.sequence
  105          << ","
  106          << "\"from\":\""
  107          << ApplicationStateMachine::StateName(
  108                 transition.from)
  109          << "\","
  110          << "\"to\":\""
  111          << ApplicationStateMachine::StateName(
  112                 transition.to)
  113          << "\","
  114          << "\"accepted\":"
  115          << (
  116              transition.accepted
  117                  ? "true"
  118                  : "false"
  119             )
  120          << ","
  121          << "\"reason\":\""
  122          << EscapeJson(
  123                 transition.reason)
  124          << "\""
  125          << "}";
  126  
  127  
  128      return out.str();
  129  }
  130  
  131  
  132  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/application_state_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/application_state_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 | Type, namespace or function declaration | Introduces namespace booster_t2. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | namespace | Statement / continuation | Contributes namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | std::string EscapeJson( | Call, signature or argument list | Uses EscapeJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | EscapeJson |
| 15 | const std::string& input | Statement / continuation | Contributes const std::string& input to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | for(const char c : input) | Branch, loop or handler | Controls the following block with for(const char c : input). | Can change which calls and state updates execute. | Enclosing implementation |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | switch(c) | Branch, loop or handler | Controls the following block with switch(c). | Can change which calls and state updates execute. | Enclosing implementation |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | case '\\\\': | Branch, loop or handler | Controls the following block with case '\\\\':. | Can change which calls and state updates execute. | Enclosing implementation |
| 26 | out &lt;&lt; "\\\\\\\\"; | Statement / continuation | Contributes out &lt;&lt; "\\\\\\\\"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | case '"': | Branch, loop or handler | Controls the following block with case '"':. | Can change which calls and state updates execute. | Enclosing implementation |
| 30 | out &lt;&lt; "\\\\\\""; | Statement / continuation | Contributes out &lt;&lt; "\\\\\\""; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | case '\\n': | Branch, loop or handler | Controls the following block with case '\\n':. | Can change which calls and state updates execute. | Enclosing implementation |
| 34 | out &lt;&lt; "\\\\n"; | Statement / continuation | Contributes out &lt;&lt; "\\\\n"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | case '\\r': | Branch, loop or handler | Controls the following block with case '\\r':. | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | out &lt;&lt; "\\\\r"; | Statement / continuation | Contributes out &lt;&lt; "\\\\r"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | case '\\t': | Branch, loop or handler | Controls the following block with case '\\t':. | Can change which calls and state updates execute. | Enclosing implementation |
| 42 | out &lt;&lt; "\\\\t"; | Statement / continuation | Contributes out &lt;&lt; "\\\\t"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | default: | Statement / continuation | Contributes default: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | out &lt;&lt; c; | Statement / continuation | Contributes out &lt;&lt; c; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | ApplicationStateFormatter::FormatState( | Call, signature or argument list | Uses ApplicationStateFormatter::FormatState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApplicationStateFormatter::FormatState |
| 61 | const ApplicationStateMachine& machine | Statement / continuation | Contributes const ApplicationStateMachine& machine to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 | &lt;&lt; "\\"state\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"state\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 70 | &lt;&lt; ApplicationStateMachine::StateName( | Call, signature or argument list | Uses ApplicationStateMachine::StateName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApplicationStateMachine::StateName |
| 71 | machine.State()) | Call, signature or argument list | Uses machine.State in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.State |
| 72 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 | &lt;&lt; "\\"terminal\\":" | JSX or markup | Contributes &lt;&lt; "\\"terminal\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 74 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 75 | machine.IsTerminal() | Call, signature or argument list | Uses machine.IsTerminal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.IsTerminal |
| 76 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | : "false" | Statement / continuation | Contributes : "false" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 | &lt;&lt; "\\"last_reason\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"last_reason\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 | &lt;&lt; EscapeJson( | Call, signature or argument list | Uses EscapeJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | EscapeJson |
| 82 | machine.LastReason()) | Call, signature or argument list | Uses machine.LastReason in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.LastReason |
| 83 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 | &lt;&lt; "\\"transition_count\\":" | JSX or markup | Contributes &lt;&lt; "\\"transition_count\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 | &lt;&lt; machine.History().size() | Call, signature or argument list | Uses machine.History in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.History |
| 86 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 90 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | ApplicationStateFormatter::FormatTransition( | Call, signature or argument list | Uses ApplicationStateFormatter::FormatTransition in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApplicationStateFormatter::FormatTransition |
| 95 | const ApplicationTransition& transition | Statement / continuation | Contributes const ApplicationTransition& transition to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 103 | &lt;&lt; "\\"sequence\\":" | JSX or markup | Contributes &lt;&lt; "\\"sequence\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 | &lt;&lt; transition.sequence | JSX or markup | Contributes &lt;&lt; transition.sequence to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 105 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 | &lt;&lt; "\\"from\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"from\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 | &lt;&lt; ApplicationStateMachine::StateName( | Call, signature or argument list | Uses ApplicationStateMachine::StateName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApplicationStateMachine::StateName |
| 108 | transition.from) | Statement / continuation | Contributes transition.from) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 | &lt;&lt; "\\"to\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"to\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 | &lt;&lt; ApplicationStateMachine::StateName( | Call, signature or argument list | Uses ApplicationStateMachine::StateName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApplicationStateMachine::StateName |
| 112 | transition.to) | Statement / continuation | Contributes transition.to) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 | &lt;&lt; "\\"accepted\\":" | JSX or markup | Contributes &lt;&lt; "\\"accepted\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 | transition.accepted | Statement / continuation | Contributes transition.accepted to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | : "false" | Statement / continuation | Contributes : "false" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 121 | &lt;&lt; "\\"reason\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"reason\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 | &lt;&lt; EscapeJson( | Call, signature or argument list | Uses EscapeJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | EscapeJson |
| 123 | transition.reason) | Statement / continuation | Contributes transition.reason) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | &lt;&lt; "\\"" | JSX or markup | Contributes &lt;&lt; "\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 125 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 129 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-fb7346da24f20f"></a>

#### 10.973 Booster_T2/src/core/application_state_machine.cpp

- Package and format — · cpp · mode depends on caller. 289 lines.
- Role application state machine — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/application_state_machine.hpp](part_074.md#f-e23360e979be6c).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/application_state_machine.hpp"
    2  
    3  
    4  namespace booster_t2
    5  {
    6  
    7  
    8  ApplicationStateMachine::
    9  ApplicationStateMachine()
   10  {
   11      last_reason_ =
   12          "INITIALIZED";
   13  }
   14  
   15  
   16  ApplicationState
   17  ApplicationStateMachine::State() const
   18  {
   19      return state_;
   20  }
   21  
   22  
   23  bool
   24  ApplicationStateMachine::TransitionTo(
   25      ApplicationState target,
   26      const std::string& reason
   27  )
   28  {
   29      const ApplicationState previous =
   30          state_;
   31  
   32  
   33      if(previous == target)
   34      {
   35          const std::string message =
   36              reason.empty()
   37                  ? "STATE_UNCHANGED"
   38                  : reason;
   39  
   40          last_reason_ =
   41              message;
   42  
   43          RecordTransition(
   44              previous,
   45              target,
   46              true,
   47              message);
   48  
   49          return true;
   50      }
   51  
   52  
   53      if(
   54          !IsTransitionAllowed(
   55              previous,
   56              target))
   57      {
   58          const std::string message =
   59              reason.empty()
   60                  ? "TRANSITION_NOT_ALLOWED"
   61                  : reason;
   62  
   63          last_reason_ =
   64              message;
   65  
   66          RecordTransition(
   67              previous,
   68              target,
   69              false,
   70              message);
   71  
   72          return false;
   73      }
   74  
   75  
   76      state_ =
   77          target;
   78  
   79  
   80      const std::string message =
   81          reason.empty()
   82              ? "TRANSITION_ACCEPTED"
   83              : reason;
   84  
   85  
   86      last_reason_ =
   87          message;
   88  
   89  
   90      RecordTransition(
   91          previous,
   92          target,
   93          true,
   94          message);
   95  
   96  
   97      return true;
   98  }
   99  
  100  
  101  bool
  102  ApplicationStateMachine::Reset()
  103  {
  104      const ApplicationState previous =
  105          state_;
  106  
  107  
  108      state_ =
  109          ApplicationState::STARTUP;
  110  
  111  
  112      last_reason_ =
  113          "RESET";
  114  
  115  
  116      RecordTransition(
  117          previous,
  118          ApplicationState::STARTUP,
  119          true,
  120          last_reason_);
  121  
  122  
  123      return true;
  124  }
  125  
  126  
  127  bool
  128  ApplicationStateMachine::IsTerminal() const
  129  {
  130      return
  131          state_ ==
  132          ApplicationState::SHUTDOWN;
  133  }
  134  
  135  
  136  const std::string&
  137  ApplicationStateMachine::LastReason() const
  138  {
  139      return last_reason_;
  140  }
  141  
  142  
  143  const std::vector<ApplicationTransition>&
  144  ApplicationStateMachine::History() const
  145  {
  146      return history_;
  147  }
  148  
  149  
  150  bool
  151  ApplicationStateMachine::IsTransitionAllowed(
  152      ApplicationState from,
  153      ApplicationState to
  154  )
  155  {
  156      switch(from)
  157      {
  158          case ApplicationState::STARTUP:
  159  
  160              return
  161                  to == ApplicationState::IDLE ||
  162                  to == ApplicationState::ERROR ||
  163                  to == ApplicationState::SHUTDOWN;
  164  
  165  
  166          case ApplicationState::IDLE:
  167  
  168              return
  169                  to == ApplicationState::READY ||
  170                  to == ApplicationState::ERROR ||
  171                  to == ApplicationState::SHUTDOWN;
  172  
  173  
  174          case ApplicationState::READY:
  175  
  176              return
  177                  to == ApplicationState::IDLE ||
  178                  to == ApplicationState::ACTIVE ||
  179                  to == ApplicationState::ERROR ||
  180                  to == ApplicationState::SHUTDOWN;
  181  
  182  
  183          case ApplicationState::ACTIVE:
  184  
  185              return
  186                  to == ApplicationState::READY ||
  187                  to == ApplicationState::PAUSED ||
  188                  to == ApplicationState::ERROR ||
  189                  to == ApplicationState::SHUTDOWN;
  190  
  191  
  192          case ApplicationState::PAUSED:
  193  
  194              return
  195                  to == ApplicationState::ACTIVE ||
  196                  to == ApplicationState::READY ||
  197                  to == ApplicationState::IDLE ||
  198                  to == ApplicationState::ERROR ||
  199                  to == ApplicationState::SHUTDOWN;
  200  
  201  
  202          case ApplicationState::ERROR:
  203  
  204              return
  205                  to == ApplicationState::IDLE ||
  206                  to == ApplicationState::SHUTDOWN;
  207  
  208  
  209          case ApplicationState::SHUTDOWN:
  210  
  211              return false;
  212      }
  213  
  214  
  215      return false;
  216  }
  217  
  218  
  219  const char*
  220  ApplicationStateMachine::StateName(
  221      ApplicationState state
  222  )
  223  {
  224      switch(state)
  225      {
  226          case ApplicationState::STARTUP:
  227              return "STARTUP";
  228  
  229          case ApplicationState::IDLE:
  230              return "IDLE";
  231  
  232          case ApplicationState::READY:
  233              return "READY";
  234  
  235          case ApplicationState::ACTIVE:
  236              return "ACTIVE";
  237  
  238          case ApplicationState::PAUSED:
  239              return "PAUSED";
  240  
  241          case ApplicationState::ERROR:
  242              return "ERROR";
  243  
  244          case ApplicationState::SHUTDOWN:
  245              return "SHUTDOWN";
  246      }
  247  
  248  
  249      return "UNKNOWN";
  250  }
  251  
  252  
  253  void
  254  ApplicationStateMachine::RecordTransition(
  255      ApplicationState from,
  256      ApplicationState to,
  257      bool accepted,
  258      const std::string& reason
  259  )
  260  {
  261      ApplicationTransition transition;
  262  
  263  
  264      transition.sequence =
  265          ++transition_sequence_;
  266  
  267  
  268      transition.from =
  269          from;
  270  
  271  
  272      transition.to =
  273          to;
  274  
  275  
  276      transition.accepted =
  277          accepted;
  278  
  279  
  280      transition.reason =
  281          reason;
  282  
  283  
  284      history_.push_back(
  285          transition);
  286  }
  287  
  288  
  289  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/application_state_machine.hpp" | Preprocessor directive | Applies #include "booster_t2/application_state_machine.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | namespace booster_t2 | Type, namespace or function declaration | Introduces namespace booster_t2. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 5 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | ApplicationStateMachine:: | Statement / continuation | Contributes ApplicationStateMachine:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | ApplicationStateMachine() | Call, signature or argument list | Uses ApplicationStateMachine in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApplicationStateMachine |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | last_reason_ = | Statement / continuation | Contributes last_reason_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | "INITIALIZED"; | Statement / continuation | Contributes "INITIALIZED"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | ApplicationState | Statement / continuation | Contributes ApplicationState to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | ApplicationStateMachine::State() const | Call, signature or argument list | Uses ApplicationStateMachine::State in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApplicationStateMachine::State |
| 18 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | return state_; | Control transfer | Executes return state_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | ApplicationStateMachine::TransitionTo( | Call, signature or argument list | Uses ApplicationStateMachine::TransitionTo in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApplicationStateMachine::TransitionTo |
| 25 | ApplicationState target, | Statement / continuation | Contributes ApplicationState target, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | const std::string& reason | Statement / continuation | Contributes const std::string& reason to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | const ApplicationState previous = | Statement / continuation | Contributes const ApplicationState previous = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | state_; | Statement / continuation | Contributes state_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | if(previous == target) | Branch, loop or handler | Controls the following block with if(previous == target). | Can change which calls and state updates execute. | Enclosing implementation |
| 34 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | const std::string message = | Statement / continuation | Contributes const std::string message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | reason.empty() | Call, signature or argument list | Uses reason.empty in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | reason.empty |
| 37 | ? "STATE_UNCHANGED" | Statement / continuation | Contributes ? "STATE_UNCHANGED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | : reason; | Statement / continuation | Contributes : reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | last_reason_ = | Statement / continuation | Contributes last_reason_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | message; | Statement / continuation | Contributes message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | RecordTransition( | Call, signature or argument list | Uses RecordTransition in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RecordTransition |
| 44 | previous, | Statement / continuation | Contributes previous, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | target, | Statement / continuation | Contributes target, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | true, | Statement / continuation | Contributes true, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | message); | Statement / continuation | Contributes message); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 54 | !IsTransitionAllowed( | Call, signature or argument list | Uses IsTransitionAllowed in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | IsTransitionAllowed |
| 55 | previous, | Statement / continuation | Contributes previous, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | target)) | Statement / continuation | Contributes target)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | const std::string message = | Statement / continuation | Contributes const std::string message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | reason.empty() | Call, signature or argument list | Uses reason.empty in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | reason.empty |
| 60 | ? "TRANSITION_NOT_ALLOWED" | Statement / continuation | Contributes ? "TRANSITION_NOT_ALLOWED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | : reason; | Statement / continuation | Contributes : reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | last_reason_ = | Statement / continuation | Contributes last_reason_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | message; | Statement / continuation | Contributes message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | RecordTransition( | Call, signature or argument list | Uses RecordTransition in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RecordTransition |
| 67 | previous, | Statement / continuation | Contributes previous, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | target, | Statement / continuation | Contributes target, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | message); | Statement / continuation | Contributes message); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 73 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | state_ = | Statement / continuation | Contributes state_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | target; | Statement / continuation | Contributes target; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | const std::string message = | Statement / continuation | Contributes const std::string message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | reason.empty() | Call, signature or argument list | Uses reason.empty in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | reason.empty |
| 82 | ? "TRANSITION_ACCEPTED" | Statement / continuation | Contributes ? "TRANSITION_ACCEPTED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | : reason; | Statement / continuation | Contributes : reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | last_reason_ = | Statement / continuation | Contributes last_reason_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | message; | Statement / continuation | Contributes message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | RecordTransition( | Call, signature or argument list | Uses RecordTransition in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RecordTransition |
| 91 | previous, | Statement / continuation | Contributes previous, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | target, | Statement / continuation | Contributes target, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | true, | Statement / continuation | Contributes true, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | message); | Statement / continuation | Contributes message); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 98 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | ApplicationStateMachine::Reset() | Call, signature or argument list | Uses ApplicationStateMachine::Reset in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApplicationStateMachine::Reset |
| 103 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 | const ApplicationState previous = | Statement / continuation | Contributes const ApplicationState previous = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | state_; | Statement / continuation | Contributes state_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | state_ = | Statement / continuation | Contributes state_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | ApplicationState::STARTUP; | Statement / continuation | Contributes ApplicationState::STARTUP; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | last_reason_ = | Statement / continuation | Contributes last_reason_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | "RESET"; | Statement / continuation | Contributes "RESET"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | RecordTransition( | Call, signature or argument list | Uses RecordTransition in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RecordTransition |
| 117 | previous, | Statement / continuation | Contributes previous, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | ApplicationState::STARTUP, | Statement / continuation | Contributes ApplicationState::STARTUP, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | true, | Statement / continuation | Contributes true, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | last_reason_); | Statement / continuation | Contributes last_reason_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 124 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | ApplicationStateMachine::IsTerminal() const | Call, signature or argument list | Uses ApplicationStateMachine::IsTerminal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApplicationStateMachine::IsTerminal |
| 129 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | state_ == | Statement / continuation | Contributes state_ == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | ApplicationState::SHUTDOWN; | Statement / continuation | Contributes ApplicationState::SHUTDOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | const std::string& | Statement / continuation | Contributes const std::string& to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | ApplicationStateMachine::LastReason() const | Call, signature or argument list | Uses ApplicationStateMachine::LastReason in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApplicationStateMachine::LastReason |
| 138 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 | return last_reason_; | Control transfer | Executes return last_reason_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 140 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | const std::vector&lt;ApplicationTransition&gt;& | Statement / continuation | Contributes const std::vector&lt;ApplicationTransition&gt;& to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | ApplicationStateMachine::History() const | Call, signature or argument list | Uses ApplicationStateMachine::History in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApplicationStateMachine::History |
| 145 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 | return history_; | Control transfer | Executes return history_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 147 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | ApplicationStateMachine::IsTransitionAllowed( | Call, signature or argument list | Uses ApplicationStateMachine::IsTransitionAllowed in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApplicationStateMachine::IsTransitionAllowed |
| 152 | ApplicationState from, | Statement / continuation | Contributes ApplicationState from, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | ApplicationState to | Statement / continuation | Contributes ApplicationState to to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 156 | switch(from) | Branch, loop or handler | Controls the following block with switch(from). | Can change which calls and state updates execute. | Enclosing implementation |
| 157 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 | case ApplicationState::STARTUP: | Branch, loop or handler | Controls the following block with case ApplicationState::STARTUP:. | Can change which calls and state updates execute. | Enclosing implementation |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 | to == ApplicationState::IDLE \|\| | Statement / continuation | Contributes to == ApplicationState::IDLE \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | to == ApplicationState::ERROR \|\| | Statement / continuation | Contributes to == ApplicationState::ERROR \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | to == ApplicationState::SHUTDOWN; | Statement / continuation | Contributes to == ApplicationState::SHUTDOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | case ApplicationState::IDLE: | Branch, loop or handler | Controls the following block with case ApplicationState::IDLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | to == ApplicationState::READY \|\| | Statement / continuation | Contributes to == ApplicationState::READY \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | to == ApplicationState::ERROR \|\| | Statement / continuation | Contributes to == ApplicationState::ERROR \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | to == ApplicationState::SHUTDOWN; | Statement / continuation | Contributes to == ApplicationState::SHUTDOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | case ApplicationState::READY: | Branch, loop or handler | Controls the following block with case ApplicationState::READY:. | Can change which calls and state updates execute. | Enclosing implementation |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | to == ApplicationState::IDLE \|\| | Statement / continuation | Contributes to == ApplicationState::IDLE \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | to == ApplicationState::ACTIVE \|\| | Statement / continuation | Contributes to == ApplicationState::ACTIVE \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | to == ApplicationState::ERROR \|\| | Statement / continuation | Contributes to == ApplicationState::ERROR \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | to == ApplicationState::SHUTDOWN; | Statement / continuation | Contributes to == ApplicationState::SHUTDOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 | case ApplicationState::ACTIVE: | Branch, loop or handler | Controls the following block with case ApplicationState::ACTIVE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | to == ApplicationState::READY \|\| | Statement / continuation | Contributes to == ApplicationState::READY \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | to == ApplicationState::PAUSED \|\| | Statement / continuation | Contributes to == ApplicationState::PAUSED \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | to == ApplicationState::ERROR \|\| | Statement / continuation | Contributes to == ApplicationState::ERROR \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | to == ApplicationState::SHUTDOWN; | Statement / continuation | Contributes to == ApplicationState::SHUTDOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | case ApplicationState::PAUSED: | Branch, loop or handler | Controls the following block with case ApplicationState::PAUSED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | to == ApplicationState::ACTIVE \|\| | Statement / continuation | Contributes to == ApplicationState::ACTIVE \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 | to == ApplicationState::READY \|\| | Statement / continuation | Contributes to == ApplicationState::READY \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | to == ApplicationState::IDLE \|\| | Statement / continuation | Contributes to == ApplicationState::IDLE \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | to == ApplicationState::ERROR \|\| | Statement / continuation | Contributes to == ApplicationState::ERROR \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | to == ApplicationState::SHUTDOWN; | Statement / continuation | Contributes to == ApplicationState::SHUTDOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | case ApplicationState::ERROR: | Branch, loop or handler | Controls the following block with case ApplicationState::ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | to == ApplicationState::IDLE \|\| | Statement / continuation | Contributes to == ApplicationState::IDLE \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 206 | to == ApplicationState::SHUTDOWN; | Statement / continuation | Contributes to == ApplicationState::SHUTDOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 | case ApplicationState::SHUTDOWN: | Branch, loop or handler | Controls the following block with case ApplicationState::SHUTDOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 212 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 216 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | ApplicationStateMachine::StateName( | Call, signature or argument list | Uses ApplicationStateMachine::StateName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApplicationStateMachine::StateName |
| 221 | ApplicationState state | Statement / continuation | Contributes ApplicationState state to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 223 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 224 | switch(state) | Branch, loop or handler | Controls the following block with switch(state). | Can change which calls and state updates execute. | Enclosing implementation |
| 225 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 226 | case ApplicationState::STARTUP: | Branch, loop or handler | Controls the following block with case ApplicationState::STARTUP:. | Can change which calls and state updates execute. | Enclosing implementation |
| 227 | return "STARTUP"; | Control transfer | Executes return "STARTUP"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 228 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 229 | case ApplicationState::IDLE: | Branch, loop or handler | Controls the following block with case ApplicationState::IDLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 230 | return "IDLE"; | Control transfer | Executes return "IDLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 232 | case ApplicationState::READY: | Branch, loop or handler | Controls the following block with case ApplicationState::READY:. | Can change which calls and state updates execute. | Enclosing implementation |
| 233 | return "READY"; | Control transfer | Executes return "READY"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 235 | case ApplicationState::ACTIVE: | Branch, loop or handler | Controls the following block with case ApplicationState::ACTIVE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 236 | return "ACTIVE"; | Control transfer | Executes return "ACTIVE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 | case ApplicationState::PAUSED: | Branch, loop or handler | Controls the following block with case ApplicationState::PAUSED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 239 | return "PAUSED"; | Control transfer | Executes return "PAUSED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 | case ApplicationState::ERROR: | Branch, loop or handler | Controls the following block with case ApplicationState::ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 242 | return "ERROR"; | Control transfer | Executes return "ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 243 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 244 | case ApplicationState::SHUTDOWN: | Branch, loop or handler | Controls the following block with case ApplicationState::SHUTDOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 245 | return "SHUTDOWN"; | Control transfer | Executes return "SHUTDOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 246 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 250 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 251 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 | void | Statement / continuation | Contributes void to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 254 | ApplicationStateMachine::RecordTransition( | Call, signature or argument list | Uses ApplicationStateMachine::RecordTransition in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApplicationStateMachine::RecordTransition |
| 255 | ApplicationState from, | Statement / continuation | Contributes ApplicationState from, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | ApplicationState to, | Statement / continuation | Contributes ApplicationState to, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 | bool accepted, | Statement / continuation | Contributes bool accepted, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | const std::string& reason | Statement / continuation | Contributes const std::string& reason to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 260 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 261 | ApplicationTransition transition; | Statement / continuation | Contributes ApplicationTransition transition; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 | transition.sequence = | Statement / continuation | Contributes transition.sequence = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 265 | ++transition_sequence_; | Statement / continuation | Contributes ++transition_sequence_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | transition.from = | Statement / continuation | Contributes transition.from = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 269 | from; | Statement / continuation | Contributes from; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 270 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 271 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 272 | transition.to = | Statement / continuation | Contributes transition.to = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 | to; | Statement / continuation | Contributes to; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 274 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 275 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 276 | transition.accepted = | Statement / continuation | Contributes transition.accepted = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 277 | accepted; | Statement / continuation | Contributes accepted; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 278 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 279 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 280 | transition.reason = | Statement / continuation | Contributes transition.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 | reason; | Statement / continuation | Contributes reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 283 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 284 | history_.push_back( | Call, signature or argument list | Uses history_.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | history_.push_back |
| 285 | transition); | Statement / continuation | Contributes transition); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 286 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 287 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 288 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 289 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-6445f8b4eabee7"></a>

#### 10.974 Booster_T2/src/core/arm_state.cpp

- Package and format — · cpp · mode depends on caller. 44 lines.
- Role arm state — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/arm_state.hpp](part_074.md#f-80a21d5bff7728).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/arm_state.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char* armSideToString(
    6      ArmSide side)
    7  {
    8      switch (side)
    9      {
   10          case ArmSide::LEFT:
   11              return "LEFT";
   12  
   13          case ArmSide::RIGHT:
   14              return "RIGHT";
   15      }
   16  
   17      return "UNKNOWN";
   18  }
   19  
   20  const char* armStateHealthToString(
   21      ArmStateHealth health)
   22  {
   23      switch (health)
   24      {
   25          case ArmStateHealth::UNKNOWN:
   26              return "UNKNOWN";
   27  
   28          case ArmStateHealth::OK:
   29              return "OK";
   30  
   31          case ArmStateHealth::STALE:
   32              return "STALE";
   33  
   34          case ArmStateHealth::DISCONNECTED:
   35              return "DISCONNECTED";
   36  
   37          case ArmStateHealth::INVALID:
   38              return "INVALID";
   39      }
   40  
   41      return "UNKNOWN";
   42  }
   43  
   44  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/arm_state.hpp" | Preprocessor directive | Applies #include "booster_t2/arm_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* armSideToString( | Call, signature or argument list | Uses armSideToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | armSideToString |
| 6 | ArmSide side) | Statement / continuation | Contributes ArmSide side) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | switch (side) | Branch, loop or handler | Controls the following block with switch (side). | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | case ArmSide::LEFT: | Branch, loop or handler | Controls the following block with case ArmSide::LEFT:. | Can change which calls and state updates execute. | Enclosing implementation |
| 11 | return "LEFT"; | Control transfer | Executes return "LEFT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | case ArmSide::RIGHT: | Branch, loop or handler | Controls the following block with case ArmSide::RIGHT:. | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | return "RIGHT"; | Control transfer | Executes return "RIGHT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 15 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | const char* armStateHealthToString( | Call, signature or argument list | Uses armStateHealthToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | armStateHealthToString |
| 21 | ArmStateHealth health) | Statement / continuation | Contributes ArmStateHealth health) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | switch (health) | Branch, loop or handler | Controls the following block with switch (health). | Can change which calls and state updates execute. | Enclosing implementation |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | case ArmStateHealth::UNKNOWN: | Branch, loop or handler | Controls the following block with case ArmStateHealth::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 26 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | case ArmStateHealth::OK: | Branch, loop or handler | Controls the following block with case ArmStateHealth::OK:. | Can change which calls and state updates execute. | Enclosing implementation |
| 29 | return "OK"; | Control transfer | Executes return "OK"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | case ArmStateHealth::STALE: | Branch, loop or handler | Controls the following block with case ArmStateHealth::STALE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 32 | return "STALE"; | Control transfer | Executes return "STALE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | case ArmStateHealth::DISCONNECTED: | Branch, loop or handler | Controls the following block with case ArmStateHealth::DISCONNECTED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 35 | return "DISCONNECTED"; | Control transfer | Executes return "DISCONNECTED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | case ArmStateHealth::INVALID: | Branch, loop or handler | Controls the following block with case ArmStateHealth::INVALID:. | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | return "INVALID"; | Control transfer | Executes return "INVALID"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 39 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-347626189a233f"></a>

#### 10.975 Booster_T2/src/core/arm_state_formatter.cpp

- Package and format — · cpp · mode depends on caller. 206 lines.
- Role arm state formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/arm_state_formatter.hpp](part_074.md#f-7640f7f3f90aea).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/arm_state_formatter.hpp"
    2  
    3  #include <iomanip>
    4  #include <sstream>
    5  
    6  namespace booster_t2 {
    7  
    8  std::string
    9  ArmStateFormatter::toText(
   10      const ArmState& state) const
   11  {
   12      std::ostringstream out;
   13  
   14      out
   15          << "health="
   16          << armStateHealthToString(state.health)
   17          << "\n"
   18  
   19          << "connected="
   20          << (state.connected ? "true" : "false")
   21          << "\n"
   22  
   23          << "valid="
   24          << (state.valid ? "true" : "false")
   25          << "\n"
   26  
   27          << "left_joint_count="
   28          << state.left.size()
   29          << "\n"
   30  
   31          << "right_joint_count="
   32          << state.right.size()
   33          << "\n";
   34  
   35      out
   36          << std::fixed
   37          << std::setprecision(4);
   38  
   39      for (const auto& j : state.left)
   40      {
   41          out
   42              << "left["
   43              << j.joint_index
   44              << "] "
   45              << j.name
   46              << " dq="
   47              << j.dq
   48              << " ddq="
   49              << j.ddq
   50              << " tau_est="
   51              << j.tau_est
   52              << "\n";
   53      }
   54  
   55      for (const auto& j : state.right)
   56      {
   57          out
   58              << "right["
   59              << j.joint_index
   60              << "] "
   61              << j.name
   62              << " dq="
   63              << j.dq
   64              << " ddq="
   65              << j.ddq
   66              << " tau_est="
   67              << j.tau_est
   68              << "\n";
   69      }
   70  
   71      out
   72          << "source="
   73          << state.source
   74          << "\n"
   75  
   76          << "message="
   77          << state.message
   78          << "\n";
   79  
   80      return out.str();
   81  }
   82  
   83  std::string
   84  ArmStateFormatter::toJson(
   85      const ArmState& state) const
   86  {
   87      std::ostringstream out;
   88  
   89      out
   90          << std::fixed
   91          << std::setprecision(6);
   92  
   93      out
   94          << "{"
   95  
   96          << "\"health\":\""
   97          << armStateHealthToString(state.health)
   98          << "\","
   99  
  100          << "\"connected\":"
  101          << (state.connected ? "true" : "false")
  102          << ","
  103  
  104          << "\"valid\":"
  105          << (state.valid ? "true" : "false")
  106          << ","
  107  
  108          << "\"sequence\":"
  109          << state.sequence
  110          << ","
  111  
  112          << "\"timestamp_ns\":"
  113          << state.timestamp_ns
  114          << ","
  115  
  116          << "\"age_ns\":"
  117          << state.age_ns
  118          << ","
  119  
  120          << "\"left\":[";
  121  
  122      for (std::size_t i = 0;
  123           i < state.left.size();
  124           ++i)
  125      {
  126          const auto& j =
  127              state.left[i];
  128  
  129          if (i != 0)
  130          {
  131              out << ",";
  132          }
  133  
  134          out
  135              << "{"
  136              << "\"index\":"
  137              << j.joint_index
  138              << ","
  139              << "\"name\":\""
  140              << j.name
  141              << "\","
  142              << "\"dq\":"
  143              << j.dq
  144              << ","
  145              << "\"ddq\":"
  146              << j.ddq
  147              << ","
  148              << "\"tau_est\":"
  149              << j.tau_est
  150              << ","
  151              << "\"valid\":"
  152              << (j.valid ? "true" : "false")
  153              << "}";
  154      }
  155  
  156      out
  157          << "],"
  158          << "\"right\":[";
  159  
  160      for (std::size_t i = 0;
  161           i < state.right.size();
  162           ++i)
  163      {
  164          const auto& j =
  165              state.right[i];
  166  
  167          if (i != 0)
  168          {
  169              out << ",";
  170          }
  171  
  172          out
  173              << "{"
  174              << "\"index\":"
  175              << j.joint_index
  176              << ","
  177              << "\"name\":\""
  178              << j.name
  179              << "\","
  180              << "\"dq\":"
  181              << j.dq
  182              << ","
  183              << "\"ddq\":"
  184              << j.ddq
  185              << ","
  186              << "\"tau_est\":"
  187              << j.tau_est
  188              << ","
  189              << "\"valid\":"
  190              << (j.valid ? "true" : "false")
  191              << "}";
  192      }
  193  
  194      out
  195          << "],"
  196  
  197          << "\"source\":\""
  198          << state.source
  199          << "\""
  200  
  201          << "}";
  202  
  203      return out.str();
  204  }
  205  
  206  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/arm_state_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/arm_state_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;iomanip&gt; | Preprocessor directive | Applies #include &lt;iomanip&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | ArmStateFormatter::toText( | Call, signature or argument list | Uses ArmStateFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ArmStateFormatter::toText |
| 10 | const ArmState& state) const | Statement / continuation | Contributes const ArmState& state) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | &lt;&lt; "health=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "health=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | &lt;&lt; armStateHealthToString(state.health) | Call, signature or argument list | Uses armStateHealthToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | armStateHealthToString |
| 17 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | &lt;&lt; "connected=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "connected=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | &lt;&lt; (state.connected ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (state.connected ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | &lt;&lt; "valid=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "valid=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | &lt;&lt; (state.valid ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (state.valid ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | &lt;&lt; "left_joint_count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "left_joint_count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | &lt;&lt; state.left.size() | Call, signature or argument list | Uses state.left.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.left.size |
| 29 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | &lt;&lt; "right_joint_count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "right_joint_count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | &lt;&lt; state.right.size() | Call, signature or argument list | Uses state.right.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.right.size |
| 33 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 | &lt;&lt; std::setprecision(4); | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | for (const auto& j : state.left) | Branch, loop or handler | Controls the following block with for (const auto& j : state.left). | Can change which calls and state updates execute. | Enclosing implementation |
| 40 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | &lt;&lt; "left[" | JSX or markup | Contributes &lt;&lt; "left[" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 43 | &lt;&lt; j.joint_index | JSX or markup | Contributes &lt;&lt; j.joint_index to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 | &lt;&lt; "] " | JSX or markup | Contributes &lt;&lt; "] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 45 | &lt;&lt; j.name | JSX or markup | Contributes &lt;&lt; j.name to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 46 | &lt;&lt; " dq=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " dq=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | &lt;&lt; j.dq | JSX or markup | Contributes &lt;&lt; j.dq to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 48 | &lt;&lt; " ddq=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " ddq=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | &lt;&lt; j.ddq | JSX or markup | Contributes &lt;&lt; j.ddq to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 50 | &lt;&lt; " tau_est=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " tau_est=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | &lt;&lt; j.tau_est | JSX or markup | Contributes &lt;&lt; j.tau_est to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | for (const auto& j : state.right) | Branch, loop or handler | Controls the following block with for (const auto& j : state.right). | Can change which calls and state updates execute. | Enclosing implementation |
| 56 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | &lt;&lt; "right[" | JSX or markup | Contributes &lt;&lt; "right[" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 59 | &lt;&lt; j.joint_index | JSX or markup | Contributes &lt;&lt; j.joint_index to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 | &lt;&lt; "] " | JSX or markup | Contributes &lt;&lt; "] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 | &lt;&lt; j.name | JSX or markup | Contributes &lt;&lt; j.name to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 62 | &lt;&lt; " dq=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " dq=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | &lt;&lt; j.dq | JSX or markup | Contributes &lt;&lt; j.dq to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 64 | &lt;&lt; " ddq=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " ddq=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 | &lt;&lt; j.ddq | JSX or markup | Contributes &lt;&lt; j.ddq to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 66 | &lt;&lt; " tau_est=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " tau_est=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 | &lt;&lt; j.tau_est | JSX or markup | Contributes &lt;&lt; j.tau_est to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 68 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | &lt;&lt; "source=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "source=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | &lt;&lt; state.source | JSX or markup | Contributes &lt;&lt; state.source to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 74 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | &lt;&lt; "message=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "message=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 | &lt;&lt; state.message | JSX or markup | Contributes &lt;&lt; state.message to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 78 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 81 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | ArmStateFormatter::toJson( | Call, signature or argument list | Uses ArmStateFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ArmStateFormatter::toJson |
| 85 | const ArmState& state) const | Statement / continuation | Contributes const ArmState& state) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 | &lt;&lt; std::setprecision(6); | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | &lt;&lt; "\\"health\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"health\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 97 | &lt;&lt; armStateHealthToString(state.health) | Call, signature or argument list | Uses armStateHealthToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | armStateHealthToString |
| 98 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | &lt;&lt; "\\"connected\\":" | JSX or markup | Contributes &lt;&lt; "\\"connected\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 101 | &lt;&lt; (state.connected ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (state.connected ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 102 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | &lt;&lt; "\\"valid\\":" | JSX or markup | Contributes &lt;&lt; "\\"valid\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 105 | &lt;&lt; (state.valid ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (state.valid ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | &lt;&lt; "\\"sequence\\":" | JSX or markup | Contributes &lt;&lt; "\\"sequence\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 109 | &lt;&lt; state.sequence | JSX or markup | Contributes &lt;&lt; state.sequence to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | &lt;&lt; "\\"timestamp_ns\\":" | JSX or markup | Contributes &lt;&lt; "\\"timestamp_ns\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 113 | &lt;&lt; state.timestamp_ns | JSX or markup | Contributes &lt;&lt; state.timestamp_ns to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | &lt;&lt; "\\"age_ns\\":" | JSX or markup | Contributes &lt;&lt; "\\"age_ns\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 117 | &lt;&lt; state.age_ns | JSX or markup | Contributes &lt;&lt; state.age_ns to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 118 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | &lt;&lt; "\\"left\\":["; | JSX or markup | Contributes &lt;&lt; "\\"left\\":["; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | for (std::size_t i = 0; | Branch, loop or handler | Controls the following block with for (std::size_t i = 0;. | Can change which calls and state updates execute. | Enclosing implementation |
| 123 | i &lt; state.left.size(); | Call, signature or argument list | Uses state.left.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.left.size |
| 124 | ++i) | Statement / continuation | Contributes ++i) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 | const auto& j = | Statement / continuation | Contributes const auto& j = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | state.left[i]; | Statement / continuation | Contributes state.left[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | if (i != 0) | Branch, loop or handler | Controls the following block with if (i != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 130 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | out &lt;&lt; ","; | Statement / continuation | Contributes out &lt;&lt; ","; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 136 | &lt;&lt; "\\"index\\":" | JSX or markup | Contributes &lt;&lt; "\\"index\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 137 | &lt;&lt; j.joint_index | JSX or markup | Contributes &lt;&lt; j.joint_index to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 138 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 139 | &lt;&lt; "\\"name\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"name\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 140 | &lt;&lt; j.name | JSX or markup | Contributes &lt;&lt; j.name to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 141 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 142 | &lt;&lt; "\\"dq\\":" | JSX or markup | Contributes &lt;&lt; "\\"dq\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 143 | &lt;&lt; j.dq | JSX or markup | Contributes &lt;&lt; j.dq to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 144 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 145 | &lt;&lt; "\\"ddq\\":" | JSX or markup | Contributes &lt;&lt; "\\"ddq\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 146 | &lt;&lt; j.ddq | JSX or markup | Contributes &lt;&lt; j.ddq to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 147 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 148 | &lt;&lt; "\\"tau_est\\":" | JSX or markup | Contributes &lt;&lt; "\\"tau_est\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 149 | &lt;&lt; j.tau_est | JSX or markup | Contributes &lt;&lt; j.tau_est to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 150 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 151 | &lt;&lt; "\\"valid\\":" | JSX or markup | Contributes &lt;&lt; "\\"valid\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 152 | &lt;&lt; (j.valid ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (j.valid ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 153 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 154 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | &lt;&lt; "]," | JSX or markup | Contributes &lt;&lt; "]," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 158 | &lt;&lt; "\\"right\\":["; | JSX or markup | Contributes &lt;&lt; "\\"right\\":["; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | for (std::size_t i = 0; | Branch, loop or handler | Controls the following block with for (std::size_t i = 0;. | Can change which calls and state updates execute. | Enclosing implementation |
| 161 | i &lt; state.right.size(); | Call, signature or argument list | Uses state.right.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.right.size |
| 162 | ++i) | Statement / continuation | Contributes ++i) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 164 | const auto& j = | Statement / continuation | Contributes const auto& j = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | state.right[i]; | Statement / continuation | Contributes state.right[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | if (i != 0) | Branch, loop or handler | Controls the following block with if (i != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 168 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 169 | out &lt;&lt; ","; | Statement / continuation | Contributes out &lt;&lt; ","; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 174 | &lt;&lt; "\\"index\\":" | JSX or markup | Contributes &lt;&lt; "\\"index\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 175 | &lt;&lt; j.joint_index | JSX or markup | Contributes &lt;&lt; j.joint_index to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 176 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 177 | &lt;&lt; "\\"name\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"name\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 178 | &lt;&lt; j.name | JSX or markup | Contributes &lt;&lt; j.name to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 179 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 180 | &lt;&lt; "\\"dq\\":" | JSX or markup | Contributes &lt;&lt; "\\"dq\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 181 | &lt;&lt; j.dq | JSX or markup | Contributes &lt;&lt; j.dq to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 182 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 183 | &lt;&lt; "\\"ddq\\":" | JSX or markup | Contributes &lt;&lt; "\\"ddq\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 184 | &lt;&lt; j.ddq | JSX or markup | Contributes &lt;&lt; j.ddq to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 185 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 186 | &lt;&lt; "\\"tau_est\\":" | JSX or markup | Contributes &lt;&lt; "\\"tau_est\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 187 | &lt;&lt; j.tau_est | JSX or markup | Contributes &lt;&lt; j.tau_est to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 188 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 189 | &lt;&lt; "\\"valid\\":" | JSX or markup | Contributes &lt;&lt; "\\"valid\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 190 | &lt;&lt; (j.valid ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (j.valid ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 191 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 192 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | &lt;&lt; "]," | JSX or markup | Contributes &lt;&lt; "]," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | &lt;&lt; "\\"source\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"source\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 198 | &lt;&lt; state.source | JSX or markup | Contributes &lt;&lt; state.source to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 199 | &lt;&lt; "\\"" | JSX or markup | Contributes &lt;&lt; "\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 204 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-6d489a5d471aa2"></a>

#### 10.976 Booster_T2/src/core/arm_state_monitor.cpp

- Package and format — · cpp · mode depends on caller. 37 lines.
- Role arm state monitor — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/arm_state_monitor.hpp](part_074.md#f-8290a0820cb8df).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/arm_state_monitor.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  ArmStateMonitor::ArmStateMonitor(
    6      const ArmStateMonitorConfig& config)
    7      : config_(config)
    8  {
    9  }
   10  
   11  ArmStateHealth
   12  ArmStateMonitor::evaluate(
   13      bool connected,
   14      bool valid,
   15      uint64_t age_ns) const
   16  {
   17      if (!connected)
   18      {
   19          return ArmStateHealth::DISCONNECTED;
   20      }
   21  
   22      if (!valid)
   23      {
   24          return ArmStateHealth::INVALID;
   25      }
   26  
   27      if (
   28          age_ns >
   29          config_.stale_after_ns)
   30      {
   31          return ArmStateHealth::STALE;
   32      }
   33  
   34      return ArmStateHealth::OK;
   35  }
   36  
   37  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/arm_state_monitor.hpp" | Preprocessor directive | Applies #include "booster_t2/arm_state_monitor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | ArmStateMonitor::ArmStateMonitor( | Call, signature or argument list | Uses ArmStateMonitor::ArmStateMonitor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ArmStateMonitor::ArmStateMonitor |
| 6 | const ArmStateMonitorConfig& config) | Statement / continuation | Contributes const ArmStateMonitorConfig& config) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | : config_(config) | Call, signature or argument list | Uses config_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | config_ |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | ArmStateHealth | Statement / continuation | Contributes ArmStateHealth to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | ArmStateMonitor::evaluate( | Call, signature or argument list | Uses ArmStateMonitor::evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ArmStateMonitor::evaluate |
| 13 | bool connected, | Statement / continuation | Contributes bool connected, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | bool valid, | Statement / continuation | Contributes bool valid, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | uint64_t age_ns) const | Statement / continuation | Contributes uint64_t age_ns) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | if (!connected) | Branch, loop or handler | Controls the following block with if (!connected). | Can change which calls and state updates execute. | Enclosing implementation |
| 18 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | return ArmStateHealth::DISCONNECTED; | Control transfer | Executes return ArmStateHealth::DISCONNECTED; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | if (!valid) | Branch, loop or handler | Controls the following block with if (!valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | return ArmStateHealth::INVALID; | Control transfer | Executes return ArmStateHealth::INVALID; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 25 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 28 | age_ns &gt; | Statement / continuation | Contributes age_ns &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | config_.stale_after_ns) | Statement / continuation | Contributes config_.stale_after_ns) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | return ArmStateHealth::STALE; | Control transfer | Executes return ArmStateHealth::STALE; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 32 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | return ArmStateHealth::OK; | Control transfer | Executes return ArmStateHealth::OK; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 35 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-834806b051cd4a"></a>

#### 10.977 Booster_T2/src/core/arm_state_service.cpp

- Package and format — · cpp · mode depends on caller. 37 lines.
- Role arm state service — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/arm_state_service.hpp](part_074.md#f-934312b0bc9e21), [Booster_T2/include/booster_t2/arm_state_validator.hpp](part_075.md#f-a1f5012ba642c1).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/arm_state_service.hpp"
    2  
    3  #include "booster_t2/arm_state_validator.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  bool ArmStateService::read(
    8      ArmStateSource& source,
    9      ArmState& state) const
   10  {
   11      if (!source.read(state))
   12      {
   13          state.connected = false;
   14          state.valid = false;
   15          state.health =
   16              ArmStateHealth::DISCONNECTED;
   17  
   18          return false;
   19      }
   20  
   21      ArmStateValidator validator;
   22  
   23      const auto validation =
   24          validator.validate(state);
   25  
   26      state.valid =
   27          validation.overall_valid;
   28  
   29      state.health =
   30          state.valid
   31              ? ArmStateHealth::OK
   32              : ArmStateHealth::INVALID;
   33  
   34      return state.valid;
   35  }
   36  
   37  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/arm_state_service.hpp" | Preprocessor directive | Applies #include "booster_t2/arm_state_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/arm_state_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/arm_state_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | bool ArmStateService::read( | Call, signature or argument list | Uses ArmStateService::read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ArmStateService::read |
| 8 | ArmStateSource& source, | Statement / continuation | Contributes ArmStateSource& source, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | ArmState& state) const | Statement / continuation | Contributes ArmState& state) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | if (!source.read(state)) | Branch, loop or handler | Controls the following block with if (!source.read(state)). | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | state.connected = false; | Assignment / declaration | Sets or initializes state with state.connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | state.valid = false; | Assignment / declaration | Sets or initializes state with state.valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | state.health = | Statement / continuation | Contributes state.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | ArmStateHealth::DISCONNECTED; | Statement / continuation | Contributes ArmStateHealth::DISCONNECTED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | ArmStateValidator validator; | Statement / continuation | Contributes ArmStateValidator validator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | const auto validation = | Statement / continuation | Contributes const auto validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | validator.validate(state); | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | state.valid = | Statement / continuation | Contributes state.valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | validation.overall_valid; | Statement / continuation | Contributes validation.overall_valid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | state.health = | Statement / continuation | Contributes state.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | state.valid | Statement / continuation | Contributes state.valid to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | ? ArmStateHealth::OK | Statement / continuation | Contributes ? ArmStateHealth::OK to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | : ArmStateHealth::INVALID; | Statement / continuation | Contributes : ArmStateHealth::INVALID; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | return state.valid; | Control transfer | Executes return state.valid; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 35 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-11db353c689f34"></a>

#### 10.978 Booster_T2/src/core/arm_state_store.cpp

- Package and format — · cpp · mode depends on caller. 28 lines.
- Role arm state store — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/arm_state_store.hpp](part_074.md#f-1555367505319e).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/arm_state_store.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  void ArmStateStore::update(
    6      const ArmState& state)
    7  {
    8      std::lock_guard<std::mutex> lock(mutex_);
    9  
   10      state_ = state;
   11  }
   12  
   13  ArmState
   14  ArmStateStore::snapshot() const
   15  {
   16      std::lock_guard<std::mutex> lock(mutex_);
   17  
   18      return state_;
   19  }
   20  
   21  void ArmStateStore::clear()
   22  {
   23      std::lock_guard<std::mutex> lock(mutex_);
   24  
   25      state_ = ArmState{};
   26  }
   27  
   28  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/arm_state_store.hpp" | Preprocessor directive | Applies #include "booster_t2/arm_state_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | void ArmStateStore::update( | Call, signature or argument list | Uses ArmStateStore::update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ArmStateStore::update |
| 6 | const ArmState& state) | Statement / continuation | Contributes const ArmState& state) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | state_ = state; | Assignment / declaration | Sets or initializes state with state_ = state;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | ArmState | Statement / continuation | Contributes ArmState to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | ArmStateStore::snapshot() const | Call, signature or argument list | Uses ArmStateStore::snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ArmStateStore::snapshot |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | return state_; | Control transfer | Executes return state_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | void ArmStateStore::clear() | Call, signature or argument list | Uses ArmStateStore::clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ArmStateStore::clear |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | state_ = ArmState{}; | Assignment / declaration | Sets or initializes state with state_ = ArmState{};. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-b5e2a6b8a59aba"></a>

#### 10.979 Booster_T2/src/core/arm_state_validator.cpp

- Package and format — · cpp · mode depends on caller. 85 lines.
- Role arm state validator — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/arm_state_validator.hpp](part_075.md#f-a1f5012ba642c1), [Booster_T2/include/booster_t2/t2_arm_joint_map.hpp](part_076.md#f-5aaa2cc21ecbb3).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/arm_state_validator.hpp"
    2  
    3  #include <cmath>
    4  
    5  #include "booster_t2/t2_arm_joint_map.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  ArmStateValidationResult
   10  ArmStateValidator::validate(
   11      const ArmState& state) const
   12  {
   13      ArmStateValidationResult r;
   14  
   15      r.connected =
   16          state.connected;
   17  
   18      r.left_count_ok =
   19          state.left.size() ==
   20          kT2LeftArmJointMap.size();
   21  
   22      r.right_count_ok =
   23          state.right.size() ==
   24          kT2RightArmJointMap.size();
   25  
   26      r.indices_ok =
   27          r.left_count_ok &&
   28          r.right_count_ok;
   29  
   30      r.finite = true;
   31  
   32      if (r.indices_ok)
   33      {
   34          for (std::size_t i = 0;
   35               i < state.left.size();
   36               ++i)
   37          {
   38              if (
   39                  state.left[i].joint_index !=
   40                      kT2LeftArmJointMap[i].index)
   41              {
   42                  r.indices_ok = false;
   43              }
   44  
   45              if (
   46                  !std::isfinite(state.left[i].dq) ||
   47                  !std::isfinite(state.left[i].ddq) ||
   48                  !std::isfinite(state.left[i].tau_est))
   49              {
   50                  r.finite = false;
   51              }
   52          }
   53  
   54          for (std::size_t i = 0;
   55               i < state.right.size();
   56               ++i)
   57          {
   58              if (
   59                  state.right[i].joint_index !=
   60                      kT2RightArmJointMap[i].index)
   61              {
   62                  r.indices_ok = false;
   63              }
   64  
   65              if (
   66                  !std::isfinite(state.right[i].dq) ||
   67                  !std::isfinite(state.right[i].ddq) ||
   68                  !std::isfinite(state.right[i].tau_est))
   69              {
   70                  r.finite = false;
   71              }
   72          }
   73      }
   74  
   75      r.overall_valid =
   76          r.connected &&
   77          r.left_count_ok &&
   78          r.right_count_ok &&
   79          r.indices_ok &&
   80          r.finite;
   81  
   82      return r;
   83  }
   84  
   85  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/arm_state_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/arm_state_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/t2_arm_joint_map.hpp" | Preprocessor directive | Applies #include "booster_t2/t2_arm_joint_map.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | ArmStateValidationResult | Statement / continuation | Contributes ArmStateValidationResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | ArmStateValidator::validate( | Call, signature or argument list | Uses ArmStateValidator::validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ArmStateValidator::validate |
| 11 | const ArmState& state) const | Statement / continuation | Contributes const ArmState& state) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | ArmStateValidationResult r; | Statement / continuation | Contributes ArmStateValidationResult r; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | r.connected = | Statement / continuation | Contributes r.connected = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | state.connected; | Statement / continuation | Contributes state.connected; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | r.left_count_ok = | Statement / continuation | Contributes r.left_count_ok = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | state.left.size() == | Call, signature or argument list | Uses state.left.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.left.size |
| 20 | kT2LeftArmJointMap.size(); | Call, signature or argument list | Uses kT2LeftArmJointMap.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | kT2LeftArmJointMap.size |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | r.right_count_ok = | Statement / continuation | Contributes r.right_count_ok = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | state.right.size() == | Call, signature or argument list | Uses state.right.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.right.size |
| 24 | kT2RightArmJointMap.size(); | Call, signature or argument list | Uses kT2RightArmJointMap.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | kT2RightArmJointMap.size |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | r.indices_ok = | Statement / continuation | Contributes r.indices_ok = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | r.left_count_ok && | Statement / continuation | Contributes r.left_count_ok && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | r.right_count_ok; | Statement / continuation | Contributes r.right_count_ok; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | r.finite = true; | Assignment / declaration | Sets or initializes state with r.finite = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | if (r.indices_ok) | Branch, loop or handler | Controls the following block with if (r.indices_ok). | Can change which calls and state updates execute. | Enclosing implementation |
| 33 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | for (std::size_t i = 0; | Branch, loop or handler | Controls the following block with for (std::size_t i = 0;. | Can change which calls and state updates execute. | Enclosing implementation |
| 35 | i &lt; state.left.size(); | Call, signature or argument list | Uses state.left.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.left.size |
| 36 | ++i) | Statement / continuation | Contributes ++i) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 39 | state.left[i].joint_index != | Statement / continuation | Contributes state.left[i].joint_index != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | kT2LeftArmJointMap[i].index) | Statement / continuation | Contributes kT2LeftArmJointMap[i].index) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | r.indices_ok = false; | Assignment / declaration | Sets or initializes state with r.indices_ok = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 46 | !std::isfinite(state.left[i].dq) \|\| | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 47 | !std::isfinite(state.left[i].ddq) \|\| | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 48 | !std::isfinite(state.left[i].tau_est)) | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 49 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | r.finite = false; | Assignment / declaration | Sets or initializes state with r.finite = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | for (std::size_t i = 0; | Branch, loop or handler | Controls the following block with for (std::size_t i = 0;. | Can change which calls and state updates execute. | Enclosing implementation |
| 55 | i &lt; state.right.size(); | Call, signature or argument list | Uses state.right.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.right.size |
| 56 | ++i) | Statement / continuation | Contributes ++i) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 59 | state.right[i].joint_index != | Statement / continuation | Contributes state.right[i].joint_index != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | kT2RightArmJointMap[i].index) | Statement / continuation | Contributes kT2RightArmJointMap[i].index) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | r.indices_ok = false; | Assignment / declaration | Sets or initializes state with r.indices_ok = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 66 | !std::isfinite(state.right[i].dq) \|\| | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 67 | !std::isfinite(state.right[i].ddq) \|\| | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 68 | !std::isfinite(state.right[i].tau_est)) | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 69 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | r.finite = false; | Assignment / declaration | Sets or initializes state with r.finite = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | r.overall_valid = | Statement / continuation | Contributes r.overall_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | r.connected && | Statement / continuation | Contributes r.connected && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | r.left_count_ok && | Statement / continuation | Contributes r.left_count_ok && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | r.right_count_ok && | Statement / continuation | Contributes r.right_count_ok && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | r.indices_ok && | Statement / continuation | Contributes r.indices_ok && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | r.finite; | Statement / continuation | Contributes r.finite; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | return r; | Control transfer | Executes return r; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 83 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-78e05bfe67f5b9"></a>

#### 10.980 Booster_T2/src/core/booster_discovery.cpp

- Package and format — · cpp · mode depends on caller. 74 lines.
- Role booster discovery — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/booster_discovery.hpp](part_075.md#f-74ba4c9cc609d7).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/booster_discovery.hpp"
    2  
    3  #include <booster/robot/channel/channel_factory.hpp>
    4  
    5  namespace booster_t2 {
    6  
    7  DiscoveryResult BoosterDiscovery::discover(
    8      const DiscoveryOptions& options)
    9  {
   10      DiscoveryResult result;
   11  
   12      result.backend =
   13          backendName();
   14  
   15      result.started_at_ns = 0;
   16  
   17      /*
   18       * HARDWARE GATE
   19       *
   20       * The real T2 is not currently available.
   21       *
   22       * Therefore this class MUST NOT initialize DDS yet.
   23       */
   24  
   25      if (!options.enable_hardware)
   26      {
   27          result.status =
   28              DiscoveryStatus::HARDWARE_PENDING;
   29  
   30          result.message =
   31              "Real Booster T2 discovery disabled";
   32  
   33          return result;
   34      }
   35  
   36      /*
   37       * FUTURE REAL HARDWARE IMPLEMENTATION
   38       *
   39       * PENDING:
   40       *
   41       * booster::robot::ChannelFactory::Instance()->Init(
   42       *     options.domain_id,
   43       *     options.network_interface);
   44       *
   45       * After that:
   46       *
   47       * 1. initialize read-only discovery/client services
   48       * 2. query actual robot/device information
   49       * 3. verify model == T2
   50       * 4. fill only fields actually provided by the SDK
   51       * 5. do NOT invent unavailable serial/version/address fields
   52       *
   53       * IMPORTANT:
   54       *
   55       * No locomotion commands
   56       * No arm commands
   57       * No LowCmd publisher
   58       */
   59  
   60      result.status =
   61          DiscoveryStatus::HARDWARE_PENDING;
   62  
   63      result.message =
   64          "Physical Booster T2 required for DDS discovery";
   65  
   66      return result;
   67  }
   68  
   69  const char* BoosterDiscovery::backendName() const
   70  {
   71      return "BoosterDiscovery";
   72  }
   73  
   74  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/booster_discovery.hpp" | Preprocessor directive | Applies #include "booster_t2/booster_discovery.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;booster/robot/channel/channel_factory.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_factory.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | DiscoveryResult BoosterDiscovery::discover( | Call, signature or argument list | Uses BoosterDiscovery::discover in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterDiscovery::discover |
| 8 | const DiscoveryOptions& options) | Statement / continuation | Contributes const DiscoveryOptions& options) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | DiscoveryResult result; | Statement / continuation | Contributes DiscoveryResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | result.backend = | Statement / continuation | Contributes result.backend = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | backendName(); | Call, signature or argument list | Uses backendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | backendName |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | result.started_at_ns = 0; | Assignment / declaration | Sets or initializes state with result.started_at_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | * HARDWARE GATE | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 19 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | * The real T2 is not currently available. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 21 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | * Therefore this class MUST NOT initialize DDS yet. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 23 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | if (!options.enable_hardware) | Branch, loop or handler | Controls the following block with if (!options.enable_hardware). | Can change which calls and state updates execute. | Enclosing implementation |
| 26 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | DiscoveryStatus::HARDWARE_PENDING; | Statement / continuation | Contributes DiscoveryStatus::HARDWARE_PENDING; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | "Real Booster T2 discovery disabled"; | Statement / continuation | Contributes "Real Booster T2 discovery disabled"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 37 | * FUTURE REAL HARDWARE IMPLEMENTATION | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 38 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | * PENDING: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | * booster::robot::ChannelFactory::Instance()-&gt;Init( | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 42 | *     options.domain_id, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | *     options.network_interface); | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | * After that: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 46 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | * 1. initialize read-only discovery/client services | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | * 2. query actual robot/device information | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 49 | * 3. verify model == T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 50 | * 4. fill only fields actually provided by the SDK | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 51 | * 5. do NOT invent unavailable serial/version/address fields | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 52 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | * IMPORTANT: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 54 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | * No locomotion commands | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 56 | * No arm commands | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 57 | * No LowCmd publisher | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | DiscoveryStatus::HARDWARE_PENDING; | Statement / continuation | Contributes DiscoveryStatus::HARDWARE_PENDING; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | "Physical Booster T2 required for DDS discovery"; | Statement / continuation | Contributes "Physical Booster T2 required for DDS discovery"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 67 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | const char* BoosterDiscovery::backendName() const | Call, signature or argument list | Uses BoosterDiscovery::backendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterDiscovery::backendName |
| 70 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 | return "BoosterDiscovery"; | Control transfer | Executes return "BoosterDiscovery"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 72 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

