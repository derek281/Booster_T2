# Source atlas · Part 48

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_047.md) · [Next part](part_049.md)

<a id="f-16f789b76a75ef"></a>

#### 10.423 Booster_T2/dashboard/backend/tests/test_physical_policy.py

- Package and format — · python · test/development. 316 lines.
- Role Stage 22: physical execution policy and hardware-absent acceptance harness..
- Entry Python import / console entry point if registered.
- References [Booster_T2/assets/booster_assets/src/booster_assets/motions.py](part_035.md#f-d4ef62dd9e85c9), [Booster_T2/dashboard/backend/app/api/errors.py](part_035.md#f-73a6e8251fb8f0), [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/models/motions.py](part_036.md#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c), [Booster_T2/dashboard/backend/app/services/physical_policy.py](part_042.md#f-a83ed31c73b38e), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/test_common_api.py](part_045.md#f-1fb83a98629850), [Booster_T2/dashboard/backend/tests/test_runtime_manager.py](#f-f899ae9bc4ab3b), [Booster_T2/dashboard/backend/tests/unitree_contract.py](part_049.md#f-b0fbb1447a4450).
- Referenced by No incoming static filename match.
- Definitions test_truth_table_only_the_fully_valid_combination_passes L52, test_every_single_unmet_prerequisite_denies_and_is_named L63, test_production_policy_denies_every_robot L68, test_malformed_acceptance_data_is_refused_not_read_as_accepted L75, _status L83, test_booster_physical_status_is_truthful_and_denied L87, test_unitree_physical_status_never_builds_the_runtime L97, _app L118, _post L127, test_acceptance_alone_never_enables_physical_execution L131, test_the_complete_enable_path_exists_and_still_obeys_every_other_gate L143, test_an_accepted_unitree_still_needs_its_own_session_and_runtime L170, test_physical_cannot_be_reached_by_any_route_field_alias_or_direct_call L203, test_switching_and_reconnecting_never_open_physical L218, _env_names L231, test_no_environment_variable_can_enable_physical_execution L248, test_the_test_only_override_cannot_leak_into_production L262, _Registry L282, _Gate L290, test_each_lifecycle_refusal_is_its_own_unmet_prerequisite L305, test_the_unitree_adapter_reports_every_r1_prerequisite L312, accepted_port L147, Active L178, Open L188, adapter L283, active L286, __init__ L291, command_block L294, __init__ L179, adapter L182, active L185, command_block L189.

**Original source with line numbers**

```python
    1  """Stage 22: physical execution policy and hardware-absent acceptance harness.
    2  
    3  Production denies physical execution for every robot in every state. A test
    4  can inject an accepting policy (create_app(physical_policy=...)) to prove the
    5  remaining gates still decide and that the architecture has a complete,
    6  explicit enable path. Nothing reaches hardware: the only "hardware" transport
    7  used is a fake RPC callable.
    8  """
    9  
   10  from __future__ import annotations
   11  
   12  import ast
   13  import itertools
   14  import re
   15  from pathlib import Path
   16  
   17  import pytest
   18  from fastapi.testclient import TestClient
   19  
   20  from app.config.settings import Settings
   21  from app.main import create_app
   22  from app.models.motions import MotionMode, MotionRequestBody, PhysicalPrerequisite
   23  from app.robots.booster_t2 import BoosterT2Adapter
   24  from app.robots.booster_t2.actions import load_action_package
   25  from app.robots.registry import RobotRegistry
   26  from app.robots.unitree_r1 import UnitreeR1Adapter
   27  from app.services.errors import ApiProblem
   28  from app.services.physical_policy import (
   29      PREREQUISITE_NAMES,
   30      PRODUCTION_ACCEPTANCE,
   31      PRODUCTION_POLICY,
   32      HardwareAcceptance,
   33      PhysicalExecutionPolicy,
   34      PhysicalExecutionService,
   35      PhysicalFacts,
   36      PhysicalInputs,
   37      decide,
   38  )
   39  from tests.conftest import LOCAL, FakeRosFeed
   40  from tests.test_common_api import _error, _no_unitree_runtime
   41  from tests.test_runtime_manager import unitree
   42  from tests.unitree_contract import RecordingLoader
   43  
   44  APP = Path(__file__).resolve().parents[1] / "app"
   45  pkg = load_action_package()
   46  ACCEPT_BOOSTER = PhysicalExecutionPolicy(acceptance={"booster_t2": "ACCEPTED", "unitree_r1": "NOT_ACCEPTED"}, policy_enabled=True)
   47  
   48  
   49  # ---- the decision ------------------------------------------------------------------------------------
   50  
   51  
   52  def test_truth_table_only_the_fully_valid_combination_passes():
   53      allowed = []
   54      for values in itertools.product((True, False), repeat=len(PREREQUISITE_NAMES)):
   55          ok, missing = decide(PhysicalInputs(*values))
   56          assert ok is all(values) and missing == [n for n, v in zip(PREREQUISITE_NAMES, values) if not v]
   57          if ok:
   58              allowed.append(values)
   59      assert allowed == [(True,) * len(PREREQUISITE_NAMES)]  # 1 of 4096
   60  
   61  
   62  @pytest.mark.parametrize("unmet", PREREQUISITE_NAMES)
   63  def test_every_single_unmet_prerequisite_denies_and_is_named(unmet):
   64      ok, missing = decide(PhysicalInputs(**{n: n != unmet for n in PREREQUISITE_NAMES}))
   65      assert ok is False and missing == [unmet]
   66  
   67  
   68  def test_production_policy_denies_every_robot():
   69      assert dict(PRODUCTION_ACCEPTANCE) == {"booster_t2": HardwareAcceptance.NOT_ACCEPTED, "unitree_r1": HardwareAcceptance.NOT_ACCEPTED}
   70      assert PRODUCTION_POLICY.policy_enabled is False
   71      assert PRODUCTION_POLICY.acceptance("booster_t2") == PRODUCTION_POLICY.acceptance("robot_x") == HardwareAcceptance.NOT_ACCEPTED
   72  
   73  
   74  @pytest.mark.parametrize("acceptance,enabled", [({"booster_t2": "yes"}, False), ({"booster_t2": True}, False), ({}, "true"), ({}, 1)])
   75  def test_malformed_acceptance_data_is_refused_not_read_as_accepted(acceptance, enabled):
   76      with pytest.raises(ValueError):
   77          PhysicalExecutionPolicy(acceptance=acceptance, policy_enabled=enabled)
   78  
   79  
   80  # ---- status for both robots (no runtime built) -----------------------------------------------------------
   81  
   82  
   83  def _status(client, robot):
   84      return client.get(f"/api/robots/{robot}/motions/status").json()["physical"]
   85  
   86  
   87  def test_booster_physical_status_is_truthful_and_denied(live_ros_client):
   88      physical = _status(live_ros_client, "booster_t2")
   89      assert (physical["software_execution_ready"], physical["physical_backend_configured"], physical["hardware_acceptance"],
   90              physical["physical_policy_enabled"], physical["physical_execution_allowed"]) == (True, False, "NOT_ACCEPTED", False, False)
   91      assert physical["reasons"] == ["backend_configured", "policy_enabled", "robot_prerequisites_met", "hardware_accepted"]
   92      prereq = {p["key"]: p["ok"] for p in physical["prerequisites"]}
   93      assert prereq["link_connected"] is True and prereq["runtime_ready"] is True  # connected and healthy, still denied
   94      assert prereq["action_interface"] is True and prereq["port_physical_gate"] is False
   95  
   96  
   97  def test_unitree_physical_status_never_builds_the_runtime():
   98      loader = RecordingLoader()
   99      adapter = unitree(loader)
  100      app = create_app(Settings(mock_mode=False), feed=FakeRosFeed().robot_live(), run_background=False,
  101                       registry=RobotRegistry([BoosterT2Adapter(), adapter]))
  102      with TestClient(app, **LOCAL) as client:
  103          physical = _status(client, "unitree_r1")
  104          prereq = {p["key"]: p["ok"] for p in physical["prerequisites"]}
  105          assert physical["physical_execution_allowed"] is False and physical["hardware_acceptance"] == "NOT_ACCEPTED"
  106          # The test config names an interface and owns DDS: configured, and still denied by everything else.
  107          assert physical["physical_backend_configured"] is True
  108          assert (prereq["commands_enabled"], prereq["runtime_loaded"], prereq["dds_owned"]) == (False, False, True)
  109          assert prereq["initialized"] is None and prereq["armed"] is None  # unknown, never faked
  110          assert {"target_active", "runtime_ready"} & set(physical["reasons"])
  111          _no_unitree_runtime(client)
  112      assert loader.calls == []
  113  
  114  
  115  # ---- the future enable path (injected acceptance, fake RPC; never hardware) ------------------------------------
  116  
  117  
  118  def _app(policy, port_factory, robot_live=True):
  119      booster = BoosterT2Adapter(action_port_factory=port_factory)
  120      feed = FakeRosFeed()
  121      if robot_live:
  122          feed.robot_live()
  123      return create_app(Settings(mock_mode=False), feed=feed, run_background=False,
  124                        registry=RobotRegistry([booster, UnitreeR1Adapter()]), physical_policy=policy), feed
  125  
  126  
  127  def _post(client, mode="physical", robot="booster_t2", action="wave_hand", **body):
  128      return client.post(f"/api/robots/{robot}/motions/{action}/request", json={"mode": mode, **body})
  129  
  130  
  131  def test_acceptance_alone_never_enables_physical_execution():
  132      sent = []
  133      port = lambda: pkg.create_port(rpc_call=lambda api, body, t: sent.append(api) or (0, ""))  # noqa: E731 - configured backend, port gate off
  134      app, _ = _app(ACCEPT_BOOSTER, port)
  135      with TestClient(app, **LOCAL) as client:
  136          physical = _status(client, "booster_t2")
  137          assert physical["physical_backend_configured"] is True and physical["hardware_acceptance"] == "ACCEPTED"
  138          assert physical["reasons"] == ["robot_prerequisites_met"]  # the Booster port's own physical switch is off
  139          assert _error(_post(client), "COMMAND_DISABLED")["details"]["missing"] == ["robot_prerequisites_met"]
  140      assert sent == []
  141  
  142  
  143  def test_the_complete_enable_path_exists_and_still_obeys_every_other_gate():
  144      """Hypothetical accepted robot with every gate open: the software path reaches the (fake) RPC."""
  145      sent = []
  146  
  147      def accepted_port():
  148          return pkg.BoosterActionPort(
  149              simulation=pkg.MockActionBackend(),
  150              hardware=pkg.RosRpcActionBackend(lambda api, body, t: sent.append((api, body)) or (0, "")),
  151              physical_enabled=True,
  152          )
  153  
  154      app, feed = _app(ACCEPT_BOOSTER, accepted_port)
  155      with TestClient(app, **LOCAL) as client:
  156          assert _status(client, "booster_t2")["physical_execution_allowed"] is True
  157          record = _post(client, request_id="hw-1").json()
  158          assert (record["state"], record["backend"], record["physical"]) == ("ACKNOWLEDGED", "hardware", True)
  159          assert sent == [(2005, '{"hand_action":0,"hand_index":1}')]
  160          # Offline telemetry does not block SDK submission; unsupported APIs still do.
  161          feed.robot_live(False)
  162          feed.cache.clear()
  163          assert _post(client).json()["state"] == "ACKNOWLEDGED"
  164          feed.robot_live()
  165          assert _post(client, action="mode_damping").json()["state"] == "ACKNOWLEDGED"
  166          assert _post(client, action="dance").json()["state"] == "REJECTED"  # not supported on T2: validation
  167      assert len(sent) == 3
  168  
  169  
  170  def test_an_accepted_unitree_still_needs_its_own_session_and_runtime():
  171      policy = PhysicalExecutionPolicy(acceptance={"unitree_r1": "ACCEPTED"}, policy_enabled=True)
  172      facts = PhysicalFacts(True, True, "configured", (
  173          PhysicalPrerequisite(key="commands_enabled", name="", ok=True),
  174          PhysicalPrerequisite(key="initialized", name="", ok=True),
  175          PhysicalPrerequisite(key="armed", name="", ok=False),
  176      ))
  177  
  178      class Active:
  179          def __init__(self, robot):
  180              self.robot = robot
  181  
  182          def adapter(self, robot_id):
  183              return type("A", (), {"availability": lambda self, k: type("S", (), {"available": True})()})()
  184  
  185          def active(self):
  186              return type("D", (), {"id": self.robot})()
  187  
  188      class Open:
  189          def command_block(self, *a):
  190              return None
  191  
  192      service = PhysicalExecutionService(Active("unitree_r1"), Open(), policy)
  193      status = service.evaluate("unitree_r1", facts)
  194      assert status.physical_execution_allowed is False and status.reasons == ["robot_prerequisites_met"]  # not armed
  195      armed = PhysicalFacts(True, True, "configured", tuple(p.model_copy(update={"ok": True}) for p in facts.robot_prerequisites))
  196      assert service.evaluate("unitree_r1", armed).physical_execution_allowed is True  # the theoretical path
  197      assert PhysicalExecutionService(Active("unitree_r1"), Open()).evaluate("unitree_r1", armed).physical_execution_allowed is False
  198  
  199  
  200  # ---- bypass attempts -----------------------------------------------------------------------------------------------
  201  
  202  
  203  def test_physical_cannot_be_reached_by_any_route_field_alias_or_direct_call(live_ros_client, ros_feed):
  204      for body in ({"physical": True}, {"hardware_acceptance": "ACCEPTED"}, {"policy_enabled": True}):
  205          response = _post(live_ros_client, **body)
  206          assert response.status_code in (409, 422), body  # refused, or an unknown field rejected
  207      assert _error(live_ros_client.post("/api/motions/wave_hand/request", json={"mode": "physical"}), "COMMAND_DISABLED")  # legacy
  208      _error(_post(live_ros_client, robot="active"), "EXPLICIT_ROBOT_REQUIRED")
  209      service = live_ros_client.app.state.services.motion_requests
  210      with pytest.raises(ApiProblem) as refused:
  211          service.request("booster_t2", "wave_hand", MotionRequestBody(mode=MotionMode.PHYSICAL))
  212      assert refused.value.details["reason"] == "physical_execution_disabled"
  213      for _ in range(3):  # no cached decision: evaluated again on every read
  214          assert _status(live_ros_client, "booster_t2")["physical_execution_allowed"] is False
  215      assert ros_feed.published == [] and live_ros_client.get("/api/robots/booster_t2/motions/log").json() == []
  216  
  217  
  218  def test_switching_and_reconnecting_never_open_physical(monkeypatch, live_ros_client):
  219      manager = live_ros_client.app.state.services.runtime_manager
  220      monkeypatch.setattr(manager, "_switching", ("booster_t2", "unitree_r1"))
  221      assert "not_switching" in _status(live_ros_client, "booster_t2")["reasons"]
  222      assert _error(_post(live_ros_client), "RUNTIME_UNAVAILABLE")["details"]["reason"] == "switching"
  223  
  224  
  225  # ---- no backdoor --------------------------------------------------------------------------------------------------
  226  
  227  
  228  _ENV_READERS = {"get", "getenv", "_env_bool", "_env_int", "_env_float", "_env_str"}
  229  
  230  
  231  def _env_names() -> set[str]:
  232      """Every environment variable the backend reads (literal names and *_ENV constants)."""
  233      names = set()
  234      for path in APP.rglob("*.py"):
  235          tree = ast.parse(path.read_text())
  236          for node in ast.walk(tree):
  237              if isinstance(node, ast.Call):
  238                  fn = node.func.attr if isinstance(node.func, ast.Attribute) else getattr(node.func, "id", "")
  239                  owner = ast.unparse(node.func.value) if isinstance(node.func, ast.Attribute) else ""
  240                  if fn in _ENV_READERS and ("environ" in owner or fn != "get"):
  241                      names |= {a.value for a in node.args if isinstance(a, ast.Constant) and isinstance(a.value, str)}
  242              if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id.endswith("_ENV") for t in node.targets):
  243                  if isinstance(node.value, ast.Constant):
  244                      names.add(node.value.value)
  245      return names
  246  
  247  
  248  def test_no_environment_variable_can_enable_physical_execution(monkeypatch):
  249      names = _env_names()
  250      assert {"DASHBOARD_MOCK_MODE", "DASHBOARD_UNITREE_R1_INTERFACE", "DASHBOARD_UNITREE_R1_SIM_SESSION"} <= names  # the audit sees them
  251      assert {n for n in names if re.search(r"PHYSICAL|ACCEPT|ENABLE|HARDWARE|REAL_ROBOT|ARM", n)} == set()
  252      for name in ("ENABLE_REAL_ROBOT", "DASHBOARD_PHYSICAL_EXECUTION", "DASHBOARD_HARDWARE_ACCEPTED", "BOOSTER_T2_PHYSICAL",
  253                   "DASHBOARD_UNITREE_R1_ENABLE_COMMANDS", "PHYSICAL_EXECUTION_ALLOWED"):
  254          monkeypatch.setenv(name, "true")
  255      monkeypatch.setenv("DASHBOARD_UNITREE_R1_SIM_SESSION", "armed")  # simulation only
  256      app = create_app(Settings(mock_mode=False), feed=FakeRosFeed().robot_live(), run_background=False)
  257      with TestClient(app, **LOCAL) as client:
  258          for robot in ("booster_t2", "unitree_r1"):
  259              assert _status(client, robot)["physical_execution_allowed"] is False
  260  
  261  
  262  def test_the_test_only_override_cannot_leak_into_production():
  263      main = (APP / "main.py").read_text()
  264      assert "app = create_app()" in main  # production: no injected policy
  265      for path in APP.rglob("*.py"):
  266          tree = ast.parse(path.read_text())
  267          for node in ast.walk(tree):
  268              if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "PhysicalExecutionPolicy":
  269                  assert path.name == "physical_policy.py", path
  270              if isinstance(node, ast.Attribute) and node.attr == "ACCEPTED" and getattr(node.value, "id", "") == "HardwareAcceptance":
  271                  assert path.name == "physical_policy.py", path  # only the comparison, never an assignment elsewhere
  272      text = (APP / "services" / "physical_policy.py").read_text()
  273      assert re.search(r'"booster_t2": HardwareAcceptance\.NOT_ACCEPTED', text) and re.search(r'"unitree_r1": HardwareAcceptance\.NOT_ACCEPTED', text)
  274  
  275  
  276  # ---- the policy's own lifecycle prerequisites (not masked by the command guard) ------------------------------------
  277  
  278  ALL_MET = PhysicalFacts(True, True, "configured", (PhysicalPrerequisite(key="robot", name="robot", ok=True),))
  279  ACCEPT_ALL = PhysicalExecutionPolicy(acceptance={"booster_t2": "ACCEPTED"}, policy_enabled=True)
  280  
  281  
  282  class _Registry:
  283      def adapter(self, robot_id):
  284          return type("A", (), {"availability": lambda self, k: type("S", (), {"available": True})()})()
  285  
  286      def active(self):
  287          return type("D", (), {"id": "booster_t2"})()
  288  
  289  
  290  class _Gate:
  291      def __init__(self, reason=None):
  292          self.reason = reason
  293  
  294      def command_block(self, robot_id, command, kind):
  295          if self.reason is None:
  296              return None
  297          return ApiProblem("RUNTIME_UNAVAILABLE", f"refused: {self.reason}", details={"reason": self.reason})
  298  
  299  
  300  @pytest.mark.parametrize("reason,unmet", [
  301      ("robot_offline", "link_connected"), ("connection_error", "link_connected"), ("connecting", "link_connected"),
  302      ("reconnecting", "link_connected"), ("command_path_degraded", "link_connected"), ("telemetry_stale", "telemetry_fresh"),
  303      ("runtime_failed", "runtime_ready"), ("runtime_unavailable", "runtime_ready"), ("switching", "not_switching"),
  304  ])
  305  def test_each_lifecycle_refusal_is_its_own_unmet_prerequisite(reason, unmet):
  306      service = PhysicalExecutionService(_Registry(), _Gate(reason), ACCEPT_ALL)
  307      status = service.evaluate("booster_t2", ALL_MET)
  308      assert status.physical_execution_allowed is False and status.reasons == [unmet]
  309      assert PhysicalExecutionService(_Registry(), _Gate(None), ACCEPT_ALL).evaluate("booster_t2", ALL_MET).physical_execution_allowed is True
  310  
  311  
  312  def test_the_unitree_adapter_reports_every_r1_prerequisite():
  313      keys = [p.key for p in UnitreeR1Adapter().physical_facts().robot_prerequisites]
  314      assert keys == ["commands_enabled", "runtime_loaded", "initialized", "armed", "dds_owned"]
  315      facts = {p.key: p.ok for p in UnitreeR1Adapter().physical_facts().robot_prerequisites}
  316      assert facts["commands_enabled"] is False and facts["armed"] is None
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 22: physical execution policy and hardware-absent acceptance harness. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Production denies physical execution for every robot in every state. A test | Statement / continuation | Contributes Production denies physical execution for every robot in every state. A test to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | can inject an accepting policy (create_app(physical_policy=...)) to prove the | Statement / continuation | Contributes can inject an accepting policy (create_app(physical_policy=...)) to prove the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | remaining gates still decide and that the architecture has a complete, | Statement / continuation | Contributes remaining gates still decide and that the architecture has a complete, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | explicit enable path. Nothing reaches hardware: the only "hardware" transport | Statement / continuation | Contributes explicit enable path. Nothing reaches hardware: the only "hardware" transport to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | used is a fake RPC callable. | Statement / continuation | Contributes used is a fake RPC callable. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | import itertools | Python import | import itertools | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | import re | Python import | import re | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.models.motions import MotionMode, MotionRequestBody, PhysicalPrerequisite | Python import | from app.models.motions import MotionMode, MotionRequestBody, PhysicalPrerequisite | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from app.robots.booster_t2.actions import load_action_package | Python import | from app.robots.booster_t2.actions import load_action_package | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.robots.unitree_r1 import UnitreeR1Adapter | Python import | from app.robots.unitree_r1 import UnitreeR1Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.services.physical_policy import ( | Python import | from app.services.physical_policy import PREREQUISITE_NAMES, PRODUCTION_ACCEPTANCE, PRODUCTION_POLICY, HardwareAcceptance, PhysicalExecutionPolicy, PhysicalExecutionService, … | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | PREREQUISITE_NAMES, | Statement / continuation | Contributes PREREQUISITE_NAMES, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | PRODUCTION_ACCEPTANCE, | Statement / continuation | Contributes PRODUCTION_ACCEPTANCE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | PRODUCTION_POLICY, | Statement / continuation | Contributes PRODUCTION_POLICY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | HardwareAcceptance, | Statement / continuation | Contributes HardwareAcceptance, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | PhysicalExecutionPolicy, | Statement / continuation | Contributes PhysicalExecutionPolicy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | PhysicalExecutionService, | Statement / continuation | Contributes PhysicalExecutionService, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | PhysicalFacts, | Statement / continuation | Contributes PhysicalFacts, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | PhysicalInputs, | Statement / continuation | Contributes PhysicalInputs, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | decide, | Statement / continuation | Contributes decide, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | from tests.conftest import LOCAL, FakeRosFeed | Python import | from tests.conftest import LOCAL, FakeRosFeed | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 40 | from tests.test_common_api import _error, _no_unitree_runtime | Python import | from tests.test_common_api import _error, _no_unitree_runtime | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 41 | from tests.test_runtime_manager import unitree | Python import | from tests.test_runtime_manager import unitree | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 42 | from tests.unitree_contract import RecordingLoader | Python import | from tests.unitree_contract import RecordingLoader | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | APP = Path(__file__).resolve().parents[1] / "app" | Assignment / annotation | Updates APP from Path(__file__).resolve().parents[1] / 'app'. | Evaluated in module / file scope; state changes may affect later calls. | APP |
| 45 | pkg = load_action_package() | Assignment / annotation | Updates pkg from load_action_package(). | Evaluated in module / file scope; state changes may affect later calls. | pkg |
| 46 | ACCEPT_BOOSTER = PhysicalExecutionPolicy(acceptance={"booster_t2": "ACCEPTED", "unitree_r1": "NOT_ACCEPTED"}, policy_enabled=True) | Assignment / annotation | Updates ACCEPT_BOOSTER from PhysicalExecutionPolicy(acceptance={'booster_t2': 'ACCEPTED', 'unitree_r1': 'NOT_ACCEPTED'}, policy_enabled=True). | Evaluated in module / file scope; state changes may affect later calls. | ACCEPT_BOOSTER |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | # ---- the decision ------------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | def test_truth_table_only_the_fully_valid_combination_passes(): | Function definition | Binds test_truth_table_only_the_fully_valid_combination_passes with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_truth_table_only_the_fully_valid_combination_passes |
| 53 | allowed = [] | Assignment / annotation | Updates allowed from []. | Evaluated in test_truth_table_only_the_fully_valid_combination_passes; state changes may affect later calls. | allowed |
| 54 | for values in itertools.product((True, False), repeat=len(PREREQUISITE_NAMES)): | Iteration | Binds values for members of itertools.product((True, False), repeat=len(PREREQUISITE_NAMES)). | Repeats the enclosed operations in test_truth_table_only_the_fully_valid_combination_passes. | Loop body |
| 55 | ok, missing = decide(PhysicalInputs(*values)) | Assignment / annotation | Updates (ok, missing) from decide(PhysicalInputs(*values)). | Evaluated in test_truth_table_only_the_fully_valid_combination_passes; state changes may affect later calls. | (ok, missing) |
| 56 | assert ok is all(values) and missing == [n for n, v in zip(PREREQUISITE_NAMES, values) if not v] | Assertion | Checks ok is all(values) and missing == [n for n, v in zip(PREREQUISITE_NAMES, values) if not v]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 57 | if ok: | Conditional | Checks ok. | Only the matching branch executes in test_truth_table_only_the_fully_valid_combination_passes. | Branch body |
| 58 | allowed.append(values) | Function or method call | Applies allowed.append to values. | Runs when test_truth_table_only_the_fully_valid_combination_passes reaches the expression. | allowed.append |
| 59 | assert allowed == [(True,) * len(PREREQUISITE_NAMES)]  # 1 of 4096 | Assertion | Checks allowed == [(True,) * len(PREREQUISITE_NAMES)]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | @pytest.mark.parametrize("unmet", PREREQUISITE_NAMES) | Function or method call | Applies pytest.mark.parametrize to 'unmet', PREREQUISITE_NAMES. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 63 | def test_every_single_unmet_prerequisite_denies_and_is_named(unmet): | Function definition | Binds test_every_single_unmet_prerequisite_denies_and_is_named with arguments unmet . | Defines the callable during module or class initialization; body runs on invocation. | test_every_single_unmet_prerequisite_denies_and_is_named |
| 64 | ok, missing = decide(PhysicalInputs(**{n: n != unmet for n in PREREQUISITE_NAMES})) | Assignment / annotation | Updates (ok, missing) from decide(PhysicalInputs(**{n: n != unmet for n in PREREQUISITE_NAMES})). | Evaluated in test_every_single_unmet_prerequisite_denies_and_is_named; state changes may affect later calls. | (ok, missing) |
| 65 | assert ok is False and missing == [unmet] | Assertion | Checks ok is False and missing == [unmet]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | def test_production_policy_denies_every_robot(): | Function definition | Binds test_production_policy_denies_every_robot with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_production_policy_denies_every_robot |
| 69 | assert dict(PRODUCTION_ACCEPTANCE) == {"booster_t2": HardwareAcceptance.NOT_ACCEPTED, "unitree_r1": HardwareAcceptance.NOT_ACCEPTED} | Assertion | Checks dict(PRODUCTION_ACCEPTANCE) == {'booster_t2': HardwareAcceptance.NOT_ACCEPTED, 'unitree_r1': HardwareAcceptance.NOT_ACCEPTED}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 70 | assert PRODUCTION_POLICY.policy_enabled is False | Assertion | Checks PRODUCTION_POLICY.policy_enabled is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 71 | assert PRODUCTION_POLICY.acceptance("booster_t2") == PRODUCTION_POLICY.acceptance("robot_x") == HardwareAcceptance.NOT_ACCEPTED | Assertion | Checks PRODUCTION_POLICY.acceptance('booster_t2') == PRODUCTION_POLICY.acceptance('robot_x') == HardwareAcceptance.NOT_ACCEPTED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | @pytest.mark.parametrize("acceptance,enabled", [({"booster_t2": "yes"}, False), ({"booster_t2": True}, False), ({}, "true"), ({}, 1)]) | Function or method call | Applies pytest.mark.parametrize to 'acceptance,enabled', [({'booster_t2': 'yes'}, False), ({'booster_t2': True}, False), ({}, 'true'), ({}, 1)]. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 75 | def test_malformed_acceptance_data_is_refused_not_read_as_accepted(acceptance, enabled): | Function definition | Binds test_malformed_acceptance_data_is_refused_not_read_as_accepted with arguments acceptance, enabled . | Defines the callable during module or class initialization; body runs on invocation. | test_malformed_acceptance_data_is_refused_not_read_as_accepted |
| 76 | with pytest.raises(ValueError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 77 | PhysicalExecutionPolicy(acceptance=acceptance, policy_enabled=enabled) | Function or method call | Applies PhysicalExecutionPolicy to the configured arguments. | Runs when test_malformed_acceptance_data_is_refused_not_read_as_accepted reaches the expression. | PhysicalExecutionPolicy |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | # ---- status for both robots (no runtime built) ----------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | def _status(client, robot): | Function definition | Binds _status with arguments client, robot . | Defines the callable during module or class initialization; body runs on invocation. | _status |
| 84 | return client.get(f"/api/robots/{robot}/motions/status").json()["physical"] | Return | Exits with client.get(f'/api/robots/{robot}/motions/status').json()['physical']. | Control and any result return to the caller. | Caller |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | def test_booster_physical_status_is_truthful_and_denied(live_ros_client): | Function definition | Binds test_booster_physical_status_is_truthful_and_denied with arguments live_ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_physical_status_is_truthful_and_denied |
| 88 | physical = _status(live_ros_client, "booster_t2") | Assignment / annotation | Updates physical from _status(live_ros_client, 'booster_t2'). | Evaluated in test_booster_physical_status_is_truthful_and_denied; state changes may affect later calls. | physical |
| 89 | assert (physical["software_execution_ready"], physical["physical_backend_configured"], physical["hardware_acceptance"], | Assertion | Checks (physical['software_execution_ready'], physical['physical_backend_configured'], physical['hardware_acceptance'], physical['physical_policy_enabled'],…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 90 | physical["physical_policy_enabled"], physical["physical_execution_allowed"]) == (True, False, "NOT_ACCEPTED", False, False) | Statement / continuation | Contributes physical["physical_policy_enabled"], physical["physical_execution_allowed"]) == (True, False, "NOT_ACCEPTED", False, False) to the surrounding expression, declaration or configuration. | Interpreted in test_booster_physical_status_is_truthful_and_denied; effects depend on adjacent lines. | Enclosing construct |
| 91 | assert physical["reasons"] == ["backend_configured", "policy_enabled", "robot_prerequisites_met", "hardware_accepted"] | Assertion | Checks physical['reasons'] == ['backend_configured', 'policy_enabled', 'robot_prerequisites_met', 'hardware_accepted']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 92 | prereq = {p["key"]: p["ok"] for p in physical["prerequisites"]} | Assignment / annotation | Updates prereq from {p['key']: p['ok'] for p in physical['prerequisites']}. | Evaluated in test_booster_physical_status_is_truthful_and_denied; state changes may affect later calls. | prereq |
| 93 | assert prereq["link_connected"] is True and prereq["runtime_ready"] is True  # connected and healthy, still denied | Assertion | Checks prereq['link_connected'] is True and prereq['runtime_ready'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 94 | assert prereq["action_interface"] is True and prereq["port_physical_gate"] is False | Assertion | Checks prereq['action_interface'] is True and prereq['port_physical_gate'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | def test_unitree_physical_status_never_builds_the_runtime(): | Function definition | Binds test_unitree_physical_status_never_builds_the_runtime with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_physical_status_never_builds_the_runtime |
| 98 | loader = RecordingLoader() | Assignment / annotation | Updates loader from RecordingLoader(). | Evaluated in test_unitree_physical_status_never_builds_the_runtime; state changes may affect later calls. | loader |
| 99 | adapter = unitree(loader) | Assignment / annotation | Updates adapter from unitree(loader). | Evaluated in test_unitree_physical_status_never_builds_the_runtime; state changes may affect later calls. | adapter |
| 100 | app = create_app(Settings(mock_mode=False), feed=FakeRosFeed().robot_live(), run_background=False, | Assignment / annotation | Updates app from create_app(Settings(mock_mode=False), feed=FakeRosFeed().robot_live(), run_background=False, registry=RobotRegistry([BoosterT2Adapter(), adapter])). | Evaluated in test_unitree_physical_status_never_builds_the_runtime; state changes may affect later calls. | app |
| 101 | registry=RobotRegistry([BoosterT2Adapter(), adapter])) | Function or method call | Applies RobotRegistry to [BoosterT2Adapter(), adapter]. | Runs when test_unitree_physical_status_never_builds_the_runtime reaches the expression. | RobotRegistry |
| 102 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 103 | physical = _status(client, "unitree_r1") | Assignment / annotation | Updates physical from _status(client, 'unitree_r1'). | Evaluated in test_unitree_physical_status_never_builds_the_runtime; state changes may affect later calls. | physical |
| 104 | prereq = {p["key"]: p["ok"] for p in physical["prerequisites"]} | Assignment / annotation | Updates prereq from {p['key']: p['ok'] for p in physical['prerequisites']}. | Evaluated in test_unitree_physical_status_never_builds_the_runtime; state changes may affect later calls. | prereq |
| 105 | assert physical["physical_execution_allowed"] is False and physical["hardware_acceptance"] == "NOT_ACCEPTED" | Assertion | Checks physical['physical_execution_allowed'] is False and physical['hardware_acceptance'] == 'NOT_ACCEPTED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 106 | # The test config names an interface and owns DDS: configured, and still denied by everything else. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 107 | assert physical["physical_backend_configured"] is True | Assertion | Checks physical['physical_backend_configured'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 108 | assert (prereq["commands_enabled"], prereq["runtime_loaded"], prereq["dds_owned"]) == (False, False, True) | Assertion | Checks (prereq['commands_enabled'], prereq['runtime_loaded'], prereq['dds_owned']) == (False, False, True). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 109 | assert prereq["initialized"] is None and prereq["armed"] is None  # unknown, never faked | Assertion | Checks prereq['initialized'] is None and prereq['armed'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 110 | assert {"target_active", "runtime_ready"} & set(physical["reasons"]) | Assertion | Checks {'target_active', 'runtime_ready'} & set(physical['reasons']). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 111 | _no_unitree_runtime(client) | Function or method call | Applies _no_unitree_runtime to client. | Runs when test_unitree_physical_status_never_builds_the_runtime reaches the expression. | _no_unitree_runtime |
| 112 | assert loader.calls == [] | Assertion | Checks loader.calls == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | # ---- the future enable path (injected acceptance, fake RPC; never hardware) ------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | def _app(policy, port_factory, robot_live=True): | Function definition | Binds _app with arguments policy, port_factory, robot_live=True . | Defines the callable during module or class initialization; body runs on invocation. | _app |
| 119 | booster = BoosterT2Adapter(action_port_factory=port_factory) | Assignment / annotation | Updates booster from BoosterT2Adapter(action_port_factory=port_factory). | Evaluated in _app; state changes may affect later calls. | booster |
| 120 | feed = FakeRosFeed() | Assignment / annotation | Updates feed from FakeRosFeed(). | Evaluated in _app; state changes may affect later calls. | feed |
| 121 | if robot_live: | Conditional | Checks robot_live. | Only the matching branch executes in _app. | Branch body |
| 122 | feed.robot_live() | Function or method call | Applies feed.robot_live to the configured arguments. | Runs when _app reaches the expression. | feed.robot_live |
| 123 | return create_app(Settings(mock_mode=False), feed=feed, run_background=False, | Return | Exits with (create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=RobotRegistry([booster, UnitreeR1Adapter()]), physical_policy=p…. | Control and any result return to the caller. | Caller |
| 124 | registry=RobotRegistry([booster, UnitreeR1Adapter()]), physical_policy=policy), feed | Function or method call | Applies RobotRegistry to [booster, UnitreeR1Adapter()]. | Runs when _app reaches the expression. | RobotRegistry |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | def _post(client, mode="physical", robot="booster_t2", action="wave_hand", **body): | Function definition | Binds _post with arguments client, mode='physical', robot='booster_t2', action='wave_hand', **body . | Defines the callable during module or class initialization; body runs on invocation. | _post |
| 128 | return client.post(f"/api/robots/{robot}/motions/{action}/request", json={"mode": mode, **body}) | Return | Exits with client.post(f'/api/robots/{robot}/motions/{action}/request', json={'mode': mode, **body}). | Control and any result return to the caller. | Caller |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | def test_acceptance_alone_never_enables_physical_execution(): | Function definition | Binds test_acceptance_alone_never_enables_physical_execution with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_acceptance_alone_never_enables_physical_execution |
| 132 | sent = [] | Assignment / annotation | Updates sent from []. | Evaluated in test_acceptance_alone_never_enables_physical_execution; state changes may affect later calls. | sent |
| 133 | port = lambda: pkg.create_port(rpc_call=lambda api, body, t: sent.append(api) or (0, ""))  # noqa: E731 - configured backend, port gate off | Assignment / annotation | Updates port from lambda: pkg.create_port(rpc_call=lambda api, body, t: sent.append(api) or (0, '')). | Evaluated in test_acceptance_alone_never_enables_physical_execution; state changes may affect later calls. | port |
| 134 | app, _ = _app(ACCEPT_BOOSTER, port) | Assignment / annotation | Updates (app, _) from _app(ACCEPT_BOOSTER, port). | Evaluated in test_acceptance_alone_never_enables_physical_execution; state changes may affect later calls. | (app, _) |
| 135 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 136 | physical = _status(client, "booster_t2") | Assignment / annotation | Updates physical from _status(client, 'booster_t2'). | Evaluated in test_acceptance_alone_never_enables_physical_execution; state changes may affect later calls. | physical |
| 137 | assert physical["physical_backend_configured"] is True and physical["hardware_acceptance"] == "ACCEPTED" | Assertion | Checks physical['physical_backend_configured'] is True and physical['hardware_acceptance'] == 'ACCEPTED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 138 | assert physical["reasons"] == ["robot_prerequisites_met"]  # the Booster port's own physical switch is off | Assertion | Checks physical['reasons'] == ['robot_prerequisites_met']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 139 | assert _error(_post(client), "COMMAND_DISABLED")["details"]["missing"] == ["robot_prerequisites_met"] | Assertion | Checks _error(_post(client), 'COMMAND_DISABLED')['details']['missing'] == ['robot_prerequisites_met']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 140 | assert sent == [] | Assertion | Checks sent == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | def test_the_complete_enable_path_exists_and_still_obeys_every_other_gate(): | Function definition | Binds test_the_complete_enable_path_exists_and_still_obeys_every_other_gate with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_complete_enable_path_exists_and_still_obeys_every_other_gate |
| 144 | """Hypothetical accepted robot with every gate open: the software path reaches the (fake) RPC.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 145 | sent = [] | Assignment / annotation | Updates sent from []. | Evaluated in test_the_complete_enable_path_exists_and_still_obeys_every_other_gate; state changes may affect later calls. | sent |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | def accepted_port(): | Function definition | Binds accepted_port with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | accepted_port |
| 148 | return pkg.BoosterActionPort( | Return | Exits with pkg.BoosterActionPort(simulation=pkg.MockActionBackend(), hardware=pkg.RosRpcActionBackend(lambda api, body, t: sent.append((api, body)) or (0, …. | Control and any result return to the caller. | Caller |
| 149 | simulation=pkg.MockActionBackend(), | Function or method call | Applies pkg.MockActionBackend to the configured arguments. | Runs when test_the_complete_enable_path_exists_and_still_obeys_every_other_gate.accepted_port reaches the expression. | pkg.MockActionBackend |
| 150 | hardware=pkg.RosRpcActionBackend(lambda api, body, t: sent.append((api, body)) or (0, "")), | Function or method call | Applies pkg.RosRpcActionBackend to lambda api, body, t: sent.append((api, body)) or (0, ''). | Runs when test_the_complete_enable_path_exists_and_still_obeys_every_other_gate.accepted_port reaches the expression. | pkg.RosRpcActionBackend |
| 151 | physical_enabled=True, | Statement / continuation | Contributes physical_enabled=True, to the surrounding expression, declaration or configuration. | Interpreted in test_the_complete_enable_path_exists_and_still_obeys_every_other_gate.accepted_port; effects depend on adjacent lines. | Enclosing construct |
| 152 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | app, feed = _app(ACCEPT_BOOSTER, accepted_port) | Assignment / annotation | Updates (app, feed) from _app(ACCEPT_BOOSTER, accepted_port). | Evaluated in test_the_complete_enable_path_exists_and_still_obeys_every_other_gate; state changes may affect later calls. | (app, feed) |
| 155 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 156 | assert _status(client, "booster_t2")["physical_execution_allowed"] is True | Assertion | Checks _status(client, 'booster_t2')['physical_execution_allowed'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 157 | record = _post(client, request_id="hw-1").json() | Assignment / annotation | Updates record from _post(client, request_id='hw-1').json(). | Evaluated in test_the_complete_enable_path_exists_and_still_obeys_every_other_gate; state changes may affect later calls. | record |
| 158 | assert (record["state"], record["backend"], record["physical"]) == ("ACKNOWLEDGED", "hardware", True) | Assertion | Checks (record['state'], record['backend'], record['physical']) == ('ACKNOWLEDGED', 'hardware', True). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 159 | assert sent == [(2005, '{"hand_action":0,"hand_index":1}')] | Assertion | Checks sent == [(2005, '{"hand_action":0,"hand_index":1}')]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 160 | # Offline telemetry does not block SDK submission; unsupported APIs still do. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 161 | feed.robot_live(False) | Function or method call | Applies feed.robot_live to False. | Runs when test_the_complete_enable_path_exists_and_still_obeys_every_other_gate reaches the expression. | feed.robot_live |
| 162 | feed.cache.clear() | Function or method call | Applies feed.cache.clear to the configured arguments. | Runs when test_the_complete_enable_path_exists_and_still_obeys_every_other_gate reaches the expression. | feed.cache.clear |
| 163 | assert _post(client).json()["state"] == "ACKNOWLEDGED" | Assertion | Checks _post(client).json()['state'] == 'ACKNOWLEDGED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 164 | feed.robot_live() | Function or method call | Applies feed.robot_live to the configured arguments. | Runs when test_the_complete_enable_path_exists_and_still_obeys_every_other_gate reaches the expression. | feed.robot_live |
| 165 | assert _post(client, action="mode_damping").json()["state"] == "ACKNOWLEDGED" | Assertion | Checks _post(client, action='mode_damping').json()['state'] == 'ACKNOWLEDGED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 166 | assert _post(client, action="dance").json()["state"] == "REJECTED"  # not supported on T2: validation | Assertion | Checks _post(client, action='dance').json()['state'] == 'REJECTED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 167 | assert len(sent) == 3 | Assertion | Checks len(sent) == 3. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | def test_an_accepted_unitree_still_needs_its_own_session_and_runtime(): | Function definition | Binds test_an_accepted_unitree_still_needs_its_own_session_and_runtime with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_an_accepted_unitree_still_needs_its_own_session_and_runtime |
| 171 | policy = PhysicalExecutionPolicy(acceptance={"unitree_r1": "ACCEPTED"}, policy_enabled=True) | Assignment / annotation | Updates policy from PhysicalExecutionPolicy(acceptance={'unitree_r1': 'ACCEPTED'}, policy_enabled=True). | Evaluated in test_an_accepted_unitree_still_needs_its_own_session_and_runtime; state changes may affect later calls. | policy |
| 172 | facts = PhysicalFacts(True, True, "configured", ( | Assignment / annotation | Updates facts from PhysicalFacts(True, True, 'configured', (PhysicalPrerequisite(key='commands_enabled', name='', ok=True), PhysicalPrerequisite(key='initialized', name='', ok=Tr…. | Evaluated in test_an_accepted_unitree_still_needs_its_own_session_and_runtime; state changes may affect later calls. | facts |
| 173 | PhysicalPrerequisite(key="commands_enabled", name="", ok=True), | Function or method call | Applies PhysicalPrerequisite to the configured arguments. | Runs when test_an_accepted_unitree_still_needs_its_own_session_and_runtime reaches the expression. | PhysicalPrerequisite |
| 174 | PhysicalPrerequisite(key="initialized", name="", ok=True), | Function or method call | Applies PhysicalPrerequisite to the configured arguments. | Runs when test_an_accepted_unitree_still_needs_its_own_session_and_runtime reaches the expression. | PhysicalPrerequisite |
| 175 | PhysicalPrerequisite(key="armed", name="", ok=False), | Function or method call | Applies PhysicalPrerequisite to the configured arguments. | Runs when test_an_accepted_unitree_still_needs_its_own_session_and_runtime reaches the expression. | PhysicalPrerequisite |
| 176 | )) | Statement / continuation | Contributes )) to the surrounding expression, declaration or configuration. | Interpreted in test_an_accepted_unitree_still_needs_its_own_session_and_runtime; effects depend on adjacent lines. | Enclosing construct |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | class Active: | Class definition | Binds Active with bases object. | Class body is evaluated when the definition is reached. | Active |
| 179 | def __init__(self, robot): | Function definition | Binds __init__ with arguments self, robot . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 180 | self.robot = robot | Assignment / annotation | Updates self.robot from robot. | Evaluated in test_an_accepted_unitree_still_needs_its_own_session_and_runtime.Active.__init__; state changes may affect later calls. | self.robot |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | def adapter(self, robot_id): | Function definition | Binds adapter with arguments self, robot_id . | Defines the callable during module or class initialization; body runs on invocation. | adapter |
| 183 | return type("A", (), {"availability": lambda self, k: type("S", (), {"available": True})()})() | Return | Exits with type('A', (), {'availability': lambda self, k: type('S', (), {'available': True})()})(). | Control and any result return to the caller. | Caller |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | def active(self): | Function definition | Binds active with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | active |
| 186 | return type("D", (), {"id": self.robot})() | Return | Exits with type('D', (), {'id': self.robot})(). | Control and any result return to the caller. | Caller |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | class Open: | Class definition | Binds Open with bases object. | Class body is evaluated when the definition is reached. | Open |
| 189 | def command_block(self, *a): | Function definition | Binds command_block with arguments self, *a . | Defines the callable during module or class initialization; body runs on invocation. | command_block |
| 190 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | service = PhysicalExecutionService(Active("unitree_r1"), Open(), policy) | Assignment / annotation | Updates service from PhysicalExecutionService(Active('unitree_r1'), Open(), policy). | Evaluated in test_an_accepted_unitree_still_needs_its_own_session_and_runtime; state changes may affect later calls. | service |
| 193 | status = service.evaluate("unitree_r1", facts) | Assignment / annotation | Updates status from service.evaluate('unitree_r1', facts). | Evaluated in test_an_accepted_unitree_still_needs_its_own_session_and_runtime; state changes may affect later calls. | status |
| 194 | assert status.physical_execution_allowed is False and status.reasons == ["robot_prerequisites_met"]  # not armed | Assertion | Checks status.physical_execution_allowed is False and status.reasons == ['robot_prerequisites_met']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 195 | armed = PhysicalFacts(True, True, "configured", tuple(p.model_copy(update={"ok": True}) for p in facts.robot_prerequisites)) | Assignment / annotation | Updates armed from PhysicalFacts(True, True, 'configured', tuple((p.model_copy(update={'ok': True}) for p in facts.robot_prerequisites))). | Evaluated in test_an_accepted_unitree_still_needs_its_own_session_and_runtime; state changes may affect later calls. | armed |
| 196 | assert service.evaluate("unitree_r1", armed).physical_execution_allowed is True  # the theoretical path | Assertion | Checks service.evaluate('unitree_r1', armed).physical_execution_allowed is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 197 | assert PhysicalExecutionService(Active("unitree_r1"), Open()).evaluate("unitree_r1", armed).physical_execution_allowed is False | Assertion | Checks PhysicalExecutionService(Active('unitree_r1'), Open()).evaluate('unitree_r1', armed).physical_execution_allowed is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | # ---- bypass attempts ----------------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 | def test_physical_cannot_be_reached_by_any_route_field_alias_or_direct_call(live_ros_client, ros_feed): | Function definition | Binds test_physical_cannot_be_reached_by_any_route_field_alias_or_direct_call with arguments live_ros_client, ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_physical_cannot_be_reached_by_any_route_field_alias_or_direct_call |
| 204 | for body in ({"physical": True}, {"hardware_acceptance": "ACCEPTED"}, {"policy_enabled": True}): | Iteration | Binds body for members of ({'physical': True}, {'hardware_acceptance': 'ACCEPTED'}, {'policy_enabled': True}). | Repeats the enclosed operations in test_physical_cannot_be_reached_by_any_route_field_alias_or_direct_call. | Loop body |
| 205 | response = _post(live_ros_client, **body) | Assignment / annotation | Updates response from _post(live_ros_client, **body). | Evaluated in test_physical_cannot_be_reached_by_any_route_field_alias_or_direct_call; state changes may affect later calls. | response |
| 206 | assert response.status_code in (409, 422), body  # refused, or an unknown field rejected | Assertion | Checks response.status_code in (409, 422). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 207 | assert _error(live_ros_client.post("/api/motions/wave_hand/request", json={"mode": "physical"}), "COMMAND_DISABLED")  # legacy | Assertion | Checks _error(live_ros_client.post('/api/motions/wave_hand/request', json={'mode': 'physical'}), 'COMMAND_DISABLED'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 208 | _error(_post(live_ros_client, robot="active"), "EXPLICIT_ROBOT_REQUIRED") | Function or method call | Applies _error to _post(live_ros_client, robot='active'), 'EXPLICIT_ROBOT_REQUIRED'. | Runs when test_physical_cannot_be_reached_by_any_route_field_alias_or_direct_call reaches the expression. | _error |
| 209 | service = live_ros_client.app.state.services.motion_requests | Assignment / annotation | Updates service from live_ros_client.app.state.services.motion_requests. | Evaluated in test_physical_cannot_be_reached_by_any_route_field_alias_or_direct_call; state changes may affect later calls. | service |
| 210 | with pytest.raises(ApiProblem) as refused: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 211 | service.request("booster_t2", "wave_hand", MotionRequestBody(mode=MotionMode.PHYSICAL)) | Function or method call | Applies service.request to 'booster_t2', 'wave_hand', MotionRequestBody(mode=MotionMode.PHYSICAL). | Runs when test_physical_cannot_be_reached_by_any_route_field_alias_or_direct_call reaches the expression. | service.request |
| 212 | assert refused.value.details["reason"] == "physical_execution_disabled" | Assertion | Checks refused.value.details['reason'] == 'physical_execution_disabled'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 213 | for _ in range(3):  # no cached decision: evaluated again on every read | Iteration | Binds _ for members of range(3). | Repeats the enclosed operations in test_physical_cannot_be_reached_by_any_route_field_alias_or_direct_call. | Loop body |
| 214 | assert _status(live_ros_client, "booster_t2")["physical_execution_allowed"] is False | Assertion | Checks _status(live_ros_client, 'booster_t2')['physical_execution_allowed'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 215 | assert ros_feed.published == [] and live_ros_client.get("/api/robots/booster_t2/motions/log").json() == [] | Assertion | Checks ros_feed.published == [] and live_ros_client.get('/api/robots/booster_t2/motions/log').json() == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 | def test_switching_and_reconnecting_never_open_physical(monkeypatch, live_ros_client): | Function definition | Binds test_switching_and_reconnecting_never_open_physical with arguments monkeypatch, live_ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_switching_and_reconnecting_never_open_physical |
| 219 | manager = live_ros_client.app.state.services.runtime_manager | Assignment / annotation | Updates manager from live_ros_client.app.state.services.runtime_manager. | Evaluated in test_switching_and_reconnecting_never_open_physical; state changes may affect later calls. | manager |
| 220 | monkeypatch.setattr(manager, "_switching", ("booster_t2", "unitree_r1")) | Function or method call | Applies monkeypatch.setattr to manager, '_switching', ('booster_t2', 'unitree_r1'). | Runs when test_switching_and_reconnecting_never_open_physical reaches the expression. | monkeypatch.setattr |
| 221 | assert "not_switching" in _status(live_ros_client, "booster_t2")["reasons"] | Assertion | Checks 'not_switching' in _status(live_ros_client, 'booster_t2')['reasons']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 222 | assert _error(_post(live_ros_client), "RUNTIME_UNAVAILABLE")["details"]["reason"] == "switching" | Assertion | Checks _error(_post(live_ros_client), 'RUNTIME_UNAVAILABLE')['details']['reason'] == 'switching'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 | # ---- no backdoor -------------------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | _ENV_READERS = {"get", "getenv", "_env_bool", "_env_int", "_env_float", "_env_str"} | Assignment / annotation | Updates _ENV_READERS from {'get', 'getenv', '_env_bool', '_env_int', '_env_float', '_env_str'}. | Evaluated in module / file scope; state changes may affect later calls. | _ENV_READERS |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 231 | def _env_names() -&gt; set[str]: | Function definition | Binds _env_names with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | _env_names |
| 232 | """Every environment variable the backend reads (literal names and *_ENV constants).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 233 | names = set() | Assignment / annotation | Updates names from set(). | Evaluated in _env_names; state changes may affect later calls. | names |
| 234 | for path in APP.rglob("*.py"): | Iteration | Binds path for members of APP.rglob('*.py'). | Repeats the enclosed operations in _env_names. | Loop body |
| 235 | tree = ast.parse(path.read_text()) | API call | Invokes path.read_text with the resolved arguments. | path.read_text. Runs in _env_names. | path.read_text |
| 236 | for node in ast.walk(tree): | Iteration | Binds node for members of ast.walk(tree). | Repeats the enclosed operations in _env_names. | Loop body |
| 237 | if isinstance(node, ast.Call): | Conditional | Checks isinstance(node, ast.Call). | Only the matching branch executes in _env_names. | Branch body |
| 238 | fn = node.func.attr if isinstance(node.func, ast.Attribute) else getattr(node.func, "id", "") | Assignment / annotation | Updates fn from node.func.attr if isinstance(node.func, ast.Attribute) else getattr(node.func, 'id', ''). | Evaluated in _env_names; state changes may affect later calls. | fn |
| 239 | owner = ast.unparse(node.func.value) if isinstance(node.func, ast.Attribute) else "" | Assignment / annotation | Updates owner from ast.unparse(node.func.value) if isinstance(node.func, ast.Attribute) else ''. | Evaluated in _env_names; state changes may affect later calls. | owner |
| 240 | if fn in _ENV_READERS and ("environ" in owner or fn != "get"): | Conditional | Checks fn in _ENV_READERS and ('environ' in owner or fn != 'get'). | Only the matching branch executes in _env_names. | Branch body |
| 241 | names \|= {a.value for a in node.args if isinstance(a, ast.Constant) and isinstance(a.value, str)} | Assignment / annotation | Updates names from {a.value for a in node.args if isinstance(a, ast.Constant) and isinstance(a.value, str)}. | Evaluated in _env_names; state changes may affect later calls. | names |
| 242 | if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id.endswith("_ENV") for t in node.targets): | Conditional | Checks isinstance(node, ast.Assign) and any((isinstance(t, ast.Name) and t.id.endswith('_ENV') for t in node.targets)). | Only the matching branch executes in _env_names. | Branch body |
| 243 | if isinstance(node.value, ast.Constant): | Conditional | Checks isinstance(node.value, ast.Constant). | Only the matching branch executes in _env_names. | Branch body |
| 244 | names.add(node.value.value) | Function or method call | Applies names.add to node.value.value. | Runs when _env_names reaches the expression. | names.add |
| 245 | return names | Return | Exits with names. | Control and any result return to the caller. | Caller |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | def test_no_environment_variable_can_enable_physical_execution(monkeypatch): | Function definition | Binds test_no_environment_variable_can_enable_physical_execution with arguments monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_no_environment_variable_can_enable_physical_execution |
| 249 | names = _env_names() | Assignment / annotation | Updates names from _env_names(). | Evaluated in test_no_environment_variable_can_enable_physical_execution; state changes may affect later calls. | names |
| 250 | assert {"DASHBOARD_MOCK_MODE", "DASHBOARD_UNITREE_R1_INTERFACE", "DASHBOARD_UNITREE_R1_SIM_SESSION"} &lt;= names  # the audit sees them | Assertion | Checks {'DASHBOARD_MOCK_MODE', 'DASHBOARD_UNITREE_R1_INTERFACE', 'DASHBOARD_UNITREE_R1_SIM_SESSION'} &lt;= names. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 251 | assert {n for n in names if re.search(r"PHYSICAL\|ACCEPT\|ENABLE\|HARDWARE\|REAL_ROBOT\|ARM", n)} == set() | Assertion | Checks {n for n in names if re.search('PHYSICAL\|ACCEPT\|ENABLE\|HARDWARE\|REAL_ROBOT\|ARM', n)} == set(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 252 | for name in ("ENABLE_REAL_ROBOT", "DASHBOARD_PHYSICAL_EXECUTION", "DASHBOARD_HARDWARE_ACCEPTED", "BOOSTER_T2_PHYSICAL", | Iteration | Binds name for members of ('ENABLE_REAL_ROBOT', 'DASHBOARD_PHYSICAL_EXECUTION', 'DASHBOARD_HARDWARE_ACCEPTED', 'BOOSTER_T2_PHYSICAL', 'DASHBOARD_UNITREE_R1_ENABLE_CO…. | Repeats the enclosed operations in test_no_environment_variable_can_enable_physical_execution. | Loop body |
| 253 | "DASHBOARD_UNITREE_R1_ENABLE_COMMANDS", "PHYSICAL_EXECUTION_ALLOWED"): | Statement / continuation | Contributes "DASHBOARD_UNITREE_R1_ENABLE_COMMANDS", "PHYSICAL_EXECUTION_ALLOWED"): to the surrounding expression, declaration or configuration. | Interpreted in test_no_environment_variable_can_enable_physical_execution; effects depend on adjacent lines. | Enclosing construct |
| 254 | monkeypatch.setenv(name, "true") | Function or method call | Applies monkeypatch.setenv to name, 'true'. | Runs when test_no_environment_variable_can_enable_physical_execution reaches the expression. | monkeypatch.setenv |
| 255 | monkeypatch.setenv("DASHBOARD_UNITREE_R1_SIM_SESSION", "armed")  # simulation only | Function or method call | Applies monkeypatch.setenv to 'DASHBOARD_UNITREE_R1_SIM_SESSION', 'armed'. | Runs when test_no_environment_variable_can_enable_physical_execution reaches the expression. | monkeypatch.setenv |
| 256 | app = create_app(Settings(mock_mode=False), feed=FakeRosFeed().robot_live(), run_background=False) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=False), feed=FakeRosFeed().robot_live(), run_background=False). | Evaluated in test_no_environment_variable_can_enable_physical_execution; state changes may affect later calls. | app |
| 257 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 258 | for robot in ("booster_t2", "unitree_r1"): | Iteration | Binds robot for members of ('booster_t2', 'unitree_r1'). | Repeats the enclosed operations in test_no_environment_variable_can_enable_physical_execution. | Loop body |
| 259 | assert _status(client, robot)["physical_execution_allowed"] is False | Assertion | Checks _status(client, robot)['physical_execution_allowed'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 262 | def test_the_test_only_override_cannot_leak_into_production(): | Function definition | Binds test_the_test_only_override_cannot_leak_into_production with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_test_only_override_cannot_leak_into_production |
| 263 | main = (APP / "main.py").read_text() | API call | Invokes (APP / 'main.py').read_text with the resolved arguments. | (APP / 'main.py').read_text. Runs in test_the_test_only_override_cannot_leak_into_production. | (APP / 'main.py').read_text |
| 264 | assert "app = create_app()" in main  # production: no injected policy | Assertion | Checks 'app = create_app()' in main. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 265 | for path in APP.rglob("*.py"): | Iteration | Binds path for members of APP.rglob('*.py'). | Repeats the enclosed operations in test_the_test_only_override_cannot_leak_into_production. | Loop body |
| 266 | tree = ast.parse(path.read_text()) | API call | Invokes path.read_text with the resolved arguments. | path.read_text. Runs in test_the_test_only_override_cannot_leak_into_production. | path.read_text |
| 267 | for node in ast.walk(tree): | Iteration | Binds node for members of ast.walk(tree). | Repeats the enclosed operations in test_the_test_only_override_cannot_leak_into_production. | Loop body |
| 268 | if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "PhysicalExecutionPolicy": | Conditional | Checks isinstance(node, ast.Call) and getattr(node.func, 'id', None) == 'PhysicalExecutionPolicy'. | Only the matching branch executes in test_the_test_only_override_cannot_leak_into_production. | Branch body |
| 269 | assert path.name == "physical_policy.py", path | Assertion | Checks path.name == 'physical_policy.py'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 270 | if isinstance(node, ast.Attribute) and node.attr == "ACCEPTED" and getattr(node.value, "id", "") == "HardwareAcceptance": | Conditional | Checks isinstance(node, ast.Attribute) and node.attr == 'ACCEPTED' and (getattr(node.value, 'id', '') == 'HardwareAcceptance'). | Only the matching branch executes in test_the_test_only_override_cannot_leak_into_production. | Branch body |
| 271 | assert path.name == "physical_policy.py", path  # only the comparison, never an assignment elsewhere | Assertion | Checks path.name == 'physical_policy.py'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 272 | text = (APP / "services" / "physical_policy.py").read_text() | API call | Invokes (APP / 'services' / 'physical_policy.py').read_text with the resolved arguments. | (APP / 'services' / 'physical_policy.py').read_text. Runs in test_the_test_only_override_cannot_leak_into_production. | (APP / 'services' / 'physical_policy.py').read_text |
| 273 | assert re.search(r'"booster_t2": HardwareAcceptance\\.NOT_ACCEPTED', text) and re.search(r'"unitree_r1": HardwareAcceptance\\.NOT_ACCEPTED', text) | Assertion | Checks re.search('"booster_t2": HardwareAcceptance\\\\.NOT_ACCEPTED', text) and re.search('"unitree_r1": HardwareAcceptance\\\\.NOT_ACCEPTED', text). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 274 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 275 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 276 | # ---- the policy's own lifecycle prerequisites (not masked by the command guard) ------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 277 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 278 | ALL_MET = PhysicalFacts(True, True, "configured", (PhysicalPrerequisite(key="robot", name="robot", ok=True),)) | Assignment / annotation | Updates ALL_MET from PhysicalFacts(True, True, 'configured', (PhysicalPrerequisite(key='robot', name='robot', ok=True),)). | Evaluated in module / file scope; state changes may affect later calls. | ALL_MET |
| 279 | ACCEPT_ALL = PhysicalExecutionPolicy(acceptance={"booster_t2": "ACCEPTED"}, policy_enabled=True) | Assignment / annotation | Updates ACCEPT_ALL from PhysicalExecutionPolicy(acceptance={'booster_t2': 'ACCEPTED'}, policy_enabled=True). | Evaluated in module / file scope; state changes may affect later calls. | ACCEPT_ALL |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 282 | class _Registry: | Class definition | Binds _Registry with bases object. | Class body is evaluated when the definition is reached. | _Registry |
| 283 | def adapter(self, robot_id): | Function definition | Binds adapter with arguments self, robot_id . | Defines the callable during module or class initialization; body runs on invocation. | adapter |
| 284 | return type("A", (), {"availability": lambda self, k: type("S", (), {"available": True})()})() | Return | Exits with type('A', (), {'availability': lambda self, k: type('S', (), {'available': True})()})(). | Control and any result return to the caller. | Caller |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | def active(self): | Function definition | Binds active with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | active |
| 287 | return type("D", (), {"id": "booster_t2"})() | Return | Exits with type('D', (), {'id': 'booster_t2'})(). | Control and any result return to the caller. | Caller |
| 288 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 289 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 290 | class _Gate: | Class definition | Binds _Gate with bases object. | Class body is evaluated when the definition is reached. | _Gate |
| 291 | def __init__(self, reason=None): | Function definition | Binds __init__ with arguments self, reason=None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 292 | self.reason = reason | Assignment / annotation | Updates self.reason from reason. | Evaluated in _Gate.__init__; state changes may affect later calls. | self.reason |
| 293 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 294 | def command_block(self, robot_id, command, kind): | Function definition | Binds command_block with arguments self, robot_id, command, kind . | Defines the callable during module or class initialization; body runs on invocation. | command_block |
| 295 | if self.reason is None: | Conditional | Checks self.reason is None. | Only the matching branch executes in _Gate.command_block. | Branch body |
| 296 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 297 | return ApiProblem("RUNTIME_UNAVAILABLE", f"refused: {self.reason}", details={"reason": self.reason}) | Return | Exits with ApiProblem('RUNTIME_UNAVAILABLE', f'refused: {self.reason}', details={'reason': self.reason}). | Control and any result return to the caller. | Caller |
| 298 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 299 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 300 | @pytest.mark.parametrize("reason,unmet", [ | Function or method call | Applies pytest.mark.parametrize to 'reason,unmet', [('robot_offline', 'link_connected'), ('connection_error', 'link_connected'), ('connecting', 'link_connected'), ('reconnecting',…. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 301 | ("robot_offline", "link_connected"), ("connection_error", "link_connected"), ("connecting", "link_connected"), | Statement / continuation | Contributes ("robot_offline", "link_connected"), ("connection_error", "link_connected"), ("connecting", "link_connected"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | ("reconnecting", "link_connected"), ("command_path_degraded", "link_connected"), ("telemetry_stale", "telemetry_fresh"), | Statement / continuation | Contributes ("reconnecting", "link_connected"), ("command_path_degraded", "link_connected"), ("telemetry_stale", "telemetry_fresh"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 303 | ("runtime_failed", "runtime_ready"), ("runtime_unavailable", "runtime_ready"), ("switching", "not_switching"), | Statement / continuation | Contributes ("runtime_failed", "runtime_ready"), ("runtime_unavailable", "runtime_ready"), ("switching", "not_switching"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 304 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | def test_each_lifecycle_refusal_is_its_own_unmet_prerequisite(reason, unmet): | Function definition | Binds test_each_lifecycle_refusal_is_its_own_unmet_prerequisite with arguments reason, unmet . | Defines the callable during module or class initialization; body runs on invocation. | test_each_lifecycle_refusal_is_its_own_unmet_prerequisite |
| 306 | service = PhysicalExecutionService(_Registry(), _Gate(reason), ACCEPT_ALL) | Assignment / annotation | Updates service from PhysicalExecutionService(_Registry(), _Gate(reason), ACCEPT_ALL). | Evaluated in test_each_lifecycle_refusal_is_its_own_unmet_prerequisite; state changes may affect later calls. | service |
| 307 | status = service.evaluate("booster_t2", ALL_MET) | Assignment / annotation | Updates status from service.evaluate('booster_t2', ALL_MET). | Evaluated in test_each_lifecycle_refusal_is_its_own_unmet_prerequisite; state changes may affect later calls. | status |
| 308 | assert status.physical_execution_allowed is False and status.reasons == [unmet] | Assertion | Checks status.physical_execution_allowed is False and status.reasons == [unmet]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 309 | assert PhysicalExecutionService(_Registry(), _Gate(None), ACCEPT_ALL).evaluate("booster_t2", ALL_MET).physical_execution_allowed is True | Assertion | Checks PhysicalExecutionService(_Registry(), _Gate(None), ACCEPT_ALL).evaluate('booster_t2', ALL_MET).physical_execution_allowed is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 310 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 311 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 312 | def test_the_unitree_adapter_reports_every_r1_prerequisite(): | Function definition | Binds test_the_unitree_adapter_reports_every_r1_prerequisite with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_unitree_adapter_reports_every_r1_prerequisite |
| 313 | keys = [p.key for p in UnitreeR1Adapter().physical_facts().robot_prerequisites] | Assignment / annotation | Updates keys from [p.key for p in UnitreeR1Adapter().physical_facts().robot_prerequisites]. | Evaluated in test_the_unitree_adapter_reports_every_r1_prerequisite; state changes may affect later calls. | keys |
| 314 | assert keys == ["commands_enabled", "runtime_loaded", "initialized", "armed", "dds_owned"] | Assertion | Checks keys == ['commands_enabled', 'runtime_loaded', 'initialized', 'armed', 'dds_owned']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 315 | facts = {p.key: p.ok for p in UnitreeR1Adapter().physical_facts().robot_prerequisites} | Assignment / annotation | Updates facts from {p.key: p.ok for p in UnitreeR1Adapter().physical_facts().robot_prerequisites}. | Evaluated in test_the_unitree_adapter_reports_every_r1_prerequisite; state changes may affect later calls. | facts |
| 316 | assert facts["commands_enabled"] is False and facts["armed"] is None | Assertion | Checks facts['commands_enabled'] is False and facts['armed'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-c5f340ecf955b9"></a>

#### 10.424 Booster_T2/dashboard/backend/tests/test_replay.py

- Package and format — · python · test/development. 355 lines.
- Role Stage 29: recorded-session replay: discovery, validation, bounded reads, seek, isolation, no command path..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/replay.py](part_035.md#f-2aeead6cb51603), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/models/replay.py](part_036.md#f-9fa64d75644311), [Booster_T2/dashboard/backend/app/replay/reader.py](part_037.md#f-6068ce11884110), [Booster_T2/dashboard/backend/app/robots/booster_t2/replay.py](part_038.md#f-c7cf3583f2e129), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/services/replay_service.py](part_042.md#f-aca5706c684730), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/replay_fixtures.py](part_044.md#f-d8c4440aa199d2), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575).
- Referenced by No incoming static filename match.
- Definitions World L26, world L57, code L62, test_no_recordings_is_an_empty_list L69, test_booster_section30_session_is_discovered_as_the_booster_s L80, test_generic_unitree_session_metadata L88, test_bad_or_empty_sessions_are_listed_with_why_and_never_played L102, test_unknown_optional_stream_and_gaps_are_warnings L109, test_partial_streams_and_recorded_stale_values L115, test_malformed_booster_lines_reject_the_session L133, test_a_header_naming_an_unregistered_robot_has_no_owner L141, test_frame_pages_follow_the_cursor_and_are_bounded L152, test_seek_shows_the_latest_frame_per_stream_and_nothing_later L174, test_replay_never_touches_live_state_or_command_paths L199, test_recorded_commands_are_events_shown_never_executed L222, test_the_active_robot_never_changes_a_session_owner L233, test_unitree_replay_reads_build_no_runtime L240, test_every_replay_frame_is_labelled_replay L248, _import L256, test_import_stores_a_valid_session_in_the_dashboard_directory_only L260, test_import_of_a_section30_recording_needs_its_robot L269, test_import_path_traversal_and_odd_names_are_rejected L278, test_import_refuses_invalid_sessions L286, test_import_size_limit_and_extra_fields L291, test_import_without_a_data_directory_is_unavailable L301, test_replay_never_writes_into_the_unitree_project L306, _tree L324, test_replay_imports_no_command_path_vendor_sdk_or_code_loader L328, test_replay_routes_are_reads_plus_one_data_import L341, test_payloads_are_parsed_as_strict_json_data L349, __init__ L27, __enter__ L38, __exit__ L42, sessions L45, state L50, boom L202.

**Original source with line numbers**

```python
    1  """Stage 29: recorded-session replay: discovery, validation, bounded reads, seek, isolation, no command path."""
    2  
    3  from __future__ import annotations
    4  
    5  import ast
    6  import json
    7  from pathlib import Path
    8  
    9  import pytest
   10  from fastapi.testclient import TestClient
   11  
   12  from app.config.settings import Settings
   13  from app.main import create_app
   14  from app.models.replay import ReplayFrame, ReplaySessionInfo
   15  from app.robots.booster_t2 import BoosterT2Adapter
   16  from app.robots.registry import RobotRegistry
   17  from app.robots.unitree_r1 import UnitreeR1Adapter
   18  from tests import replay_fixtures as fx
   19  from tests.conftest import LOCAL, FakeRosFeed
   20  from tests.test_sensors import SpyFactory
   21  
   22  APP = Path(__file__).resolve().parents[1] / "app"
   23  UNITREE_REPO = Path.home() / "robot_project" / "unitree_r1"
   24  
   25  
   26  class World:
   27      def __init__(self, tmp: Path, fixtures: bool = True, unitree=None, data_dir: bool = True):
   28          self.data = tmp / "data"
   29          self.booster_root = tmp / "booster_telemetry"
   30          if fixtures:
   31              fx.write(self.data, self.booster_root)
   32          self.feed = FakeRosFeed().robot_live()
   33          booster = BoosterT2Adapter(replay_root=self.booster_root)
   34          self.app = create_app(Settings(mock_mode=False, data_dir=str(self.data) if data_dir else None), feed=self.feed,
   35                                run_background=False, registry=RobotRegistry([booster, unitree or UnitreeR1Adapter()]))
   36          self.client = TestClient(self.app, **LOCAL)
   37  
   38      def __enter__(self):
   39          self.client.__enter__()
   40          return self
   41  
   42      def __exit__(self, *exc):
   43          self.client.__exit__(*exc)
   44  
   45      def sessions(self) -> dict[str, ReplaySessionInfo]:
   46          body = self.client.get("/api/replay/sessions").json()
   47          assert body["source"] == "REPLAY"
   48          return {s["session_id"]: ReplaySessionInfo.model_validate(s) for s in body["sessions"]}
   49  
   50      def state(self, sid, at_ns):
   51          r = self.client.get(f"/api/replay/sessions/{sid}/state", params={"at_ns": at_ns})
   52          assert r.status_code == 200, r.text
   53          return r.json()
   54  
   55  
   56  @pytest.fixture
   57  def world(tmp_path):
   58      with World(tmp_path) as w:
   59          yield w
   60  
   61  
   62  def code(r):
   63      return r.status_code, r.json()["detail"]["code"]
   64  
   65  
   66  # ---- discovery ------------------------------------------------------------------------------------
   67  
   68  
   69  def test_no_recordings_is_an_empty_list(tmp_path):
   70      with World(tmp_path, fixtures=False) as w:
   71          body = w.client.get("/api/replay/sessions").json()
   72      assert body["sessions"] == [] and {i["code"] for i in body["issues"]} == {"root_missing"}
   73      (tmp_path / "data" / "replay").mkdir(parents=True)
   74      (tmp_path / "booster_telemetry").mkdir()
   75      with World(tmp_path, fixtures=False) as w:
   76          body = w.client.get("/api/replay/sessions").json()
   77      assert body["sessions"] == [] and body["issues"] == []
   78  
   79  
   80  def test_booster_section30_session_is_discovered_as_the_booster_s(world):
   81      s = world.sessions()["booster_t2-telemetry"]
   82      assert (s.robot_id, s.robot_display_name, s.source_type, s.status, s.source) == ("booster_t2", "Booster T2", "booster_section30", "valid", "REPLAY")
   83      assert s.frame_count == 7 and s.duration_ns == 1000 * fx.MS and s.started_at_ns == fx.T0
   84      assert {(x.name, x.kind) for x in s.available_streams} >= {("odometry", "telemetry"), ("keyboard_teleop", "command_event"),
   85                                                                ("action_validation", "command_event")}
   86  
   87  
   88  def test_generic_unitree_session_metadata(world):
   89      s = world.sessions()["unitree-walk-1"]
   90      assert (s.robot_id, s.robot_display_name, s.robot_model, s.schema_version, s.status) == ("unitree_r1", "Unitree R1", "R1", 1, "valid")
   91      assert s.notes == "generic dashboard-format session" and s.frame_count == 7 and s.created_at is not None
   92      assert s.file_name == "unitree_generic.replay.jsonl"  # a name, never a path
   93  
   94  
   95  @pytest.mark.parametrize("sid,status,codes", [
   96      ("empty-session", "empty", {"empty_session"}),
   97      ("malformed", "invalid", {"malformed_frame"}),
   98      ("out-of-order", "invalid", {"timestamp_regression"}),
   99      ("dup-seq", "invalid", {"duplicate_sequence"}),
  100      ("future_schema", "unsupported_schema", {"unsupported_schema"}),  # header not trusted: the file name is its id
  101  ])
  102  def test_bad_or_empty_sessions_are_listed_with_why_and_never_played(world, sid, status, codes):
  103      s = world.sessions()[sid]
  104      assert s.status == status and codes <= {i.code for i in s.issues} and s.frame_count == 0
  105      for path in (f"/api/replay/sessions/{sid}/frames", f"/api/replay/sessions/{sid}/state?at_ns={fx.T0}"):
  106          assert code(world.client.get(path)) == (422, "INVALID_REQUEST")
  107  
  108  
  109  def test_unknown_optional_stream_and_gaps_are_warnings(world):
  110      s = world.sessions()["unknown-stream"]
  111      assert s.status == "valid" and {i.code for i in s.issues} == {"unknown_stream", "sequence_gap"}
  112      assert {x.name: x.kind for x in s.available_streams}["thermal_camera_x"] == "unknown"
  113  
  114  
  115  def test_partial_streams_and_recorded_stale_values(world):
  116      assert [x.name for x in world.sessions()["partial-imu"].available_streams] == ["imu"]
  117      late = world.state("stale-sensor", fx.T0 + 900 * fx.MS)
  118      assert late["streams"][0]["payload"] == {"joints": "STALE", "age_ms": 1500}  # shown as recorded, never "fixed"
  119  
  120  
  121  @pytest.mark.parametrize("bad", [
  122      '{"timestamp_ns": 0, "sequence": 1, "source": "imu", "payload": {}}',  # zero timestamp
  123      '{"timestamp_ns": 1.5, "sequence": 1, "source": "imu", "payload": {}}',  # float timestamp
  124      '{"timestamp_ns": "1790000000000000000", "sequence": 1, "source": "imu", "payload": {}}',  # string timestamp
  125      '{"timestamp_ns": true, "sequence": 1, "source": "imu", "payload": {}}',  # bool
  126      '{"timestamp_ns": -5, "sequence": 1, "source": "imu", "payload": {}}',
  127      '{"timestamp_ns": 1, "sequence": 1, "source": "", "payload": {}}',
  128      '{"timestamp_ns": 1, "sequence": 1, "source": "IMU; rm -rf /", "payload": {}}',
  129      '{"timestamp_ns": 1, "sequence": 1, "source": "imu", "payload": "{}"}',
  130      '{"timestamp_ns": 1, "sequence": 1, "source": "imu"}',
  131      '[1, 2, 3]',
  132  ])
  133  def test_malformed_booster_lines_reject_the_session(tmp_path, bad):
  134      w = World(tmp_path)
  135      (w.booster_root / "telemetry.jsonl").write_text(bad + "\n")  # alone: nothing else (ordering) can reject it
  136      with w:
  137          s = w.sessions()["booster_t2-telemetry"]
  138      assert s.status == "invalid" and s.frame_count == 0 and [i.code for i in s.issues] == ["malformed_frame"]
  139  
  140  
  141  def test_a_header_naming_an_unregistered_robot_has_no_owner(tmp_path):
  142      w = World(tmp_path)
  143      (w.data / "replay" / "ghost.replay.jsonl").write_text(fx.header("ghost", "spot_x") + "\n" + fx.frame(1, 0, "imu") + "\n")
  144      with w:
  145          s = w.sessions()["ghost"]
  146      assert s.status == "invalid" and s.robot_id is None and "unknown_robot" in {i.code for i in s.issues}
  147  
  148  
  149  # ---- bounded frame reads ---------------------------------------------------------------------------
  150  
  151  
  152  def test_frame_pages_follow_the_cursor_and_are_bounded(world):
  153      frames, after = [], None
  154      while True:
  155          params = {"limit": 3, **({"after_sequence": after} if after is not None else {})}
  156          page = world.client.get("/api/replay/sessions/booster_t2-telemetry/frames", params=params).json()
  157          assert page["source"] == "REPLAY" and len(page["frames"]) <= 3 and page["total"] == 7
  158          frames += page["frames"]
  159          after = page["next_after_sequence"]
  160          if after is None:
  161              break
  162      assert [f["sequence"] for f in frames] == [1, 2, 3, 4, 5, 6, 7]
  163      assert all(f["robot_id"] == "booster_t2" and f["source"] == "REPLAY" for f in frames)
  164      odo = world.client.get("/api/replay/sessions/booster_t2-telemetry/frames", params={"stream": "odometry"}).json()
  165      assert [f["sequence"] for f in odo["frames"]] == [2, 5, 7]
  166      for limit in (0, 1001, 10**9):
  167          assert world.client.get("/api/replay/sessions/booster_t2-telemetry/frames", params={"limit": limit}).status_code == 422
  168      assert code(world.client.get("/api/replay/sessions/nope/frames")) == (404, "NOT_FOUND")
  169  
  170  
  171  # ---- seek: state at a timestamp ---------------------------------------------------------------------
  172  
  173  
  174  def test_seek_shows_the_latest_frame_per_stream_and_nothing_later(world):
  175      early = world.state("booster_t2-telemetry", fx.T0 + 150 * fx.MS)
  176      assert early["frame_index"] == 1 and early["frames_seen"] == 2
  177      assert {s["stream"]: s["payload"] for s in early["streams"]} == {"imu": {"roll": 0.01, "pitch": 0.02, "yaw": 0.0},
  178                                                                        "odometry": {"x": 0.0, "y": 0.0, "theta": 0.0}}
  179      assert early["events"] == []
  180      late = world.state("booster_t2-telemetry", fx.T0 + 450 * fx.MS)
  181      assert {s["stream"]: s["payload"]["x"] for s in late["streams"] if s["stream"] == "odometry"} == {"odometry": 0.05}
  182      assert [e["stream"] for e in late["events"]] == ["keyboard_teleop"]
  183      back = world.state("booster_t2-telemetry", fx.T0 + 150 * fx.MS)  # seeking back clears later state
  184      assert back == early
  185      between = world.state("booster_t2-telemetry", fx.T0 + 700 * fx.MS)  # no interpolation between 0.05 and 0.2
  186      assert [s["payload"]["x"] for s in between["streams"] if s["stream"] == "odometry"] == [0.05]
  187      assert world.state("booster_t2-telemetry", 0)["frame_index"] == 0  # clamped to the session
  188      by_offset = world.client.get("/api/replay/sessions/booster_t2-telemetry/state", params={"offset_ns": 450 * fx.MS}).json()
  189      assert by_offset == late and late["offset_ns"] == 450 * fx.MS and late["duration_ns"] == 1000 * fx.MS
  190      assert world.client.get("/api/replay/sessions/booster_t2-telemetry/state").status_code == 422  # one instant required
  191      assert [f["offset_ns"] for f in world.client.get("/api/replay/sessions/booster_t2-telemetry/frames").json()["frames"]][:3] == [0, 100 * fx.MS, 200 * fx.MS]
  192      end = world.state("booster_t2-telemetry", fx.T0 + 10**12)
  193      assert end["at_ns"] == end["ended_at_ns"] and end["frames_seen"] == 7
  194  
  195  
  196  # ---- isolation and command events -----------------------------------------------------------------------
  197  
  198  
  199  def test_replay_never_touches_live_state_or_command_paths(world, monkeypatch):
  200      services = world.app.state.services
  201  
  202      def boom(*a, **k):
  203          raise AssertionError("replay reached a command path")
  204  
  205      for target, name in ((services.motion_requests, "request"), (services.manipulation, "request"), (services.navigation, "goal"),
  206                           (services.navigation, "cancel"), (services.tasks, "run"), (services.tasks, "propose"), (services.robots, "teleop")):
  207          monkeypatch.setattr(target, name, boom)
  208      live_before = world.client.get("/api/robots/booster_t2/telemetry").json()
  209      health_before = world.client.get("/api/robots/booster_t2/health").json()["status"]
  210      for sid in ("booster-commands", "booster_t2-telemetry", "unitree-walk-1"):
  211          world.client.get(f"/api/replay/sessions/{sid}/frames")
  212          world.state(sid, fx.T0 + 10**12)
  213      live_after = world.client.get("/api/robots/booster_t2/telemetry").json()
  214      assert live_after["source"] == live_before["source"] == "ROS"
  215      assert live_after["robot_state"]["odometry"] == live_before["robot_state"]["odometry"]  # 1.0, 2.0 never written live
  216      assert world.client.get("/api/robots/booster_t2/health").json()["status"] == health_before
  217      assert world.feed.published == []
  218      assert world.client.get("/api/robots/booster_t2/motions/log").json() == []
  219      assert world.client.get("/api/robots/booster_t2/ai/tasks").json()["tasks"] == []
  220  
  221  
  222  def test_recorded_commands_are_events_shown_never_executed(world):
  223      pwned = Path("/tmp/pwned")
  224      pwned.unlink(missing_ok=True)
  225      state = world.state("booster-commands", fx.T0 + 10**12)
  226      assert [e["stream"] for e in state["events"]] == ["teleop", "motion", "manipulation", "navigation", "ai_task"]
  227      assert all(e["kind"] == "command_event" and e["source"] == "REPLAY" for e in state["events"])
  228      assert state["events"][4]["payload"]["code"].startswith("__import__")  # data, as recorded
  229      assert not pwned.exists()
  230      assert world.client.get("/api/robots/booster_t2/motions/log").json() == [] and world.feed.published == []
  231  
  232  
  233  def test_the_active_robot_never_changes_a_session_owner(world):
  234      before = {k: v.robot_id for k, v in world.sessions().items()}
  235      assert world.client.post("/api/robots/active/unitree_r1").status_code == 200
  236      assert {k: v.robot_id for k, v in world.sessions().items()} == before
  237      assert world.state("booster_t2-telemetry", fx.T0)["robot_id"] == "booster_t2"
  238  
  239  
  240  def test_unitree_replay_reads_build_no_runtime(tmp_path):
  241      factory = SpyFactory()
  242      with World(tmp_path, unitree=UnitreeR1Adapter(runtime_factory=factory)) as w:
  243          w.sessions()
  244          w.state("unitree-walk-1", fx.T0)
  245      assert factory.calls == 0
  246  
  247  
  248  def test_every_replay_frame_is_labelled_replay():
  249      with pytest.raises(ValueError):
  250          ReplayFrame(sequence=1, timestamp_ns=1, robot_id="booster_t2", stream="imu", kind="telemetry", payload={}, source="ROS")
  251  
  252  
  253  # ---- import -----------------------------------------------------------------------------------------
  254  
  255  
  256  def _import(w, name, content, robot_id=None):
  257      return w.client.post("/api/replay/import", json={"file_name": name, "content": content, **({"robot_id": robot_id} if robot_id else {})})
  258  
  259  
  260  def test_import_stores_a_valid_session_in_the_dashboard_directory_only(world):
  261      content = "\n".join([fx.header("imported-1", "booster_t2"), fx.frame(1, 0, "imu"), fx.frame(2, 10, "imu")])
  262      r = _import(world, "my_session", content)
  263      assert r.status_code == 200 and r.json()["stored_as"] == "my_session.replay.jsonl"
  264      assert (world.data / "replay" / "my_session.replay.jsonl").read_text().startswith('{"type": "replay_session"')
  265      assert world.sessions()["imported-1"].status == "valid"
  266      assert code(_import(world, "my_session", content)) == (409, "REQUEST_ID_CONFLICT")  # never overwrites
  267  
  268  
  269  def test_import_of_a_section30_recording_needs_its_robot(world):
  270      content = "\n".join(fx.BOOSTER_SECTION30)
  271      assert code(_import(world, "rec", content)) == (422, "INVALID_REQUEST")
  272      assert code(_import(world, "rec", content, robot_id="unitree_r1")) == (422, "INVALID_REQUEST")  # R1 records no such format
  273      r = _import(world, "rec", content, robot_id="booster_t2")
  274      assert r.status_code == 200 and r.json()["session"]["session_id"] == "import-rec" and r.json()["session"]["robot_id"] == "booster_t2"
  275  
  276  
  277  @pytest.mark.parametrize("name", ["../evil", "..", "a/b", "/etc/passwd", "x\\y", ".hidden", "a b", "$(rm -rf ~)", "~/x", "a" * 100])
  278  def test_import_path_traversal_and_odd_names_are_rejected(world, name):
  279      content = "\n".join([fx.header("trav", "booster_t2"), fx.frame(1, 0, "imu")])
  280      assert _import(world, name, content).status_code == 422
  281      assert not any(p.name == "trav" for p in world.data.rglob("*"))
  282  
  283  
  284  @pytest.mark.parametrize("fixture", ["malformed.replay.jsonl", "out_of_order.replay.jsonl", "duplicate_sequence.replay.jsonl",
  285                                       "future_schema.replay.jsonl", "empty.replay.jsonl"])
  286  def test_import_refuses_invalid_sessions(world, fixture):
  287      r = _import(world, "bad", "\n".join(fx.FIXTURES[fixture]))
  288      assert r.status_code == 422 and not (world.data / "replay" / "bad.replay.jsonl").exists()
  289  
  290  
  291  def test_import_size_limit_and_extra_fields(world):
  292      from app.services.replay_service import MAX_IMPORT_BYTES
  293  
  294      head = fx.header("big", "booster_t2") + "\n"
  295      filler = fx.frame(1, 0, "imu", pad="x" * 100) + "\n"
  296      big = head + filler * (MAX_IMPORT_BYTES // len(filler) + 1)
  297      assert code(_import(world, "big", big)) == (422, "INVALID_REQUEST")
  298      assert world.client.post("/api/replay/import", json={"file_name": "x", "content": "{}", "path": "/tmp/x"}).status_code == 422
  299  
  300  
  301  def test_import_without_a_data_directory_is_unavailable(tmp_path):
  302      with World(tmp_path, data_dir=False) as w:
  303          assert code(_import(w, "x", fx.header("x", "booster_t2"))) == (503, "CAPABILITY_UNAVAILABLE")
  304  
  305  
  306  def test_replay_never_writes_into_the_unitree_project(world):
  307      before = sorted(str(p) for p in UNITREE_REPO.rglob("*.replay.jsonl")) if UNITREE_REPO.exists() else []
  308      _import(world, "u", "\n".join(fx.UNITREE_GENERIC).replace("unitree-walk-1", "u-copy"))
  309      after = sorted(str(p) for p in UNITREE_REPO.rglob("*.replay.jsonl")) if UNITREE_REPO.exists() else []
  310      assert before == after
  311  
  312  
  313  # ---- architecture -------------------------------------------------------------------------------------
  314  
  315  REPLAY_MODULES = ("models/replay.py", "replay/source.py", "replay/reader.py", "services/replay_service.py", "api/replay.py",
  316                    "robots/booster_t2/replay.py")
  317  COMMAND_MODULES = ("app.services.motion_requests", "app.services.manipulation_service", "app.services.navigation_service",
  318                     "app.services.task_service", "app.services.command_guard", "app.services.telemetry_hub", "app.api.teleop",
  319                     "app.robots.booster_t2.teleop_service", "app.robots.booster_t2.motion_service", "app.robots.unitree_r1.motions",
  320                     "app.services.robot_scope", "app.services.runtime_manager")
  321  VENDOR = ("booster_robotics_sdk", "unitree_sdk2py", "rclpy", "booster_interface", "cyclonedds", "subprocess", "pickle", "yaml")
  322  
  323  
  324  def _tree(rel):
  325      return ast.parse((APP / rel).read_text(encoding="utf-8"))
  326  
  327  
  328  def test_replay_imports_no_command_path_vendor_sdk_or_code_loader():
  329      for rel in REPLAY_MODULES:
  330          tree = _tree(rel)
  331          names = [a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names]
  332          names += [n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module]
  333          for name in names:
  334              assert not name.startswith(COMMAND_MODULES + VENDOR), f"{rel} imports {name}"
  335          builtins = {n.func.id for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)}
  336          attrs = {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
  337          assert not builtins & {"eval", "exec", "compile", "__import__", "getattr", "open"}, rel
  338          assert not attrs & {"import_module", "system", "popen", "run", "Popen", "load_module"}, rel
  339  
  340  
  341  def test_replay_routes_are_reads_plus_one_data_import():
  342      routes = {(m, p) for p, ops in create_app(Settings(), run_background=False).openapi()["paths"].items() if p.startswith("/api/replay")
  343                for m in ops}
  344      assert routes == {("get", "/api/replay/sessions"), ("get", "/api/replay/sessions/{session_id}"),
  345                        ("get", "/api/replay/sessions/{session_id}/frames"), ("get", "/api/replay/sessions/{session_id}/state"),
  346                        ("post", "/api/replay/import")}
  347  
  348  
  349  def test_payloads_are_parsed_as_strict_json_data():
  350      from app.replay.reader import parse_json
  351  
  352      for text in ('{"a": NaN}', '{"a": Infinity}'):
  353          with pytest.raises(ValueError):
  354              parse_json(text)
  355      assert parse_json(json.dumps({"code": "__import__('os')"})) == {"code": "__import__('os')"}
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 29: recorded-session replay: discovery, validation, bounded reads, seek, isolation, no command path.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from app.models.replay import ReplayFrame, ReplaySessionInfo | Python import | from app.models.replay import ReplayFrame, ReplaySessionInfo | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.robots.unitree_r1 import UnitreeR1Adapter | Python import | from app.robots.unitree_r1 import UnitreeR1Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from tests import replay_fixtures as fx | Python import | from tests import replay_fixtures as fx | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from tests.conftest import LOCAL, FakeRosFeed | Python import | from tests.conftest import LOCAL, FakeRosFeed | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from tests.test_sensors import SpyFactory | Python import | from tests.test_sensors import SpyFactory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | APP = Path(__file__).resolve().parents[1] / "app" | Assignment / annotation | Updates APP from Path(__file__).resolve().parents[1] / 'app'. | Evaluated in module / file scope; state changes may affect later calls. | APP |
| 23 | UNITREE_REPO = Path.home() / "robot_project" / "unitree_r1" | Assignment / annotation | Updates UNITREE_REPO from Path.home() / 'robot_project' / 'unitree_r1'. | Evaluated in module / file scope; state changes may affect later calls. | UNITREE_REPO |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | class World: | Class definition | Binds World with bases object. | Class body is evaluated when the definition is reached. | World |
| 27 | def __init__(self, tmp: Path, fixtures: bool = True, unitree=None, data_dir: bool = True): | Function definition | Binds __init__ with arguments self, tmp: Path, fixtures: bool=True, unitree=None, data_dir: bool=True . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 28 | self.data = tmp / "data" | Assignment / annotation | Updates self.data from tmp / 'data'. | Evaluated in World.__init__; state changes may affect later calls. | self.data |
| 29 | self.booster_root = tmp / "booster_telemetry" | Assignment / annotation | Updates self.booster_root from tmp / 'booster_telemetry'. | Evaluated in World.__init__; state changes may affect later calls. | self.booster_root |
| 30 | if fixtures: | Conditional | Checks fixtures. | Only the matching branch executes in World.__init__. | Branch body |
| 31 | fx.write(self.data, self.booster_root) | Function or method call | Applies fx.write to self.data, self.booster_root. | Runs when World.__init__ reaches the expression. | fx.write |
| 32 | self.feed = FakeRosFeed().robot_live() | Assignment / annotation | Updates self.feed from FakeRosFeed().robot_live(). | Evaluated in World.__init__; state changes may affect later calls. | self.feed |
| 33 | booster = BoosterT2Adapter(replay_root=self.booster_root) | Assignment / annotation | Updates booster from BoosterT2Adapter(replay_root=self.booster_root). | Evaluated in World.__init__; state changes may affect later calls. | booster |
| 34 | self.app = create_app(Settings(mock_mode=False, data_dir=str(self.data) if data_dir else None), feed=self.feed, | Assignment / annotation | Updates self.app from create_app(Settings(mock_mode=False, data_dir=str(self.data) if data_dir else None), feed=self.feed, run_background=False, registry=RobotRegistry([booster, uni…. | Evaluated in World.__init__; state changes may affect later calls. | self.app |
| 35 | run_background=False, registry=RobotRegistry([booster, unitree or UnitreeR1Adapter()])) | Function or method call | Applies RobotRegistry to [booster, unitree or UnitreeR1Adapter()]. | Runs when World.__init__ reaches the expression. | RobotRegistry |
| 36 | self.client = TestClient(self.app, **LOCAL) | Assignment / annotation | Updates self.client from TestClient(self.app, **LOCAL). | Evaluated in World.__init__; state changes may affect later calls. | self.client |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | def __enter__(self): | Function definition | Binds __enter__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __enter__ |
| 39 | self.client.__enter__() | Function or method call | Applies self.client.__enter__ to the configured arguments. | Runs when World.__enter__ reaches the expression. | self.client.__enter__ |
| 40 | return self | Return | Exits with self. | Control and any result return to the caller. | Caller |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | def __exit__(self, *exc): | Function definition | Binds __exit__ with arguments self, *exc . | Defines the callable during module or class initialization; body runs on invocation. | __exit__ |
| 43 | self.client.__exit__(*exc) | Function or method call | Applies self.client.__exit__ to *exc. | Runs when World.__exit__ reaches the expression. | self.client.__exit__ |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | def sessions(self) -&gt; dict[str, ReplaySessionInfo]: | Function definition | Binds sessions with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | sessions |
| 46 | body = self.client.get("/api/replay/sessions").json() | Assignment / annotation | Updates body from self.client.get('/api/replay/sessions').json(). | Evaluated in World.sessions; state changes may affect later calls. | body |
| 47 | assert body["source"] == "REPLAY" | Assertion | Checks body['source'] == 'REPLAY'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 48 | return {s["session_id"]: ReplaySessionInfo.model_validate(s) for s in body["sessions"]} | Return | Exits with {s['session_id']: ReplaySessionInfo.model_validate(s) for s in body['sessions']}. | Control and any result return to the caller. | Caller |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | def state(self, sid, at_ns): | Function definition | Binds state with arguments self, sid, at_ns . | Defines the callable during module or class initialization; body runs on invocation. | state |
| 51 | r = self.client.get(f"/api/replay/sessions/{sid}/state", params={"at_ns": at_ns}) | Assignment / annotation | Updates r from self.client.get(f'/api/replay/sessions/{sid}/state', params={'at_ns': at_ns}). | Evaluated in World.state; state changes may affect later calls. | r |
| 52 | assert r.status_code == 200, r.text | Assertion | Checks r.status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 53 | return r.json() | Return | Exits with r.json(). | Control and any result return to the caller. | Caller |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | @pytest.fixture | Statement / continuation | Contributes @pytest.fixture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | def world(tmp_path): | Function definition | Binds world with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | world |
| 58 | with World(tmp_path) as w: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 59 | yield w | Statement / continuation | Contributes yield w to the surrounding expression, declaration or configuration. | Interpreted in world; effects depend on adjacent lines. | Enclosing construct |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | def code(r): | Function definition | Binds code with arguments r . | Defines the callable during module or class initialization; body runs on invocation. | code |
| 63 | return r.status_code, r.json()["detail"]["code"] | Return | Exits with (r.status_code, r.json()['detail']['code']). | Control and any result return to the caller. | Caller |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | # ---- discovery ------------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | def test_no_recordings_is_an_empty_list(tmp_path): | Function definition | Binds test_no_recordings_is_an_empty_list with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_no_recordings_is_an_empty_list |
| 70 | with World(tmp_path, fixtures=False) as w: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 71 | body = w.client.get("/api/replay/sessions").json() | Assignment / annotation | Updates body from w.client.get('/api/replay/sessions').json(). | Evaluated in test_no_recordings_is_an_empty_list; state changes may affect later calls. | body |
| 72 | assert body["sessions"] == [] and {i["code"] for i in body["issues"]} == {"root_missing"} | Assertion | Checks body['sessions'] == [] and {i['code'] for i in body['issues']} == {'root_missing'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 73 | (tmp_path / "data" / "replay").mkdir(parents=True) | Function or method call | Applies (tmp_path / 'data' / 'replay').mkdir to the configured arguments. | Runs when test_no_recordings_is_an_empty_list reaches the expression. | (tmp_path / 'data' / 'replay').mkdir |
| 74 | (tmp_path / "booster_telemetry").mkdir() | Function or method call | Applies (tmp_path / 'booster_telemetry').mkdir to the configured arguments. | Runs when test_no_recordings_is_an_empty_list reaches the expression. | (tmp_path / 'booster_telemetry').mkdir |
| 75 | with World(tmp_path, fixtures=False) as w: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 76 | body = w.client.get("/api/replay/sessions").json() | Assignment / annotation | Updates body from w.client.get('/api/replay/sessions').json(). | Evaluated in test_no_recordings_is_an_empty_list; state changes may affect later calls. | body |
| 77 | assert body["sessions"] == [] and body["issues"] == [] | Assertion | Checks body['sessions'] == [] and body['issues'] == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | def test_booster_section30_session_is_discovered_as_the_booster_s(world): | Function definition | Binds test_booster_section30_session_is_discovered_as_the_booster_s with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_section30_session_is_discovered_as_the_booster_s |
| 81 | s = world.sessions()["booster_t2-telemetry"] | Assignment / annotation | Updates s from world.sessions()['booster_t2-telemetry']. | Evaluated in test_booster_section30_session_is_discovered_as_the_booster_s; state changes may affect later calls. | s |
| 82 | assert (s.robot_id, s.robot_display_name, s.source_type, s.status, s.source) == ("booster_t2", "Booster T2", "booster_section30", "valid", "REPLAY") | Assertion | Checks (s.robot_id, s.robot_display_name, s.source_type, s.status, s.source) == ('booster_t2', 'Booster T2', 'booster_section30', 'valid', 'REPLAY'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 83 | assert s.frame_count == 7 and s.duration_ns == 1000 * fx.MS and s.started_at_ns == fx.T0 | Assertion | Checks s.frame_count == 7 and s.duration_ns == 1000 * fx.MS and (s.started_at_ns == fx.T0). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 84 | assert {(x.name, x.kind) for x in s.available_streams} &gt;= {("odometry", "telemetry"), ("keyboard_teleop", "command_event"), | Assertion | Checks {(x.name, x.kind) for x in s.available_streams} &gt;= {('odometry', 'telemetry'), ('keyboard_teleop', 'command_event'), ('action_validation', 'command_e…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 85 | ("action_validation", "command_event")} | Statement / continuation | Contributes ("action_validation", "command_event")} to the surrounding expression, declaration or configuration. | Interpreted in test_booster_section30_session_is_discovered_as_the_booster_s; effects depend on adjacent lines. | Enclosing construct |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | def test_generic_unitree_session_metadata(world): | Function definition | Binds test_generic_unitree_session_metadata with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_generic_unitree_session_metadata |
| 89 | s = world.sessions()["unitree-walk-1"] | Assignment / annotation | Updates s from world.sessions()['unitree-walk-1']. | Evaluated in test_generic_unitree_session_metadata; state changes may affect later calls. | s |
| 90 | assert (s.robot_id, s.robot_display_name, s.robot_model, s.schema_version, s.status) == ("unitree_r1", "Unitree R1", "R1", 1, "valid") | Assertion | Checks (s.robot_id, s.robot_display_name, s.robot_model, s.schema_version, s.status) == ('unitree_r1', 'Unitree R1', 'R1', 1, 'valid'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 91 | assert s.notes == "generic dashboard-format session" and s.frame_count == 7 and s.created_at is not None | Assertion | Checks s.notes == 'generic dashboard-format session' and s.frame_count == 7 and (s.created_at is not None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 92 | assert s.file_name == "unitree_generic.replay.jsonl"  # a name, never a path | Assertion | Checks s.file_name == 'unitree_generic.replay.jsonl'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | @pytest.mark.parametrize("sid,status,codes", [ | Function or method call | Applies pytest.mark.parametrize to 'sid,status,codes', [('empty-session', 'empty', {'empty_session'}), ('malformed', 'invalid', {'malformed_frame'}), ('out-of-order', 'invalid', {…. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 96 | ("empty-session", "empty", {"empty_session"}), | Statement / continuation | Contributes ("empty-session", "empty", {"empty_session"}), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | ("malformed", "invalid", {"malformed_frame"}), | Statement / continuation | Contributes ("malformed", "invalid", {"malformed_frame"}), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | ("out-of-order", "invalid", {"timestamp_regression"}), | Statement / continuation | Contributes ("out-of-order", "invalid", {"timestamp_regression"}), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | ("dup-seq", "invalid", {"duplicate_sequence"}), | Statement / continuation | Contributes ("dup-seq", "invalid", {"duplicate_sequence"}), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | ("future_schema", "unsupported_schema", {"unsupported_schema"}),  # header not trusted: the file name is its id | Statement / continuation | Contributes ("future_schema", "unsupported_schema", {"unsupported_schema"}), # header not trusted: the file name is its id to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | def test_bad_or_empty_sessions_are_listed_with_why_and_never_played(world, sid, status, codes): | Function definition | Binds test_bad_or_empty_sessions_are_listed_with_why_and_never_played with arguments world, sid, status, codes . | Defines the callable during module or class initialization; body runs on invocation. | test_bad_or_empty_sessions_are_listed_with_why_and_never_played |
| 103 | s = world.sessions()[sid] | Assignment / annotation | Updates s from world.sessions()[sid]. | Evaluated in test_bad_or_empty_sessions_are_listed_with_why_and_never_played; state changes may affect later calls. | s |
| 104 | assert s.status == status and codes &lt;= {i.code for i in s.issues} and s.frame_count == 0 | Assertion | Checks s.status == status and codes &lt;= {i.code for i in s.issues} and (s.frame_count == 0). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 105 | for path in (f"/api/replay/sessions/{sid}/frames", f"/api/replay/sessions/{sid}/state?at_ns={fx.T0}"): | Iteration | Binds path for members of (f'/api/replay/sessions/{sid}/frames', f'/api/replay/sessions/{sid}/state?at_ns={fx.T0}'). | Repeats the enclosed operations in test_bad_or_empty_sessions_are_listed_with_why_and_never_played. | Loop body |
| 106 | assert code(world.client.get(path)) == (422, "INVALID_REQUEST") | Assertion | Checks code(world.client.get(path)) == (422, 'INVALID_REQUEST'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | def test_unknown_optional_stream_and_gaps_are_warnings(world): | Function definition | Binds test_unknown_optional_stream_and_gaps_are_warnings with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_unknown_optional_stream_and_gaps_are_warnings |
| 110 | s = world.sessions()["unknown-stream"] | Assignment / annotation | Updates s from world.sessions()['unknown-stream']. | Evaluated in test_unknown_optional_stream_and_gaps_are_warnings; state changes may affect later calls. | s |
| 111 | assert s.status == "valid" and {i.code for i in s.issues} == {"unknown_stream", "sequence_gap"} | Assertion | Checks s.status == 'valid' and {i.code for i in s.issues} == {'unknown_stream', 'sequence_gap'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 112 | assert {x.name: x.kind for x in s.available_streams}["thermal_camera_x"] == "unknown" | Assertion | Checks {x.name: x.kind for x in s.available_streams}['thermal_camera_x'] == 'unknown'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | def test_partial_streams_and_recorded_stale_values(world): | Function definition | Binds test_partial_streams_and_recorded_stale_values with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_partial_streams_and_recorded_stale_values |
| 116 | assert [x.name for x in world.sessions()["partial-imu"].available_streams] == ["imu"] | Assertion | Checks [x.name for x in world.sessions()['partial-imu'].available_streams] == ['imu']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 117 | late = world.state("stale-sensor", fx.T0 + 900 * fx.MS) | Assignment / annotation | Updates late from world.state('stale-sensor', fx.T0 + 900 * fx.MS). | Evaluated in test_partial_streams_and_recorded_stale_values; state changes may affect later calls. | late |
| 118 | assert late["streams"][0]["payload"] == {"joints": "STALE", "age_ms": 1500}  # shown as recorded, never "fixed" | Assertion | Checks late['streams'][0]['payload'] == {'joints': 'STALE', 'age_ms': 1500}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | @pytest.mark.parametrize("bad", [ | Function or method call | Applies pytest.mark.parametrize to 'bad', ['{"timestamp_ns": 0, "sequence": 1, "source": "imu", "payload": {}}', '{"timestamp_ns": 1.5, "sequence": 1, "source": "imu", "payload": …. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 122 | '{"timestamp_ns": 0, "sequence": 1, "source": "imu", "payload": {}}',  # zero timestamp | Statement / continuation | Contributes '{"timestamp_ns": 0, "sequence": 1, "source": "imu", "payload": {}}', # zero timestamp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | '{"timestamp_ns": 1.5, "sequence": 1, "source": "imu", "payload": {}}',  # float timestamp | Statement / continuation | Contributes '{"timestamp_ns": 1.5, "sequence": 1, "source": "imu", "payload": {}}', # float timestamp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | '{"timestamp_ns": "1790000000000000000", "sequence": 1, "source": "imu", "payload": {}}',  # string timestamp | Statement / continuation | Contributes '{"timestamp_ns": "1790000000000000000", "sequence": 1, "source": "imu", "payload": {}}', # string timestamp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | '{"timestamp_ns": true, "sequence": 1, "source": "imu", "payload": {}}',  # bool | Statement / continuation | Contributes '{"timestamp_ns": true, "sequence": 1, "source": "imu", "payload": {}}', # bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | '{"timestamp_ns": -5, "sequence": 1, "source": "imu", "payload": {}}', | Statement / continuation | Contributes '{"timestamp_ns": -5, "sequence": 1, "source": "imu", "payload": {}}', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | '{"timestamp_ns": 1, "sequence": 1, "source": "", "payload": {}}', | Statement / continuation | Contributes '{"timestamp_ns": 1, "sequence": 1, "source": "", "payload": {}}', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | '{"timestamp_ns": 1, "sequence": 1, "source": "IMU; rm -rf /", "payload": {}}', | Statement / continuation | Contributes '{"timestamp_ns": 1, "sequence": 1, "source": "IMU; rm -rf /", "payload": {}}', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | '{"timestamp_ns": 1, "sequence": 1, "source": "imu", "payload": "{}"}', | Statement / continuation | Contributes '{"timestamp_ns": 1, "sequence": 1, "source": "imu", "payload": "{}"}', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | '{"timestamp_ns": 1, "sequence": 1, "source": "imu"}', | Statement / continuation | Contributes '{"timestamp_ns": 1, "sequence": 1, "source": "imu"}', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | '[1, 2, 3]', | Statement / continuation | Contributes '[1, 2, 3]', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | def test_malformed_booster_lines_reject_the_session(tmp_path, bad): | Function definition | Binds test_malformed_booster_lines_reject_the_session with arguments tmp_path, bad . | Defines the callable during module or class initialization; body runs on invocation. | test_malformed_booster_lines_reject_the_session |
| 134 | w = World(tmp_path) | Assignment / annotation | Updates w from World(tmp_path). | Evaluated in test_malformed_booster_lines_reject_the_session; state changes may affect later calls. | w |
| 135 | (w.booster_root / "telemetry.jsonl").write_text(bad + "\\n")  # alone: nothing else (ordering) can reject it | Function or method call | Applies (w.booster_root / 'telemetry.jsonl').write_text to bad + '\\n'. | Runs when test_malformed_booster_lines_reject_the_session reaches the expression. | (w.booster_root / 'telemetry.jsonl').write_text |
| 136 | with w: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 137 | s = w.sessions()["booster_t2-telemetry"] | Assignment / annotation | Updates s from w.sessions()['booster_t2-telemetry']. | Evaluated in test_malformed_booster_lines_reject_the_session; state changes may affect later calls. | s |
| 138 | assert s.status == "invalid" and s.frame_count == 0 and [i.code for i in s.issues] == ["malformed_frame"] | Assertion | Checks s.status == 'invalid' and s.frame_count == 0 and ([i.code for i in s.issues] == ['malformed_frame']). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | def test_a_header_naming_an_unregistered_robot_has_no_owner(tmp_path): | Function definition | Binds test_a_header_naming_an_unregistered_robot_has_no_owner with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_a_header_naming_an_unregistered_robot_has_no_owner |
| 142 | w = World(tmp_path) | Assignment / annotation | Updates w from World(tmp_path). | Evaluated in test_a_header_naming_an_unregistered_robot_has_no_owner; state changes may affect later calls. | w |
| 143 | (w.data / "replay" / "ghost.replay.jsonl").write_text(fx.header("ghost", "spot_x") + "\\n" + fx.frame(1, 0, "imu") + "\\n") | Function or method call | Applies (w.data / 'replay' / 'ghost.replay.jsonl').write_text to fx.header('ghost', 'spot_x') + '\\n' + fx.frame(1, 0, 'imu') + '\\n'. | Runs when test_a_header_naming_an_unregistered_robot_has_no_owner reaches the expression. | (w.data / 'replay' / 'ghost.replay.jsonl').write_text |
| 144 | with w: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 145 | s = w.sessions()["ghost"] | Assignment / annotation | Updates s from w.sessions()['ghost']. | Evaluated in test_a_header_naming_an_unregistered_robot_has_no_owner; state changes may affect later calls. | s |
| 146 | assert s.status == "invalid" and s.robot_id is None and "unknown_robot" in {i.code for i in s.issues} | Assertion | Checks s.status == 'invalid' and s.robot_id is None and ('unknown_robot' in {i.code for i in s.issues}). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | # ---- bounded frame reads --------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | def test_frame_pages_follow_the_cursor_and_are_bounded(world): | Function definition | Binds test_frame_pages_follow_the_cursor_and_are_bounded with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_frame_pages_follow_the_cursor_and_are_bounded |
| 153 | frames, after = [], None | Assignment / annotation | Updates (frames, after) from ([], None). | Evaluated in test_frame_pages_follow_the_cursor_and_are_bounded; state changes may affect later calls. | (frames, after) |
| 154 | while True: | Conditional loop | Repeats while True is true. | Runs until the guard changes or control exits. | Loop body |
| 155 | params = {"limit": 3, **({"after_sequence": after} if after is not None else {})} | Assignment / annotation | Updates params from {'limit': 3, **({'after_sequence': after} if after is not None else {})}. | Evaluated in test_frame_pages_follow_the_cursor_and_are_bounded; state changes may affect later calls. | params |
| 156 | page = world.client.get("/api/replay/sessions/booster_t2-telemetry/frames", params=params).json() | Assignment / annotation | Updates page from world.client.get('/api/replay/sessions/booster_t2-telemetry/frames', params=params).json(). | Evaluated in test_frame_pages_follow_the_cursor_and_are_bounded; state changes may affect later calls. | page |
| 157 | assert page["source"] == "REPLAY" and len(page["frames"]) &lt;= 3 and page["total"] == 7 | Assertion | Checks page['source'] == 'REPLAY' and len(page['frames']) &lt;= 3 and (page['total'] == 7). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 158 | frames += page["frames"] | Assignment / annotation | Updates frames from page['frames']. | Evaluated in test_frame_pages_follow_the_cursor_and_are_bounded; state changes may affect later calls. | frames |
| 159 | after = page["next_after_sequence"] | Assignment / annotation | Updates after from page['next_after_sequence']. | Evaluated in test_frame_pages_follow_the_cursor_and_are_bounded; state changes may affect later calls. | after |
| 160 | if after is None: | Conditional | Checks after is None. | Only the matching branch executes in test_frame_pages_follow_the_cursor_and_are_bounded. | Branch body |
| 161 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in test_frame_pages_follow_the_cursor_and_are_bounded; effects depend on adjacent lines. | Enclosing construct |
| 162 | assert [f["sequence"] for f in frames] == [1, 2, 3, 4, 5, 6, 7] | Assertion | Checks [f['sequence'] for f in frames] == [1, 2, 3, 4, 5, 6, 7]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 163 | assert all(f["robot_id"] == "booster_t2" and f["source"] == "REPLAY" for f in frames) | Assertion | Checks all((f['robot_id'] == 'booster_t2' and f['source'] == 'REPLAY' for f in frames)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 164 | odo = world.client.get("/api/replay/sessions/booster_t2-telemetry/frames", params={"stream": "odometry"}).json() | Assignment / annotation | Updates odo from world.client.get('/api/replay/sessions/booster_t2-telemetry/frames', params={'stream': 'odometry'}).json(). | Evaluated in test_frame_pages_follow_the_cursor_and_are_bounded; state changes may affect later calls. | odo |
| 165 | assert [f["sequence"] for f in odo["frames"]] == [2, 5, 7] | Assertion | Checks [f['sequence'] for f in odo['frames']] == [2, 5, 7]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 166 | for limit in (0, 1001, 10**9): | Iteration | Binds limit for members of (0, 1001, 10 ** 9). | Repeats the enclosed operations in test_frame_pages_follow_the_cursor_and_are_bounded. | Loop body |
| 167 | assert world.client.get("/api/replay/sessions/booster_t2-telemetry/frames", params={"limit": limit}).status_code == 422 | Assertion | Checks world.client.get('/api/replay/sessions/booster_t2-telemetry/frames', params={'limit': limit}).status_code == 422. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 168 | assert code(world.client.get("/api/replay/sessions/nope/frames")) == (404, "NOT_FOUND") | Assertion | Checks code(world.client.get('/api/replay/sessions/nope/frames')) == (404, 'NOT_FOUND'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | # ---- seek: state at a timestamp --------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | def test_seek_shows_the_latest_frame_per_stream_and_nothing_later(world): | Function definition | Binds test_seek_shows_the_latest_frame_per_stream_and_nothing_later with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_seek_shows_the_latest_frame_per_stream_and_nothing_later |
| 175 | early = world.state("booster_t2-telemetry", fx.T0 + 150 * fx.MS) | Assignment / annotation | Updates early from world.state('booster_t2-telemetry', fx.T0 + 150 * fx.MS). | Evaluated in test_seek_shows_the_latest_frame_per_stream_and_nothing_later; state changes may affect later calls. | early |
| 176 | assert early["frame_index"] == 1 and early["frames_seen"] == 2 | Assertion | Checks early['frame_index'] == 1 and early['frames_seen'] == 2. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 177 | assert {s["stream"]: s["payload"] for s in early["streams"]} == {"imu": {"roll": 0.01, "pitch": 0.02, "yaw": 0.0}, | Assertion | Checks {s['stream']: s['payload'] for s in early['streams']} == {'imu': {'roll': 0.01, 'pitch': 0.02, 'yaw': 0.0}, 'odometry': {'x': 0.0, 'y': 0.0, 'theta':…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 178 | "odometry": {"x": 0.0, "y": 0.0, "theta": 0.0}} | Statement / continuation | Contributes "odometry": {"x": 0.0, "y": 0.0, "theta": 0.0}} to the surrounding expression, declaration or configuration. | Interpreted in test_seek_shows_the_latest_frame_per_stream_and_nothing_later; effects depend on adjacent lines. | Enclosing construct |
| 179 | assert early["events"] == [] | Assertion | Checks early['events'] == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 180 | late = world.state("booster_t2-telemetry", fx.T0 + 450 * fx.MS) | Assignment / annotation | Updates late from world.state('booster_t2-telemetry', fx.T0 + 450 * fx.MS). | Evaluated in test_seek_shows_the_latest_frame_per_stream_and_nothing_later; state changes may affect later calls. | late |
| 181 | assert {s["stream"]: s["payload"]["x"] for s in late["streams"] if s["stream"] == "odometry"} == {"odometry": 0.05} | Assertion | Checks {s['stream']: s['payload']['x'] for s in late['streams'] if s['stream'] == 'odometry'} == {'odometry': 0.05}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 182 | assert [e["stream"] for e in late["events"]] == ["keyboard_teleop"] | Assertion | Checks [e['stream'] for e in late['events']] == ['keyboard_teleop']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 183 | back = world.state("booster_t2-telemetry", fx.T0 + 150 * fx.MS)  # seeking back clears later state | Assignment / annotation | Updates back from world.state('booster_t2-telemetry', fx.T0 + 150 * fx.MS). | Evaluated in test_seek_shows_the_latest_frame_per_stream_and_nothing_later; state changes may affect later calls. | back |
| 184 | assert back == early | Assertion | Checks back == early. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 185 | between = world.state("booster_t2-telemetry", fx.T0 + 700 * fx.MS)  # no interpolation between 0.05 and 0.2 | Assignment / annotation | Updates between from world.state('booster_t2-telemetry', fx.T0 + 700 * fx.MS). | Evaluated in test_seek_shows_the_latest_frame_per_stream_and_nothing_later; state changes may affect later calls. | between |
| 186 | assert [s["payload"]["x"] for s in between["streams"] if s["stream"] == "odometry"] == [0.05] | Assertion | Checks [s['payload']['x'] for s in between['streams'] if s['stream'] == 'odometry'] == [0.05]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 187 | assert world.state("booster_t2-telemetry", 0)["frame_index"] == 0  # clamped to the session | Assertion | Checks world.state('booster_t2-telemetry', 0)['frame_index'] == 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 188 | by_offset = world.client.get("/api/replay/sessions/booster_t2-telemetry/state", params={"offset_ns": 450 * fx.MS}).json() | Assignment / annotation | Updates by_offset from world.client.get('/api/replay/sessions/booster_t2-telemetry/state', params={'offset_ns': 450 * fx.MS}).json(). | Evaluated in test_seek_shows_the_latest_frame_per_stream_and_nothing_later; state changes may affect later calls. | by_offset |
| 189 | assert by_offset == late and late["offset_ns"] == 450 * fx.MS and late["duration_ns"] == 1000 * fx.MS | Assertion | Checks by_offset == late and late['offset_ns'] == 450 * fx.MS and (late['duration_ns'] == 1000 * fx.MS). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 190 | assert world.client.get("/api/replay/sessions/booster_t2-telemetry/state").status_code == 422  # one instant required | Assertion | Checks world.client.get('/api/replay/sessions/booster_t2-telemetry/state').status_code == 422. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 191 | assert [f["offset_ns"] for f in world.client.get("/api/replay/sessions/booster_t2-telemetry/frames").json()["frames"]][:3] == [0, 100 * fx.MS, 200 * fx.MS] | Assertion | Checks [f['offset_ns'] for f in world.client.get('/api/replay/sessions/booster_t2-telemetry/frames').json()['frames']][:3] == [0, 100 * fx.MS, 200 * fx.MS]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 192 | end = world.state("booster_t2-telemetry", fx.T0 + 10**12) | Assignment / annotation | Updates end from world.state('booster_t2-telemetry', fx.T0 + 10 ** 12). | Evaluated in test_seek_shows_the_latest_frame_per_stream_and_nothing_later; state changes may affect later calls. | end |
| 193 | assert end["at_ns"] == end["ended_at_ns"] and end["frames_seen"] == 7 | Assertion | Checks end['at_ns'] == end['ended_at_ns'] and end['frames_seen'] == 7. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | # ---- isolation and command events ----------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 | def test_replay_never_touches_live_state_or_command_paths(world, monkeypatch): | Function definition | Binds test_replay_never_touches_live_state_or_command_paths with arguments world, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_replay_never_touches_live_state_or_command_paths |
| 200 | services = world.app.state.services | Assignment / annotation | Updates services from world.app.state.services. | Evaluated in test_replay_never_touches_live_state_or_command_paths; state changes may affect later calls. | services |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | def boom(*a, **k): | Function definition | Binds boom with arguments *a, **k . | Defines the callable during module or class initialization; body runs on invocation. | boom |
| 203 | raise AssertionError("replay reached a command path") | Exception | Raises AssertionError('replay reached a command path'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | for target, name in ((services.motion_requests, "request"), (services.manipulation, "request"), (services.navigation, "goal"), | Iteration | Binds (target, name) for members of ((services.motion_requests, 'request'), (services.manipulation, 'request'), (services.navigation, 'goal'), (services.navigation, 'cancel'),…. | Repeats the enclosed operations in test_replay_never_touches_live_state_or_command_paths. | Loop body |
| 206 | (services.navigation, "cancel"), (services.tasks, "run"), (services.tasks, "propose"), (services.robots, "teleop")): | Statement / continuation | Contributes (services.navigation, "cancel"), (services.tasks, "run"), (services.tasks, "propose"), (services.robots, "teleop")): to the surrounding expression, declaration or configuration. | Interpreted in test_replay_never_touches_live_state_or_command_paths; effects depend on adjacent lines. | Enclosing construct |
| 207 | monkeypatch.setattr(target, name, boom) | Function or method call | Applies monkeypatch.setattr to target, name, boom. | Runs when test_replay_never_touches_live_state_or_command_paths reaches the expression. | monkeypatch.setattr |
| 208 | live_before = world.client.get("/api/robots/booster_t2/telemetry").json() | Assignment / annotation | Updates live_before from world.client.get('/api/robots/booster_t2/telemetry').json(). | Evaluated in test_replay_never_touches_live_state_or_command_paths; state changes may affect later calls. | live_before |
| 209 | health_before = world.client.get("/api/robots/booster_t2/health").json()["status"] | Assignment / annotation | Updates health_before from world.client.get('/api/robots/booster_t2/health').json()['status']. | Evaluated in test_replay_never_touches_live_state_or_command_paths; state changes may affect later calls. | health_before |
| 210 | for sid in ("booster-commands", "booster_t2-telemetry", "unitree-walk-1"): | Iteration | Binds sid for members of ('booster-commands', 'booster_t2-telemetry', 'unitree-walk-1'). | Repeats the enclosed operations in test_replay_never_touches_live_state_or_command_paths. | Loop body |
| 211 | world.client.get(f"/api/replay/sessions/{sid}/frames") | Function or method call | Applies world.client.get to f'/api/replay/sessions/{sid}/frames'. | Runs when test_replay_never_touches_live_state_or_command_paths reaches the expression. | world.client.get |
| 212 | world.state(sid, fx.T0 + 10**12) | Function or method call | Applies world.state to sid, fx.T0 + 10 ** 12. | Runs when test_replay_never_touches_live_state_or_command_paths reaches the expression. | world.state |
| 213 | live_after = world.client.get("/api/robots/booster_t2/telemetry").json() | Assignment / annotation | Updates live_after from world.client.get('/api/robots/booster_t2/telemetry').json(). | Evaluated in test_replay_never_touches_live_state_or_command_paths; state changes may affect later calls. | live_after |
| 214 | assert live_after["source"] == live_before["source"] == "ROS" | Assertion | Checks live_after['source'] == live_before['source'] == 'ROS'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 215 | assert live_after["robot_state"]["odometry"] == live_before["robot_state"]["odometry"]  # 1.0, 2.0 never written live | Assertion | Checks live_after['robot_state']['odometry'] == live_before['robot_state']['odometry']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 216 | assert world.client.get("/api/robots/booster_t2/health").json()["status"] == health_before | Assertion | Checks world.client.get('/api/robots/booster_t2/health').json()['status'] == health_before. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 217 | assert world.feed.published == [] | Assertion | Checks world.feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 218 | assert world.client.get("/api/robots/booster_t2/motions/log").json() == [] | Assertion | Checks world.client.get('/api/robots/booster_t2/motions/log').json() == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 219 | assert world.client.get("/api/robots/booster_t2/ai/tasks").json()["tasks"] == [] | Assertion | Checks world.client.get('/api/robots/booster_t2/ai/tasks').json()['tasks'] == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | def test_recorded_commands_are_events_shown_never_executed(world): | Function definition | Binds test_recorded_commands_are_events_shown_never_executed with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_recorded_commands_are_events_shown_never_executed |
| 223 | pwned = Path("/tmp/pwned") | Assignment / annotation | Updates pwned from Path('/tmp/pwned'). | Evaluated in test_recorded_commands_are_events_shown_never_executed; state changes may affect later calls. | pwned |
| 224 | pwned.unlink(missing_ok=True) | Function or method call | Applies pwned.unlink to the configured arguments. | Runs when test_recorded_commands_are_events_shown_never_executed reaches the expression. | pwned.unlink |
| 225 | state = world.state("booster-commands", fx.T0 + 10**12) | Assignment / annotation | Updates state from world.state('booster-commands', fx.T0 + 10 ** 12). | Evaluated in test_recorded_commands_are_events_shown_never_executed; state changes may affect later calls. | state |
| 226 | assert [e["stream"] for e in state["events"]] == ["teleop", "motion", "manipulation", "navigation", "ai_task"] | Assertion | Checks [e['stream'] for e in state['events']] == ['teleop', 'motion', 'manipulation', 'navigation', 'ai_task']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 227 | assert all(e["kind"] == "command_event" and e["source"] == "REPLAY" for e in state["events"]) | Assertion | Checks all((e['kind'] == 'command_event' and e['source'] == 'REPLAY' for e in state['events'])). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 228 | assert state["events"][4]["payload"]["code"].startswith("__import__")  # data, as recorded | Assertion | Checks state['events'][4]['payload']['code'].startswith('__import__'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 229 | assert not pwned.exists() | Assertion | Checks not pwned.exists(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 230 | assert world.client.get("/api/robots/booster_t2/motions/log").json() == [] and world.feed.published == [] | Assertion | Checks world.client.get('/api/robots/booster_t2/motions/log').json() == [] and world.feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | def test_the_active_robot_never_changes_a_session_owner(world): | Function definition | Binds test_the_active_robot_never_changes_a_session_owner with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_the_active_robot_never_changes_a_session_owner |
| 234 | before = {k: v.robot_id for k, v in world.sessions().items()} | Assignment / annotation | Updates before from {k: v.robot_id for k, v in world.sessions().items()}. | Evaluated in test_the_active_robot_never_changes_a_session_owner; state changes may affect later calls. | before |
| 235 | assert world.client.post("/api/robots/active/unitree_r1").status_code == 200 | Assertion | Checks world.client.post('/api/robots/active/unitree_r1').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 236 | assert {k: v.robot_id for k, v in world.sessions().items()} == before | Assertion | Checks {k: v.robot_id for k, v in world.sessions().items()} == before. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 237 | assert world.state("booster_t2-telemetry", fx.T0)["robot_id"] == "booster_t2" | Assertion | Checks world.state('booster_t2-telemetry', fx.T0)['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | def test_unitree_replay_reads_build_no_runtime(tmp_path): | Function definition | Binds test_unitree_replay_reads_build_no_runtime with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_replay_reads_build_no_runtime |
| 241 | factory = SpyFactory() | Assignment / annotation | Updates factory from SpyFactory(). | Evaluated in test_unitree_replay_reads_build_no_runtime; state changes may affect later calls. | factory |
| 242 | with World(tmp_path, unitree=UnitreeR1Adapter(runtime_factory=factory)) as w: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 243 | w.sessions() | Function or method call | Applies w.sessions to the configured arguments. | Runs when test_unitree_replay_reads_build_no_runtime reaches the expression. | w.sessions |
| 244 | w.state("unitree-walk-1", fx.T0) | Function or method call | Applies w.state to 'unitree-walk-1', fx.T0. | Runs when test_unitree_replay_reads_build_no_runtime reaches the expression. | w.state |
| 245 | assert factory.calls == 0 | Assertion | Checks factory.calls == 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | def test_every_replay_frame_is_labelled_replay(): | Function definition | Binds test_every_replay_frame_is_labelled_replay with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_every_replay_frame_is_labelled_replay |
| 249 | with pytest.raises(ValueError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 250 | ReplayFrame(sequence=1, timestamp_ns=1, robot_id="booster_t2", stream="imu", kind="telemetry", payload={}, source="ROS") | Function or method call | Applies ReplayFrame to the configured arguments. | Runs when test_every_replay_frame_is_labelled_replay reaches the expression. | ReplayFrame |
| 251 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 | # ---- import ----------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 255 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 256 | def _import(w, name, content, robot_id=None): | Function definition | Binds _import with arguments w, name, content, robot_id=None . | Defines the callable during module or class initialization; body runs on invocation. | _import |
| 257 | return w.client.post("/api/replay/import", json={"file_name": name, "content": content, **({"robot_id": robot_id} if robot_id else {})}) | Return | Exits with w.client.post('/api/replay/import', json={'file_name': name, 'content': content, **({'robot_id': robot_id} if robot_id else {})}). | Control and any result return to the caller. | Caller |
| 258 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 260 | def test_import_stores_a_valid_session_in_the_dashboard_directory_only(world): | Function definition | Binds test_import_stores_a_valid_session_in_the_dashboard_directory_only with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_import_stores_a_valid_session_in_the_dashboard_directory_only |
| 261 | content = "\\n".join([fx.header("imported-1", "booster_t2"), fx.frame(1, 0, "imu"), fx.frame(2, 10, "imu")]) | Assignment / annotation | Updates content from '\\n'.join([fx.header('imported-1', 'booster_t2'), fx.frame(1, 0, 'imu'), fx.frame(2, 10, 'imu')]). | Evaluated in test_import_stores_a_valid_session_in_the_dashboard_directory_only; state changes may affect later calls. | content |
| 262 | r = _import(world, "my_session", content) | Assignment / annotation | Updates r from _import(world, 'my_session', content). | Evaluated in test_import_stores_a_valid_session_in_the_dashboard_directory_only; state changes may affect later calls. | r |
| 263 | assert r.status_code == 200 and r.json()["stored_as"] == "my_session.replay.jsonl" | Assertion | Checks r.status_code == 200 and r.json()['stored_as'] == 'my_session.replay.jsonl'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 264 | assert (world.data / "replay" / "my_session.replay.jsonl").read_text().startswith('{"type": "replay_session"') | API call | Invokes (world.data / 'replay' / 'my_session.replay.jsonl').read_text with the resolved arguments. | (world.data / 'replay' / 'my_session.replay.jsonl').read_text. Runs in test_import_stores_a_valid_session_in_the_dashboard_directory_only. | (world.data / 'replay' / 'my_session.replay.jsonl').read_text |
| 265 | assert world.sessions()["imported-1"].status == "valid" | Assertion | Checks world.sessions()['imported-1'].status == 'valid'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 266 | assert code(_import(world, "my_session", content)) == (409, "REQUEST_ID_CONFLICT")  # never overwrites | Assertion | Checks code(_import(world, 'my_session', content)) == (409, 'REQUEST_ID_CONFLICT'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | def test_import_of_a_section30_recording_needs_its_robot(world): | Function definition | Binds test_import_of_a_section30_recording_needs_its_robot with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_import_of_a_section30_recording_needs_its_robot |
| 270 | content = "\\n".join(fx.BOOSTER_SECTION30) | Assignment / annotation | Updates content from '\\n'.join(fx.BOOSTER_SECTION30). | Evaluated in test_import_of_a_section30_recording_needs_its_robot; state changes may affect later calls. | content |
| 271 | assert code(_import(world, "rec", content)) == (422, "INVALID_REQUEST") | Assertion | Checks code(_import(world, 'rec', content)) == (422, 'INVALID_REQUEST'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 272 | assert code(_import(world, "rec", content, robot_id="unitree_r1")) == (422, "INVALID_REQUEST")  # R1 records no such format | Assertion | Checks code(_import(world, 'rec', content, robot_id='unitree_r1')) == (422, 'INVALID_REQUEST'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 273 | r = _import(world, "rec", content, robot_id="booster_t2") | Assignment / annotation | Updates r from _import(world, 'rec', content, robot_id='booster_t2'). | Evaluated in test_import_of_a_section30_recording_needs_its_robot; state changes may affect later calls. | r |
| 274 | assert r.status_code == 200 and r.json()["session"]["session_id"] == "import-rec" and r.json()["session"]["robot_id"] == "booster_t2" | Assertion | Checks r.status_code == 200 and r.json()['session']['session_id'] == 'import-rec' and (r.json()['session']['robot_id'] == 'booster_t2'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 275 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 | @pytest.mark.parametrize("name", ["../evil", "..", "a/b", "/etc/passwd", "x\\\\y", ".hidden", "a b", "$(rm -rf ~)", "~/x", "a" * 100]) | Function or method call | Applies pytest.mark.parametrize to 'name', ['../evil', '..', 'a/b', '/etc/passwd', 'x\\\\y', '.hidden', 'a b', '$(rm -rf ~)', '~/x', 'a' * 100]. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 278 | def test_import_path_traversal_and_odd_names_are_rejected(world, name): | Function definition | Binds test_import_path_traversal_and_odd_names_are_rejected with arguments world, name . | Defines the callable during module or class initialization; body runs on invocation. | test_import_path_traversal_and_odd_names_are_rejected |
| 279 | content = "\\n".join([fx.header("trav", "booster_t2"), fx.frame(1, 0, "imu")]) | Assignment / annotation | Updates content from '\\n'.join([fx.header('trav', 'booster_t2'), fx.frame(1, 0, 'imu')]). | Evaluated in test_import_path_traversal_and_odd_names_are_rejected; state changes may affect later calls. | content |
| 280 | assert _import(world, name, content).status_code == 422 | Assertion | Checks _import(world, name, content).status_code == 422. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 281 | assert not any(p.name == "trav" for p in world.data.rglob("*")) | Assertion | Checks not any((p.name == 'trav' for p in world.data.rglob('*'))). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 282 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 283 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 284 | @pytest.mark.parametrize("fixture", ["malformed.replay.jsonl", "out_of_order.replay.jsonl", "duplicate_sequence.replay.jsonl", | Function or method call | Applies pytest.mark.parametrize to 'fixture', ['malformed.replay.jsonl', 'out_of_order.replay.jsonl', 'duplicate_sequence.replay.jsonl', 'future_schema.replay.jsonl', 'empty.repla…. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 285 | "future_schema.replay.jsonl", "empty.replay.jsonl"]) | Statement / continuation | Contributes "future_schema.replay.jsonl", "empty.replay.jsonl"]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 286 | def test_import_refuses_invalid_sessions(world, fixture): | Function definition | Binds test_import_refuses_invalid_sessions with arguments world, fixture . | Defines the callable during module or class initialization; body runs on invocation. | test_import_refuses_invalid_sessions |
| 287 | r = _import(world, "bad", "\\n".join(fx.FIXTURES[fixture])) | Assignment / annotation | Updates r from _import(world, 'bad', '\\n'.join(fx.FIXTURES[fixture])). | Evaluated in test_import_refuses_invalid_sessions; state changes may affect later calls. | r |
| 288 | assert r.status_code == 422 and not (world.data / "replay" / "bad.replay.jsonl").exists() | Assertion | Checks r.status_code == 422 and (not (world.data / 'replay' / 'bad.replay.jsonl').exists()). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 289 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 291 | def test_import_size_limit_and_extra_fields(world): | Function definition | Binds test_import_size_limit_and_extra_fields with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_import_size_limit_and_extra_fields |
| 292 | from app.services.replay_service import MAX_IMPORT_BYTES | Python import | from app.services.replay_service import MAX_IMPORT_BYTES | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 293 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 294 | head = fx.header("big", "booster_t2") + "\\n" | Assignment / annotation | Updates head from fx.header('big', 'booster_t2') + '\\n'. | Evaluated in test_import_size_limit_and_extra_fields; state changes may affect later calls. | head |
| 295 | filler = fx.frame(1, 0, "imu", pad="x" * 100) + "\\n" | Assignment / annotation | Updates filler from fx.frame(1, 0, 'imu', pad='x' * 100) + '\\n'. | Evaluated in test_import_size_limit_and_extra_fields; state changes may affect later calls. | filler |
| 296 | big = head + filler * (MAX_IMPORT_BYTES // len(filler) + 1) | Assignment / annotation | Updates big from head + filler * (MAX_IMPORT_BYTES // len(filler) + 1). | Evaluated in test_import_size_limit_and_extra_fields; state changes may affect later calls. | big |
| 297 | assert code(_import(world, "big", big)) == (422, "INVALID_REQUEST") | Assertion | Checks code(_import(world, 'big', big)) == (422, 'INVALID_REQUEST'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 298 | assert world.client.post("/api/replay/import", json={"file_name": "x", "content": "{}", "path": "/tmp/x"}).status_code == 422 | Assertion | Checks world.client.post('/api/replay/import', json={'file_name': 'x', 'content': '{}', 'path': '/tmp/x'}).status_code == 422. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 299 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 300 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 301 | def test_import_without_a_data_directory_is_unavailable(tmp_path): | Function definition | Binds test_import_without_a_data_directory_is_unavailable with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_import_without_a_data_directory_is_unavailable |
| 302 | with World(tmp_path, data_dir=False) as w: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 303 | assert code(_import(w, "x", fx.header("x", "booster_t2"))) == (503, "CAPABILITY_UNAVAILABLE") | Assertion | Checks code(_import(w, 'x', fx.header('x', 'booster_t2'))) == (503, 'CAPABILITY_UNAVAILABLE'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 304 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 305 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 306 | def test_replay_never_writes_into_the_unitree_project(world): | Function definition | Binds test_replay_never_writes_into_the_unitree_project with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_replay_never_writes_into_the_unitree_project |
| 307 | before = sorted(str(p) for p in UNITREE_REPO.rglob("*.replay.jsonl")) if UNITREE_REPO.exists() else [] | Assignment / annotation | Updates before from sorted((str(p) for p in UNITREE_REPO.rglob('*.replay.jsonl'))) if UNITREE_REPO.exists() else []. | Evaluated in test_replay_never_writes_into_the_unitree_project; state changes may affect later calls. | before |
| 308 | _import(world, "u", "\\n".join(fx.UNITREE_GENERIC).replace("unitree-walk-1", "u-copy")) | Function or method call | Applies _import to world, 'u', '\\n'.join(fx.UNITREE_GENERIC).replace('unitree-walk-1', 'u-copy'). | Runs when test_replay_never_writes_into_the_unitree_project reaches the expression. | _import |
| 309 | after = sorted(str(p) for p in UNITREE_REPO.rglob("*.replay.jsonl")) if UNITREE_REPO.exists() else [] | Assignment / annotation | Updates after from sorted((str(p) for p in UNITREE_REPO.rglob('*.replay.jsonl'))) if UNITREE_REPO.exists() else []. | Evaluated in test_replay_never_writes_into_the_unitree_project; state changes may affect later calls. | after |
| 310 | assert before == after | Assertion | Checks before == after. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 311 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 312 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 313 | # ---- architecture ------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 314 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 315 | REPLAY_MODULES = ("models/replay.py", "replay/source.py", "replay/reader.py", "services/replay_service.py", "api/replay.py", | Assignment / annotation | Updates REPLAY_MODULES from ('models/replay.py', 'replay/source.py', 'replay/reader.py', 'services/replay_service.py', 'api/replay.py', 'robots/booster_t2/replay.py'). | Evaluated in module / file scope; state changes may affect later calls. | REPLAY_MODULES |
| 316 | "robots/booster_t2/replay.py") | Statement / continuation | Contributes "robots/booster_t2/replay.py") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 317 | COMMAND_MODULES = ("app.services.motion_requests", "app.services.manipulation_service", "app.services.navigation_service", | Assignment / annotation | Updates COMMAND_MODULES from ('app.services.motion_requests', 'app.services.manipulation_service', 'app.services.navigation_service', 'app.services.task_service', 'app.services.command_gua…. | Evaluated in module / file scope; state changes may affect later calls. | COMMAND_MODULES |
| 318 | "app.services.task_service", "app.services.command_guard", "app.services.telemetry_hub", "app.api.teleop", | Statement / continuation | Contributes "app.services.task_service", "app.services.command_guard", "app.services.telemetry_hub", "app.api.teleop", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 319 | "app.robots.booster_t2.teleop_service", "app.robots.booster_t2.motion_service", "app.robots.unitree_r1.motions", | Statement / continuation | Contributes "app.robots.booster_t2.teleop_service", "app.robots.booster_t2.motion_service", "app.robots.unitree_r1.motions", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 320 | "app.services.robot_scope", "app.services.runtime_manager") | Statement / continuation | Contributes "app.services.robot_scope", "app.services.runtime_manager") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 321 | VENDOR = ("booster_robotics_sdk", "unitree_sdk2py", "rclpy", "booster_interface", "cyclonedds", "subprocess", "pickle", "yaml") | Assignment / annotation | Updates VENDOR from ('booster_robotics_sdk', 'unitree_sdk2py', 'rclpy', 'booster_interface', 'cyclonedds', 'subprocess', 'pickle', 'yaml'). | Evaluated in module / file scope; state changes may affect later calls. | VENDOR |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 324 | def _tree(rel): | Function definition | Binds _tree with arguments rel . | Defines the callable during module or class initialization; body runs on invocation. | _tree |
| 325 | return ast.parse((APP / rel).read_text(encoding="utf-8")) | API call | Invokes (APP / rel).read_text with the resolved arguments. | encoding='utf-8'. Runs in _tree. | (APP / rel).read_text |
| 326 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 327 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 328 | def test_replay_imports_no_command_path_vendor_sdk_or_code_loader(): | Function definition | Binds test_replay_imports_no_command_path_vendor_sdk_or_code_loader with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_replay_imports_no_command_path_vendor_sdk_or_code_loader |
| 329 | for rel in REPLAY_MODULES: | Iteration | Binds rel for members of REPLAY_MODULES. | Repeats the enclosed operations in test_replay_imports_no_command_path_vendor_sdk_or_code_loader. | Loop body |
| 330 | tree = _tree(rel) | Assignment / annotation | Updates tree from _tree(rel). | Evaluated in test_replay_imports_no_command_path_vendor_sdk_or_code_loader; state changes may affect later calls. | tree |
| 331 | names = [a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names] | Assignment / annotation | Updates names from [a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names]. | Evaluated in test_replay_imports_no_command_path_vendor_sdk_or_code_loader; state changes may affect later calls. | names |
| 332 | names += [n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module] | Assignment / annotation | Updates names from [n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module]. | Evaluated in test_replay_imports_no_command_path_vendor_sdk_or_code_loader; state changes may affect later calls. | names |
| 333 | for name in names: | Iteration | Binds name for members of names. | Repeats the enclosed operations in test_replay_imports_no_command_path_vendor_sdk_or_code_loader. | Loop body |
| 334 | assert not name.startswith(COMMAND_MODULES + VENDOR), f"{rel} imports {name}" | Assertion | Checks not name.startswith(COMMAND_MODULES + VENDOR). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 335 | builtins = {n.func.id for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)} | Assignment / annotation | Updates builtins from {n.func.id for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)}. | Evaluated in test_replay_imports_no_command_path_vendor_sdk_or_code_loader; state changes may affect later calls. | builtins |
| 336 | attrs = {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)} | Assignment / annotation | Updates attrs from {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}. | Evaluated in test_replay_imports_no_command_path_vendor_sdk_or_code_loader; state changes may affect later calls. | attrs |
| 337 | assert not builtins & {"eval", "exec", "compile", "__import__", "getattr", "open"}, rel | Assertion | Checks not builtins & {'eval', 'exec', 'compile', '__import__', 'getattr', 'open'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 338 | assert not attrs & {"import_module", "system", "popen", "run", "Popen", "load_module"}, rel | Assertion | Checks not attrs & {'import_module', 'system', 'popen', 'run', 'Popen', 'load_module'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 339 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 340 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 341 | def test_replay_routes_are_reads_plus_one_data_import(): | Function definition | Binds test_replay_routes_are_reads_plus_one_data_import with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_replay_routes_are_reads_plus_one_data_import |
| 342 | routes = {(m, p) for p, ops in create_app(Settings(), run_background=False).openapi()["paths"].items() if p.startswith("/api/replay") | Assignment / annotation | Updates routes from {(m, p) for p, ops in create_app(Settings(), run_background=False).openapi()['paths'].items() if p.startswith('/api/replay') for m in ops}. | Evaluated in test_replay_routes_are_reads_plus_one_data_import; state changes may affect later calls. | routes |
| 343 | for m in ops} | Statement / continuation | Contributes for m in ops} to the surrounding expression, declaration or configuration. | Interpreted in test_replay_routes_are_reads_plus_one_data_import; effects depend on adjacent lines. | Enclosing construct |
| 344 | assert routes == {("get", "/api/replay/sessions"), ("get", "/api/replay/sessions/{session_id}"), | Assertion | Checks routes == {('get', '/api/replay/sessions'), ('get', '/api/replay/sessions/{session_id}'), ('get', '/api/replay/sessions/{session_id}/frames'), ('get'…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 345 | ("get", "/api/replay/sessions/{session_id}/frames"), ("get", "/api/replay/sessions/{session_id}/state"), | Statement / continuation | Contributes ("get", "/api/replay/sessions/{session_id}/frames"), ("get", "/api/replay/sessions/{session_id}/state"), to the surrounding expression, declaration or configuration. | Interpreted in test_replay_routes_are_reads_plus_one_data_import; effects depend on adjacent lines. | Enclosing construct |
| 346 | ("post", "/api/replay/import")} | Statement / continuation | Contributes ("post", "/api/replay/import")} to the surrounding expression, declaration or configuration. | Interpreted in test_replay_routes_are_reads_plus_one_data_import; effects depend on adjacent lines. | Enclosing construct |
| 347 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 348 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 349 | def test_payloads_are_parsed_as_strict_json_data(): | Function definition | Binds test_payloads_are_parsed_as_strict_json_data with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_payloads_are_parsed_as_strict_json_data |
| 350 | from app.replay.reader import parse_json | Python import | from app.replay.reader import parse_json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 351 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 352 | for text in ('{"a": NaN}', '{"a": Infinity}'): | Iteration | Binds text for members of ('{"a": NaN}', '{"a": Infinity}'). | Repeats the enclosed operations in test_payloads_are_parsed_as_strict_json_data. | Loop body |
| 353 | with pytest.raises(ValueError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 354 | parse_json(text) | Function or method call | Applies parse_json to text. | Runs when test_payloads_are_parsed_as_strict_json_data reaches the expression. | parse_json |
| 355 | assert parse_json(json.dumps({"code": "__import__('os')"})) == {"code": "__import__('os')"} | Assertion | Checks parse_json(json.dumps({'code': "__import__('os')"})) == {'code': "__import__('os')"}. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-ec6fc19ba8f277"></a>

#### 10.425 Booster_T2/dashboard/backend/tests/test_robot_identity.py

- Package and format — · python · test/development. 161 lines.
- Role Stage 05.02 / 05.03: source robot identity on robot-specific payloads..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/status_service.py](part_039.md#f-6af06d793df7de), [Booster_T2/dashboard/backend/app/robots/identity.py](part_039.md#f-89fd41027f1ac1).
- Referenced by No incoming static filename match.
- Definitions test_snapshot_names_its_source_robot L29, test_snapshot_change_is_additive L36, test_websocket_hello_and_snapshot_carry_robot_identity L40, test_robot_id_survives_serialization L54, test_active_robot_cannot_relabel_booster_telemetry L59, test_missing_or_unknown_producer_identity_fails L66, test_snapshot_model_requires_robot_id L81, _robot_specific L93, test_robot_specific_rest_payloads_name_booster L103, test_command_results_and_motion_records_name_their_robot L110, test_config_scopes_identity_to_the_feed_robot_only L119, test_global_payloads_stay_global L126, test_rest_identity_is_not_copied_from_the_active_robot L136, test_existing_fields_are_unchanged_besides_robot_id L143, test_identity_paths_load_no_robot_runtime_or_sdk L155, NoIdentityFeed L67, UnknownRobotFeed L70.

**Original source with line numbers**

```python
    1  """Stage 05.02 / 05.03: source robot identity on robot-specific payloads.
    2  
    3  robot_id names the robot that PRODUCED the data (the feed / catalog), never
    4  the active selection. Global payloads (health, logs, registry) stay global.
    5  """
    6  
    7  import sys
    8  
    9  import pytest
   10  from pydantic import ValidationError
   11  
   12  from app.config.settings import Settings
   13  from app.models.status import SCHEMA_VERSION, DashboardSnapshot
   14  from app.robots.identity import RobotIdentityError, source_robot_id
   15  from app.robots.booster_t2.status_service import StatusService
   16  
   17  WS = "ws://127.0.0.1:8000/ws/telemetry"
   18  
   19  # Top-level DashboardSnapshot keys before Stage 05: the change must be additive.
   20  PRE_STAGE05_SNAPSHOT_KEYS = {
   21      "schema_version", "source", "server_time", "backend", "connections", "robot", "bridge",
   22      "teleop", "robot_state", "capabilities", "health", "alerts", "limits",
   23  }
   24  
   25  
   26  # ---- 05.02 live snapshot + WebSocket -------------------------------------------------
   27  
   28  
   29  def test_snapshot_names_its_source_robot(mock_client, ros_client):
   30      for client in (mock_client, ros_client):
   31          snap = client.get("/api/status").json()
   32          assert snap["robot_id"] == "booster_t2"
   33          assert snap["schema_version"] == SCHEMA_VERSION == 2
   34  
   35  
   36  def test_snapshot_change_is_additive(ros_client):
   37      assert set(ros_client.get("/api/status").json()) == PRE_STAGE05_SNAPSHOT_KEYS | {"robot_id"}
   38  
   39  
   40  def test_websocket_hello_and_snapshot_carry_robot_identity(mock_client):
   41      with mock_client.websocket_connect(WS) as ws:
   42          hello = ws.receive_json()
   43          assert hello["type"] == "hello"
   44          assert hello["data"] == {"schema_version": 2, "source": "MOCK", "robot_id": "booster_t2"}
   45          for _ in range(5):
   46              msg = ws.receive_json()
   47              if msg["type"] == "snapshot":
   48                  assert msg["data"]["robot_id"] == "booster_t2"
   49                  break
   50          else:
   51              pytest.fail("no snapshot received")
   52  
   53  
   54  def test_robot_id_survives_serialization(ros_client):
   55      raw = ros_client.get("/api/status").text
   56      assert DashboardSnapshot.model_validate_json(raw).robot_id == "booster_t2"
   57  
   58  
   59  def test_active_robot_cannot_relabel_booster_telemetry(mismatch_client):
   60      """Active robot is Unitree R1, but the data is still Booster's: say so."""
   61      assert mismatch_client.get("/api/status").json()["robot_id"] == "booster_t2"
   62      with mismatch_client.websocket_connect(WS) as ws:
   63          assert ws.receive_json()["data"]["robot_id"] == "booster_t2"
   64  
   65  
   66  def test_missing_or_unknown_producer_identity_fails():
   67      class NoIdentityFeed:
   68          cache = None
   69  
   70      class UnknownRobotFeed:
   71          robot_id = "asimov"
   72  
   73      with pytest.raises(RobotIdentityError):
   74          source_robot_id(NoIdentityFeed())
   75      with pytest.raises(RobotIdentityError):
   76          StatusService(Settings(mock_mode=True), NoIdentityFeed())  # type: ignore[arg-type]
   77      with pytest.raises(RobotIdentityError):
   78          StatusService(Settings(mock_mode=True), UnknownRobotFeed())  # type: ignore[arg-type]
   79  
   80  
   81  def test_snapshot_model_requires_robot_id(ros_client):
   82      data = ros_client.get("/api/status").json()
   83      del data["robot_id"]
   84      with pytest.raises(ValidationError):
   85          DashboardSnapshot.model_validate(data)
   86      with pytest.raises(ValidationError):
   87          DashboardSnapshot.model_validate({**data, "robot_id": "asimov"})
   88  
   89  
   90  # ---- 05.03 REST payloads ---------------------------------------------------------------
   91  
   92  
   93  def _robot_specific(client):
   94      """Every robot-specific REST read (no commands), as returned by the API."""
   95      return {
   96          "status": client.get("/api/status").json(),
   97          "teleop_status": client.get("/api/teleop/status").json(),
   98          "motions_catalog": client.get("/api/motions/catalog").json(),
   99          "ai_state": client.get("/api/ai/state").json(),
  100      }
  101  
  102  
  103  def test_robot_specific_rest_payloads_name_booster(ros_client):
  104      for name, body in _robot_specific(ros_client).items():
  105          assert body["robot_id"] == "booster_t2", name
  106      caps = ros_client.get("/api/capabilities").json()
  107      assert caps and all(c["robot_id"] == "booster_t2" for c in caps)
  108  
  109  
  110  def test_command_results_and_motion_records_name_their_robot(ros_client):
  111      assert ros_client.post("/api/teleop/stop").json()["robot_id"] == "booster_t2"
  112      action = ros_client.get("/api/motions/catalog").json()["actions"][0]["id"]
  113      record = ros_client.post(f"/api/motions/{action}/request", json={"mode": "dry_run"}).json()
  114      assert record["robot_id"] == "booster_t2"
  115      log = ros_client.get("/api/motions/log").json()
  116      assert log and all(r["robot_id"] == "booster_t2" for r in log)
  117  
  118  
  119  def test_config_scopes_identity_to_the_feed_robot_only(ros_client):
  120      cfg = ros_client.get("/api/config").json()
  121      assert cfg["feed_robot_id"] == "booster_t2"
  122      assert "robot_id" not in cfg  # the object is mixed: no whole-object identity
  123      assert cfg["identity"]["robot_model"] == "Booster T2"
  124  
  125  
  126  def test_global_payloads_stay_global(ros_client):
  127      assert "robot_id" not in ros_client.get("/api/health").json()
  128      logs = ros_client.get("/api/logs").json()
  129      # Stage 30: the log route stays global; each entry names its own robot explicitly, or none (a global entry).
  130      assert logs and all(e["robot_id"] in (None, "booster_t2", "unitree_r1") for e in logs)
  131      assert any(e["robot_id"] is None for e in logs)
  132      for robot in ros_client.get("/api/robots").json():
  133          assert "robot_id" not in robot  # a registry entry's identity is its id
  134  
  135  
  136  def test_rest_identity_is_not_copied_from_the_active_robot(mismatch_client):
  137      for name, body in _robot_specific(mismatch_client).items():
  138          assert body["robot_id"] == "booster_t2", name
  139      assert mismatch_client.get("/api/config").json()["feed_robot_id"] == "booster_t2"
  140      assert all(c["robot_id"] == "booster_t2" for c in mismatch_client.get("/api/capabilities").json())
  141  
  142  
  143  def test_existing_fields_are_unchanged_besides_robot_id(ros_client):
  144      teleop = ros_client.get("/api/teleop/status").json()
  145      snap_teleop = ros_client.get("/api/status").json()["teleop"]
  146      assert {k: v for k, v in teleop.items() if k not in ("robot_id", "freshness")} == {
  147          k: v for k, v in snap_teleop.items() if k != "freshness"
  148      }
  149      assert set(ros_client.get("/api/ai/state").json()) == {
  150          "robot_id", "source", "subtitle_topic", "messages", "last_message_age_s",
  151          "entries", "control_available", "control_detail",
  152      }
  153  
  154  
  155  def test_identity_paths_load_no_robot_runtime_or_sdk(mismatch_client):
  156      _robot_specific(mismatch_client)
  157      mismatch_client.get("/api/capabilities")
  158      mismatch_client.get("/api/config")
  159      assert "unitree_r1.robot" not in sys.modules
  160      assert not any(m.split(".")[0] == "unitree_sdk2py" for m in sys.modules)
  161      assert not any(m.split(".")[0].startswith("booster_robotics_sdk") for m in sys.modules)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 05.02 / 05.03: source robot identity on robot-specific payloads. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | robot_id names the robot that PRODUCED the data (the feed / catalog), never | Statement / continuation | Contributes robot_id names the robot that PRODUCED the data (the feed / catalog), never to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | the active selection. Global payloads (health, logs, registry) stay global. | Statement / continuation | Contributes the active selection. Global payloads (health, logs, registry) stay global. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from pydantic import ValidationError | Python import | from pydantic import ValidationError | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from app.models.status import SCHEMA_VERSION, DashboardSnapshot | Python import | from app.models.status import SCHEMA_VERSION, DashboardSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from app.robots.identity import RobotIdentityError, source_robot_id | Python import | from app.robots.identity import RobotIdentityError, source_robot_id | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from app.robots.booster_t2.status_service import StatusService | Python import | from app.robots.booster_t2.status_service import StatusService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | WS = "ws://127.0.0.1:8000/ws/telemetry" | Assignment / annotation | Updates WS from 'ws://127.0.0.1:8000/ws/telemetry'. | Evaluated in module / file scope; state changes may affect later calls. | WS |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | # Top-level DashboardSnapshot keys before Stage 05: the change must be additive. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 20 | PRE_STAGE05_SNAPSHOT_KEYS = { | Assignment / annotation | Updates PRE_STAGE05_SNAPSHOT_KEYS from {'schema_version', 'source', 'server_time', 'backend', 'connections', 'robot', 'bridge', 'teleop', 'robot_state', 'capabilities', 'health', 'alerts', 'limits'}. | Evaluated in module / file scope; state changes may affect later calls. | PRE_STAGE05_SNAPSHOT_KEYS |
| 21 | "schema_version", "source", "server_time", "backend", "connections", "robot", "bridge", | Statement / continuation | Contributes "schema_version", "source", "server_time", "backend", "connections", "robot", "bridge", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | "teleop", "robot_state", "capabilities", "health", "alerts", "limits", | Statement / continuation | Contributes "teleop", "robot_state", "capabilities", "health", "alerts", "limits", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | # ---- 05.02 live snapshot + WebSocket ------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | def test_snapshot_names_its_source_robot(mock_client, ros_client): | Function definition | Binds test_snapshot_names_its_source_robot with arguments mock_client, ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_snapshot_names_its_source_robot |
| 30 | for client in (mock_client, ros_client): | Iteration | Binds client for members of (mock_client, ros_client). | Repeats the enclosed operations in test_snapshot_names_its_source_robot. | Loop body |
| 31 | snap = client.get("/api/status").json() | Assignment / annotation | Updates snap from client.get('/api/status').json(). | Evaluated in test_snapshot_names_its_source_robot; state changes may affect later calls. | snap |
| 32 | assert snap["robot_id"] == "booster_t2" | Assertion | Checks snap['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 33 | assert snap["schema_version"] == SCHEMA_VERSION == 2 | Assertion | Checks snap['schema_version'] == SCHEMA_VERSION == 2. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | def test_snapshot_change_is_additive(ros_client): | Function definition | Binds test_snapshot_change_is_additive with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_snapshot_change_is_additive |
| 37 | assert set(ros_client.get("/api/status").json()) == PRE_STAGE05_SNAPSHOT_KEYS \| {"robot_id"} | Assertion | Checks set(ros_client.get('/api/status').json()) == PRE_STAGE05_SNAPSHOT_KEYS \| {'robot_id'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | def test_websocket_hello_and_snapshot_carry_robot_identity(mock_client): | Function definition | Binds test_websocket_hello_and_snapshot_carry_robot_identity with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_websocket_hello_and_snapshot_carry_robot_identity |
| 41 | with mock_client.websocket_connect(WS) as ws: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 42 | hello = ws.receive_json() | Assignment / annotation | Updates hello from ws.receive_json(). | Evaluated in test_websocket_hello_and_snapshot_carry_robot_identity; state changes may affect later calls. | hello |
| 43 | assert hello["type"] == "hello" | Assertion | Checks hello['type'] == 'hello'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 44 | assert hello["data"] == {"schema_version": 2, "source": "MOCK", "robot_id": "booster_t2"} | Assertion | Checks hello['data'] == {'schema_version': 2, 'source': 'MOCK', 'robot_id': 'booster_t2'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 45 | for _ in range(5): | Iteration | Binds _ for members of range(5). | Repeats the enclosed operations in test_websocket_hello_and_snapshot_carry_robot_identity. | Loop body |
| 46 | msg = ws.receive_json() | Assignment / annotation | Updates msg from ws.receive_json(). | Evaluated in test_websocket_hello_and_snapshot_carry_robot_identity; state changes may affect later calls. | msg |
| 47 | if msg["type"] == "snapshot": | Conditional | Checks msg['type'] == 'snapshot'. | Only the matching branch executes in test_websocket_hello_and_snapshot_carry_robot_identity. | Branch body |
| 48 | assert msg["data"]["robot_id"] == "booster_t2" | Assertion | Checks msg['data']['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 49 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in test_websocket_hello_and_snapshot_carry_robot_identity; effects depend on adjacent lines. | Enclosing construct |
| 50 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in test_websocket_hello_and_snapshot_carry_robot_identity; effects depend on adjacent lines. | Enclosing construct |
| 51 | pytest.fail("no snapshot received") | Function or method call | Applies pytest.fail to 'no snapshot received'. | Runs when test_websocket_hello_and_snapshot_carry_robot_identity reaches the expression. | pytest.fail |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | def test_robot_id_survives_serialization(ros_client): | Function definition | Binds test_robot_id_survives_serialization with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_robot_id_survives_serialization |
| 55 | raw = ros_client.get("/api/status").text | Assignment / annotation | Updates raw from ros_client.get('/api/status').text. | Evaluated in test_robot_id_survives_serialization; state changes may affect later calls. | raw |
| 56 | assert DashboardSnapshot.model_validate_json(raw).robot_id == "booster_t2" | Assertion | Checks DashboardSnapshot.model_validate_json(raw).robot_id == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | def test_active_robot_cannot_relabel_booster_telemetry(mismatch_client): | Function definition | Binds test_active_robot_cannot_relabel_booster_telemetry with arguments mismatch_client . | Defines the callable during module or class initialization; body runs on invocation. | test_active_robot_cannot_relabel_booster_telemetry |
| 60 | """Active robot is Unitree R1, but the data is still Booster's: say so.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 61 | assert mismatch_client.get("/api/status").json()["robot_id"] == "booster_t2" | Assertion | Checks mismatch_client.get('/api/status').json()['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 62 | with mismatch_client.websocket_connect(WS) as ws: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 63 | assert ws.receive_json()["data"]["robot_id"] == "booster_t2" | Assertion | Checks ws.receive_json()['data']['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | def test_missing_or_unknown_producer_identity_fails(): | Function definition | Binds test_missing_or_unknown_producer_identity_fails with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_missing_or_unknown_producer_identity_fails |
| 67 | class NoIdentityFeed: | Class definition | Binds NoIdentityFeed with bases object. | Class body is evaluated when the definition is reached. | NoIdentityFeed |
| 68 | cache = None | Assignment / annotation | Updates cache from None. | Evaluated in test_missing_or_unknown_producer_identity_fails.NoIdentityFeed; state changes may affect later calls. | cache |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | class UnknownRobotFeed: | Class definition | Binds UnknownRobotFeed with bases object. | Class body is evaluated when the definition is reached. | UnknownRobotFeed |
| 71 | robot_id = "asimov" | Assignment / annotation | Updates robot_id from 'asimov'. | Evaluated in test_missing_or_unknown_producer_identity_fails.UnknownRobotFeed; state changes may affect later calls. | robot_id |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | with pytest.raises(RobotIdentityError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 74 | source_robot_id(NoIdentityFeed()) | Function or method call | Applies source_robot_id to NoIdentityFeed(). | Runs when test_missing_or_unknown_producer_identity_fails reaches the expression. | source_robot_id |
| 75 | with pytest.raises(RobotIdentityError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 76 | StatusService(Settings(mock_mode=True), NoIdentityFeed())  # type: ignore[arg-type] | Function or method call | Applies StatusService to Settings(mock_mode=True), NoIdentityFeed(). | Runs when test_missing_or_unknown_producer_identity_fails reaches the expression. | StatusService |
| 77 | with pytest.raises(RobotIdentityError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 78 | StatusService(Settings(mock_mode=True), UnknownRobotFeed())  # type: ignore[arg-type] | Function or method call | Applies StatusService to Settings(mock_mode=True), UnknownRobotFeed(). | Runs when test_missing_or_unknown_producer_identity_fails reaches the expression. | StatusService |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | def test_snapshot_model_requires_robot_id(ros_client): | Function definition | Binds test_snapshot_model_requires_robot_id with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_snapshot_model_requires_robot_id |
| 82 | data = ros_client.get("/api/status").json() | Assignment / annotation | Updates data from ros_client.get('/api/status').json(). | Evaluated in test_snapshot_model_requires_robot_id; state changes may affect later calls. | data |
| 83 | del data["robot_id"] | Statement / continuation | Contributes del data["robot_id"] to the surrounding expression, declaration or configuration. | Interpreted in test_snapshot_model_requires_robot_id; effects depend on adjacent lines. | Enclosing construct |
| 84 | with pytest.raises(ValidationError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 85 | DashboardSnapshot.model_validate(data) | Function or method call | Applies DashboardSnapshot.model_validate to data. | Runs when test_snapshot_model_requires_robot_id reaches the expression. | DashboardSnapshot.model_validate |
| 86 | with pytest.raises(ValidationError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 87 | DashboardSnapshot.model_validate({**data, "robot_id": "asimov"}) | Function or method call | Applies DashboardSnapshot.model_validate to {**data, 'robot_id': 'asimov'}. | Runs when test_snapshot_model_requires_robot_id reaches the expression. | DashboardSnapshot.model_validate |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | # ---- 05.03 REST payloads --------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | def _robot_specific(client): | Function definition | Binds _robot_specific with arguments client . | Defines the callable during module or class initialization; body runs on invocation. | _robot_specific |
| 94 | """Every robot-specific REST read (no commands), as returned by the API.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 95 | return { | Return | Exits with {'status': client.get('/api/status').json(), 'teleop_status': client.get('/api/teleop/status').json(), 'motions_catalog': client.get('/api/motio…. | Control and any result return to the caller. | Caller |
| 96 | "status": client.get("/api/status").json(), | Function or method call | Applies client.get('/api/status').json to the configured arguments. | Runs when _robot_specific reaches the expression. | client.get('/api/status').json |
| 97 | "teleop_status": client.get("/api/teleop/status").json(), | Function or method call | Applies client.get('/api/teleop/status').json to the configured arguments. | Runs when _robot_specific reaches the expression. | client.get('/api/teleop/status').json |
| 98 | "motions_catalog": client.get("/api/motions/catalog").json(), | Function or method call | Applies client.get('/api/motions/catalog').json to the configured arguments. | Runs when _robot_specific reaches the expression. | client.get('/api/motions/catalog').json |
| 99 | "ai_state": client.get("/api/ai/state").json(), | Function or method call | Applies client.get('/api/ai/state').json to the configured arguments. | Runs when _robot_specific reaches the expression. | client.get('/api/ai/state').json |
| 100 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | def test_robot_specific_rest_payloads_name_booster(ros_client): | Function definition | Binds test_robot_specific_rest_payloads_name_booster with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_robot_specific_rest_payloads_name_booster |
| 104 | for name, body in _robot_specific(ros_client).items(): | Iteration | Binds (name, body) for members of _robot_specific(ros_client).items(). | Repeats the enclosed operations in test_robot_specific_rest_payloads_name_booster. | Loop body |
| 105 | assert body["robot_id"] == "booster_t2", name | Assertion | Checks body['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 106 | caps = ros_client.get("/api/capabilities").json() | Assignment / annotation | Updates caps from ros_client.get('/api/capabilities').json(). | Evaluated in test_robot_specific_rest_payloads_name_booster; state changes may affect later calls. | caps |
| 107 | assert caps and all(c["robot_id"] == "booster_t2" for c in caps) | Assertion | Checks caps and all((c['robot_id'] == 'booster_t2' for c in caps)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | def test_command_results_and_motion_records_name_their_robot(ros_client): | Function definition | Binds test_command_results_and_motion_records_name_their_robot with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_command_results_and_motion_records_name_their_robot |
| 111 | assert ros_client.post("/api/teleop/stop").json()["robot_id"] == "booster_t2" | Assertion | Checks ros_client.post('/api/teleop/stop').json()['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 112 | action = ros_client.get("/api/motions/catalog").json()["actions"][0]["id"] | Assignment / annotation | Updates action from ros_client.get('/api/motions/catalog').json()['actions'][0]['id']. | Evaluated in test_command_results_and_motion_records_name_their_robot; state changes may affect later calls. | action |
| 113 | record = ros_client.post(f"/api/motions/{action}/request", json={"mode": "dry_run"}).json() | Assignment / annotation | Updates record from ros_client.post(f'/api/motions/{action}/request', json={'mode': 'dry_run'}).json(). | Evaluated in test_command_results_and_motion_records_name_their_robot; state changes may affect later calls. | record |
| 114 | assert record["robot_id"] == "booster_t2" | Assertion | Checks record['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 115 | log = ros_client.get("/api/motions/log").json() | Assignment / annotation | Updates log from ros_client.get('/api/motions/log').json(). | Evaluated in test_command_results_and_motion_records_name_their_robot; state changes may affect later calls. | log |
| 116 | assert log and all(r["robot_id"] == "booster_t2" for r in log) | Assertion | Checks log and all((r['robot_id'] == 'booster_t2' for r in log)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | def test_config_scopes_identity_to_the_feed_robot_only(ros_client): | Function definition | Binds test_config_scopes_identity_to_the_feed_robot_only with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_config_scopes_identity_to_the_feed_robot_only |
| 120 | cfg = ros_client.get("/api/config").json() | Assignment / annotation | Updates cfg from ros_client.get('/api/config').json(). | Evaluated in test_config_scopes_identity_to_the_feed_robot_only; state changes may affect later calls. | cfg |
| 121 | assert cfg["feed_robot_id"] == "booster_t2" | Assertion | Checks cfg['feed_robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 122 | assert "robot_id" not in cfg  # the object is mixed: no whole-object identity | Assertion | Checks 'robot_id' not in cfg. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 123 | assert cfg["identity"]["robot_model"] == "Booster T2" | Assertion | Checks cfg['identity']['robot_model'] == 'Booster T2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | def test_global_payloads_stay_global(ros_client): | Function definition | Binds test_global_payloads_stay_global with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_global_payloads_stay_global |
| 127 | assert "robot_id" not in ros_client.get("/api/health").json() | Assertion | Checks 'robot_id' not in ros_client.get('/api/health').json(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 128 | logs = ros_client.get("/api/logs").json() | Assignment / annotation | Updates logs from ros_client.get('/api/logs').json(). | Evaluated in test_global_payloads_stay_global; state changes may affect later calls. | logs |
| 129 | # Stage 30: the log route stays global; each entry names its own robot explicitly, or none (a global entry). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 130 | assert logs and all(e["robot_id"] in (None, "booster_t2", "unitree_r1") for e in logs) | Assertion | Checks logs and all((e['robot_id'] in (None, 'booster_t2', 'unitree_r1') for e in logs)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 131 | assert any(e["robot_id"] is None for e in logs) | Assertion | Checks any((e['robot_id'] is None for e in logs)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 132 | for robot in ros_client.get("/api/robots").json(): | Iteration | Binds robot for members of ros_client.get('/api/robots').json(). | Repeats the enclosed operations in test_global_payloads_stay_global. | Loop body |
| 133 | assert "robot_id" not in robot  # a registry entry's identity is its id | Assertion | Checks 'robot_id' not in robot. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | def test_rest_identity_is_not_copied_from_the_active_robot(mismatch_client): | Function definition | Binds test_rest_identity_is_not_copied_from_the_active_robot with arguments mismatch_client . | Defines the callable during module or class initialization; body runs on invocation. | test_rest_identity_is_not_copied_from_the_active_robot |
| 137 | for name, body in _robot_specific(mismatch_client).items(): | Iteration | Binds (name, body) for members of _robot_specific(mismatch_client).items(). | Repeats the enclosed operations in test_rest_identity_is_not_copied_from_the_active_robot. | Loop body |
| 138 | assert body["robot_id"] == "booster_t2", name | Assertion | Checks body['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 139 | assert mismatch_client.get("/api/config").json()["feed_robot_id"] == "booster_t2" | Assertion | Checks mismatch_client.get('/api/config').json()['feed_robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 140 | assert all(c["robot_id"] == "booster_t2" for c in mismatch_client.get("/api/capabilities").json()) | Assertion | Checks all((c['robot_id'] == 'booster_t2' for c in mismatch_client.get('/api/capabilities').json())). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | def test_existing_fields_are_unchanged_besides_robot_id(ros_client): | Function definition | Binds test_existing_fields_are_unchanged_besides_robot_id with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_existing_fields_are_unchanged_besides_robot_id |
| 144 | teleop = ros_client.get("/api/teleop/status").json() | Assignment / annotation | Updates teleop from ros_client.get('/api/teleop/status').json(). | Evaluated in test_existing_fields_are_unchanged_besides_robot_id; state changes may affect later calls. | teleop |
| 145 | snap_teleop = ros_client.get("/api/status").json()["teleop"] | Assignment / annotation | Updates snap_teleop from ros_client.get('/api/status').json()['teleop']. | Evaluated in test_existing_fields_are_unchanged_besides_robot_id; state changes may affect later calls. | snap_teleop |
| 146 | assert {k: v for k, v in teleop.items() if k not in ("robot_id", "freshness")} == { | Assertion | Checks {k: v for k, v in teleop.items() if k not in ('robot_id', 'freshness')} == {k: v for k, v in snap_teleop.items() if k != 'freshness'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 147 | k: v for k, v in snap_teleop.items() if k != "freshness" | Function or method call | Applies snap_teleop.items to the configured arguments. | Runs when test_existing_fields_are_unchanged_besides_robot_id reaches the expression. | snap_teleop.items |
| 148 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 149 | assert set(ros_client.get("/api/ai/state").json()) == { | Assertion | Checks set(ros_client.get('/api/ai/state').json()) == {'robot_id', 'source', 'subtitle_topic', 'messages', 'last_message_age_s', 'entries', 'control_availab…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 150 | "robot_id", "source", "subtitle_topic", "messages", "last_message_age_s", | Statement / continuation | Contributes "robot_id", "source", "subtitle_topic", "messages", "last_message_age_s", to the surrounding expression, declaration or configuration. | Interpreted in test_existing_fields_are_unchanged_besides_robot_id; effects depend on adjacent lines. | Enclosing construct |
| 151 | "entries", "control_available", "control_detail", | Statement / continuation | Contributes "entries", "control_available", "control_detail", to the surrounding expression, declaration or configuration. | Interpreted in test_existing_fields_are_unchanged_besides_robot_id; effects depend on adjacent lines. | Enclosing construct |
| 152 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | def test_identity_paths_load_no_robot_runtime_or_sdk(mismatch_client): | Function definition | Binds test_identity_paths_load_no_robot_runtime_or_sdk with arguments mismatch_client . | Defines the callable during module or class initialization; body runs on invocation. | test_identity_paths_load_no_robot_runtime_or_sdk |
| 156 | _robot_specific(mismatch_client) | Function or method call | Applies _robot_specific to mismatch_client. | Runs when test_identity_paths_load_no_robot_runtime_or_sdk reaches the expression. | _robot_specific |
| 157 | mismatch_client.get("/api/capabilities") | Function or method call | Applies mismatch_client.get to '/api/capabilities'. | Runs when test_identity_paths_load_no_robot_runtime_or_sdk reaches the expression. | mismatch_client.get |
| 158 | mismatch_client.get("/api/config") | Function or method call | Applies mismatch_client.get to '/api/config'. | Runs when test_identity_paths_load_no_robot_runtime_or_sdk reaches the expression. | mismatch_client.get |
| 159 | assert "unitree_r1.robot" not in sys.modules | Assertion | Checks 'unitree_r1.robot' not in sys.modules. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 160 | assert not any(m.split(".")[0] == "unitree_sdk2py" for m in sys.modules) | Assertion | Checks not any((m.split('.')[0] == 'unitree_sdk2py' for m in sys.modules)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 161 | assert not any(m.split(".")[0].startswith("booster_robotics_sdk") for m in sys.modules) | Assertion | Checks not any((m.split('.')[0].startswith('booster_robotics_sdk') for m in sys.modules)). | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-969482375dd55e"></a>

#### 10.426 Booster_T2/dashboard/backend/tests/test_robot_selection.py

- Package and format — · python · test/development. 66 lines.
- Role Stage 04 robot selection: the selector's API contract and runtime boundary..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90).
- Referenced by No incoming static filename match.
- Definitions _by_id L18, test_list_exposes_selectability_from_the_registry_rule L22, test_selecting_booster_persists_across_requests L33, test_rejected_selection_keeps_the_previous_active_robot L41, test_selector_api_never_loads_a_robot_runtime_or_sdk L54.

**Original source with line numbers**

```python
    1  """Stage 04 robot selection: the selector's API contract and runtime boundary.
    2  
    3  Selecting or listing robots is metadata only. It must never load the Unitree
    4  runtime or a vendor SDK (Stage 01 gap G1 stays open until Stage 09).
    5  """
    6  
    7  import sys
    8  
    9  from fastapi.testclient import TestClient
   10  
   11  from app.config.settings import Settings
   12  from app.main import create_app
   13  from app.robots.booster_t2 import BoosterT2Adapter
   14  from app.robots.registry import RobotRegistry
   15  from tests.conftest import LOCAL, robot_variant
   16  
   17  
   18  def _by_id(client):
   19      return {robot["id"]: robot for robot in client.get("/api/robots").json()}
   20  
   21  
   22  def test_list_exposes_selectability_from_the_registry_rule(mock_client):
   23      robots = _by_id(mock_client)
   24  
   25      assert robots["booster_t2"]["selectable"] is True
   26      assert robots["booster_t2"]["integration_state"] == "active"
   27      assert robots["unitree_r1"]["selectable"] is True  # Stage 19: selectable for its motions path
   28      assert robots["unitree_r1"]["integration_state"] == "available"
   29      for robot in robots.values():
   30          assert {"name", "manufacturer", "model", "capabilities"} <= robot.keys()
   31  
   32  
   33  def test_selecting_booster_persists_across_requests(mock_client):
   34      response = mock_client.post("/api/robots/active/booster_t2")
   35  
   36      assert response.status_code == 200
   37      assert response.json()["robot"]["id"] == "booster_t2"
   38      assert mock_client.get("/api/robots/active").json()["robot"]["id"] == "booster_t2"
   39  
   40  
   41  def test_rejected_selection_keeps_the_previous_active_robot():
   42      """An integration-pending robot (test-only variant) cannot become active."""
   43      registry = RobotRegistry([BoosterT2Adapter(), robot_variant("unitree_r1", integration_state="integration_pending")])
   44      app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False, registry=registry)
   45      with TestClient(app, **LOCAL) as client:
   46          before = client.get("/api/robots/active").json()["robot"]["id"]
   47          response = client.post("/api/robots/active/unitree_r1")
   48          assert response.status_code == 409
   49          assert response.json()["detail"]["code"] == "ROBOT_INTEGRATION_PENDING"
   50          assert "integration_pending" in response.json()["detail"]["message"]
   51          assert client.get("/api/robots/active").json()["robot"]["id"] == before
   52  
   53  
   54  def test_selector_api_never_loads_a_robot_runtime_or_sdk(mock_client):
   55      mock_client.get("/api/robots")
   56      mock_client.get("/api/robots/active")
   57      mock_client.post("/api/robots/active/unitree_r1")
   58      mock_client.post("/api/robots/active/booster_t2")
   59  
   60      # The registry the app actually uses (one per app since Stage 07).
   61      unitree = mock_client.app.state.services.registry.adapter("unitree_r1")
   62      assert unitree.runtime_loaded is False
   63      assert unitree.command_execution_enabled is False
   64      assert "unitree_r1.robot" not in sys.modules
   65      assert not any(name.split(".")[0] == "unitree_sdk2py" for name in sys.modules)
   66      assert not any(name.split(".")[0].startswith("booster_robotics_sdk") for name in sys.modules)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 04 robot selection: the selector's API contract and runtime boundary. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Selecting or listing robots is metadata only. It must never load the Unitree | Statement / continuation | Contributes Selecting or listing robots is metadata only. It must never load the Unitree to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | runtime or a vendor SDK (Stage 01 gap G1 stays open until Stage 09). | Statement / continuation | Contributes runtime or a vendor SDK (Stage 01 gap G1 stays open until Stage 09). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from tests.conftest import LOCAL, robot_variant | Python import | from tests.conftest import LOCAL, robot_variant | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | def _by_id(client): | Function definition | Binds _by_id with arguments client . | Defines the callable during module or class initialization; body runs on invocation. | _by_id |
| 19 | return {robot["id"]: robot for robot in client.get("/api/robots").json()} | Return | Exits with {robot['id']: robot for robot in client.get('/api/robots').json()}. | Control and any result return to the caller. | Caller |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | def test_list_exposes_selectability_from_the_registry_rule(mock_client): | Function definition | Binds test_list_exposes_selectability_from_the_registry_rule with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_list_exposes_selectability_from_the_registry_rule |
| 23 | robots = _by_id(mock_client) | Assignment / annotation | Updates robots from _by_id(mock_client). | Evaluated in test_list_exposes_selectability_from_the_registry_rule; state changes may affect later calls. | robots |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | assert robots["booster_t2"]["selectable"] is True | Assertion | Checks robots['booster_t2']['selectable'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 26 | assert robots["booster_t2"]["integration_state"] == "active" | Assertion | Checks robots['booster_t2']['integration_state'] == 'active'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 27 | assert robots["unitree_r1"]["selectable"] is True  # Stage 19: selectable for its motions path | Assertion | Checks robots['unitree_r1']['selectable'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 28 | assert robots["unitree_r1"]["integration_state"] == "available" | Assertion | Checks robots['unitree_r1']['integration_state'] == 'available'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 29 | for robot in robots.values(): | Iteration | Binds robot for members of robots.values(). | Repeats the enclosed operations in test_list_exposes_selectability_from_the_registry_rule. | Loop body |
| 30 | assert {"name", "manufacturer", "model", "capabilities"} &lt;= robot.keys() | Assertion | Checks {'name', 'manufacturer', 'model', 'capabilities'} &lt;= robot.keys(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | def test_selecting_booster_persists_across_requests(mock_client): | Function definition | Binds test_selecting_booster_persists_across_requests with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_selecting_booster_persists_across_requests |
| 34 | response = mock_client.post("/api/robots/active/booster_t2") | Assignment / annotation | Updates response from mock_client.post('/api/robots/active/booster_t2'). | Evaluated in test_selecting_booster_persists_across_requests; state changes may affect later calls. | response |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | assert response.status_code == 200 | Assertion | Checks response.status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 37 | assert response.json()["robot"]["id"] == "booster_t2" | Assertion | Checks response.json()['robot']['id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 38 | assert mock_client.get("/api/robots/active").json()["robot"]["id"] == "booster_t2" | Assertion | Checks mock_client.get('/api/robots/active').json()['robot']['id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | def test_rejected_selection_keeps_the_previous_active_robot(): | Function definition | Binds test_rejected_selection_keeps_the_previous_active_robot with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_rejected_selection_keeps_the_previous_active_robot |
| 42 | """An integration-pending robot (test-only variant) cannot become active.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 43 | registry = RobotRegistry([BoosterT2Adapter(), robot_variant("unitree_r1", integration_state="integration_pending")]) | Assignment / annotation | Updates registry from RobotRegistry([BoosterT2Adapter(), robot_variant('unitree_r1', integration_state='integration_pending')]). | Evaluated in test_rejected_selection_keeps_the_previous_active_robot; state changes may affect later calls. | registry |
| 44 | app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False, registry=registry) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=True, mock_scenario='idle'), run_background=False, registry=registry). | Evaluated in test_rejected_selection_keeps_the_previous_active_robot; state changes may affect later calls. | app |
| 45 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 46 | before = client.get("/api/robots/active").json()["robot"]["id"] | Assignment / annotation | Updates before from client.get('/api/robots/active').json()['robot']['id']. | Evaluated in test_rejected_selection_keeps_the_previous_active_robot; state changes may affect later calls. | before |
| 47 | response = client.post("/api/robots/active/unitree_r1") | Assignment / annotation | Updates response from client.post('/api/robots/active/unitree_r1'). | Evaluated in test_rejected_selection_keeps_the_previous_active_robot; state changes may affect later calls. | response |
| 48 | assert response.status_code == 409 | Assertion | Checks response.status_code == 409. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 49 | assert response.json()["detail"]["code"] == "ROBOT_INTEGRATION_PENDING" | Assertion | Checks response.json()['detail']['code'] == 'ROBOT_INTEGRATION_PENDING'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 50 | assert "integration_pending" in response.json()["detail"]["message"] | Assertion | Checks 'integration_pending' in response.json()['detail']['message']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 51 | assert client.get("/api/robots/active").json()["robot"]["id"] == before | Assertion | Checks client.get('/api/robots/active').json()['robot']['id'] == before. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | def test_selector_api_never_loads_a_robot_runtime_or_sdk(mock_client): | Function definition | Binds test_selector_api_never_loads_a_robot_runtime_or_sdk with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_selector_api_never_loads_a_robot_runtime_or_sdk |
| 55 | mock_client.get("/api/robots") | Function or method call | Applies mock_client.get to '/api/robots'. | Runs when test_selector_api_never_loads_a_robot_runtime_or_sdk reaches the expression. | mock_client.get |
| 56 | mock_client.get("/api/robots/active") | Function or method call | Applies mock_client.get to '/api/robots/active'. | Runs when test_selector_api_never_loads_a_robot_runtime_or_sdk reaches the expression. | mock_client.get |
| 57 | mock_client.post("/api/robots/active/unitree_r1") | Function or method call | Applies mock_client.post to '/api/robots/active/unitree_r1'. | Runs when test_selector_api_never_loads_a_robot_runtime_or_sdk reaches the expression. | mock_client.post |
| 58 | mock_client.post("/api/robots/active/booster_t2") | Function or method call | Applies mock_client.post to '/api/robots/active/booster_t2'. | Runs when test_selector_api_never_loads_a_robot_runtime_or_sdk reaches the expression. | mock_client.post |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | # The registry the app actually uses (one per app since Stage 07). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 61 | unitree = mock_client.app.state.services.registry.adapter("unitree_r1") | Assignment / annotation | Updates unitree from mock_client.app.state.services.registry.adapter('unitree_r1'). | Evaluated in test_selector_api_never_loads_a_robot_runtime_or_sdk; state changes may affect later calls. | unitree |
| 62 | assert unitree.runtime_loaded is False | Assertion | Checks unitree.runtime_loaded is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 63 | assert unitree.command_execution_enabled is False | Assertion | Checks unitree.command_execution_enabled is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 64 | assert "unitree_r1.robot" not in sys.modules | Assertion | Checks 'unitree_r1.robot' not in sys.modules. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 65 | assert not any(name.split(".")[0] == "unitree_sdk2py" for name in sys.modules) | Assertion | Checks not any((name.split('.')[0] == 'unitree_sdk2py' for name in sys.modules)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 66 | assert not any(name.split(".")[0].startswith("booster_robotics_sdk") for name in sys.modules) | Assertion | Checks not any((name.split('.')[0].startswith('booster_robotics_sdk') for name in sys.modules)). | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-a81d82669c311d"></a>

#### 10.427 Booster_T2/dashboard/backend/tests/test_robot_state.py

- Package and format — · python · test/development. 247 lines.
- Role Robot topic conversion, translation and status derivation..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/robot_translator.py](part_038.md#f-99938a1af5ec02), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/robot_msg_convert.py](part_039.md#f-bf56eb6f27e318), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/robot_state_bridge.py](part_039.md#f-e8f80e038c4c94), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/topic_cache.py](part_039.md#f-b98826b593a825), [Booster_T2/dashboard/backend/app/robots/booster_t2/status_service.py](part_039.md#f-6af06d793df7de), [Booster_T2/dashboard/backend/app/robots/booster_t2/translator.py](part_039.md#f-d55417454dfab9).
- Referenced by [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/test_health_status.py](part_046.md#f-90f1d07026abeb), [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60), [Booster_T2/dashboard/backend/tests/test_navigation.py](part_047.md#f-8dc92f328d5e2c), [Booster_T2/dashboard/backend/tests/test_safety.py](#f-974134d5c580eb), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575), [Booster_T2/dashboard/backend/tests/test_sensors_complete.py](part_049.md#f-35c243341a7fc0).
- Definitions motor L22, low_state L26, test_low_state_summary L38, test_low_state_per_joint_values L44, test_joint_names_only_for_the_sdk_t2_layout L49, test_low_state_falls_back_to_parallel_motors L63, test_robot_states_and_fall_down L67, test_throttle_counts_all_but_emits_at_period L74, test_throttle_survives_bad_message L83, put L92, full_cache L99, tr L108, test_no_robot_data_is_disconnected_not_guessed L112, test_fresh_robot_data_is_connected_with_names L119, test_only_low_state_is_degraded L128, test_degraded_detail_names_the_live_topic L134, test_stale_robot_data_is_disconnected L147, test_fall_down_is_event_topic_never_stale L153, test_unknown_enum_codes_are_reported_not_guessed L159, test_malformed_topic_reports_error L163, test_feed_error_and_mock_pass_through L170, bridge_teleop L181, test_fallen_robot_raises_error L188, test_connected_robot_health L198, test_disconnected_robot_health_and_alert L209, test_api_ros_mode_with_robot_data L223, test_api_mock_robot_state_is_mock L239, joints L50.

**Original source with line numbers**

```python
    1  """Robot topic conversion, translation and status derivation."""
    2  
    3  import json
    4  import time
    5  from types import SimpleNamespace as NS
    6  
    7  import pytest
    8  
    9  from app.config.settings import Settings
   10  from app.models.status import DataSource, Link, LinkState, Severity, SubsystemState
   11  from app.robots.booster_t2.ros import robot_msg_convert as conv
   12  from app.robots.booster_t2.ros.robot_state_bridge import _Throttle
   13  from app.robots.booster_t2.ros.topic_cache import CachedMessage, TopicCache
   14  from app.robots.booster_t2.robot_translator import translate_robot_state
   15  from app.robots.booster_t2.status_service import derive_alerts, derive_health
   16  
   17  SETTINGS = Settings(mock_mode=False)
   18  T = SETTINGS.robot_topics
   19  WAITING = Link(state=LinkState.UNKNOWN, detail="Waiting for robot topics")
   20  
   21  
   22  def motor(temp, lost=0):
   23      return NS(mode=0, q=0.0, dq=0.0, ddq=0.0, tau_est=0.0, temperature=temp, lost=lost, reserve=[0, 0])
   24  
   25  
   26  def low_state(temps=(40, 45, 41), serial=True):
   27      motors = [motor(t, 1) for t in temps]
   28      return NS(
   29          imu_state=NS(rpy=[0.1, -0.2, float("nan")], gyro=[0, 0, 0], acc=[0, 0, 9.8]),
   30          motor_state_serial=motors if serial else [],
   31          motor_state_parallel=[] if serial else motors,
   32      )
   33  
   34  
   35  # -- converters ------------------------------------------------------------
   36  
   37  
   38  def test_low_state_summary():
   39      d = conv.low_state_to_dict(low_state())
   40      assert d["motors"] == {"count": 3, "max_temp_c": 45, "mean_temp_c": 42.0, "hottest_index": 1, "lost_total": 3}
   41      assert d["imu"]["rpy"] == [0.1, -0.2, None]  # NaN never passes through
   42  
   43  
   44  def test_low_state_per_joint_values():
   45      d = conv.low_state_to_dict(low_state())
   46      assert d["joints"][1] == {"q": 0.0, "dq": 0.0, "tau": 0.0, "temp": 45, "lost": 1}
   47  
   48  
   49  def test_joint_names_only_for_the_sdk_t2_layout():
   50      def joints(n):
   51          cache = TopicCache()
   52          put(cache, T.low_state, conv.low_state_to_dict(low_state(temps=[40] * n)))
   53          st = translate_robot_state(cache, SETTINGS, WAITING, DataSource.ROS, time.monotonic())
   54          return st.joints, st.joint_layout
   55  
   56      named, layout = joints(29)
   57      assert [j.name for j in named[:3]] == ["head_yaw", "head_pitch", "left_shoulder_pitch"]
   58      assert layout is not None
   59      unnamed, layout = joints(31)  # unknown layout: never guess names
   60      assert len(unnamed) == 31 and all(j.name is None for j in unnamed) and layout is None
   61  
   62  
   63  def test_low_state_falls_back_to_parallel_motors():
   64      assert conv.low_state_to_dict(low_state(serial=False))["motors"]["count"] == 3
   65  
   66  
   67  def test_robot_states_and_fall_down():
   68      rs = conv.robot_states_to_dict(NS(current_mode=2, current_body_control=3, current_actions=[2]))
   69      assert rs == {"current_mode": 2, "current_body_control": 3, "current_actions": [2]}
   70      fd = conv.fall_down_to_dict(NS(fall_down_state=2, is_recovery_available=True))
   71      assert fd == {"fall_down_state": 2, "is_recovery_available": True}
   72  
   73  
   74  def test_throttle_counts_all_but_emits_at_period():
   75      cache = TopicCache()
   76      th = _Throttle("/low_state", cache, lambda m: {"v": m}, period_s=10.0)
   77      for i in range(100):
   78          th(i)
   79      assert cache.get("/low_state").count == 1
   80      assert th.window_count == 100 or th.rate_hz is not None
   81  
   82  
   83  def test_throttle_survives_bad_message():
   84      cache = TopicCache()
   85      _Throttle("/x", cache, lambda m: 1 / 0, 0.0)(None)
   86      assert "conversion failed" in json.loads(cache.get("/x").raw)["error"]
   87  
   88  
   89  # -- translator ------------------------------------------------------------
   90  
   91  
   92  def put(cache, topic, data, age_s=0.0):
   93      now = time.monotonic()
   94      cache._entries[topic] = CachedMessage(
   95          raw=json.dumps(data), received_mono=now - age_s, received_wall_ms=1.0, count=1, rate_hz=None
   96      )
   97  
   98  
   99  def full_cache(age_s=0.0, mode=2, fall=0):
  100      c = TopicCache()
  101      put(c, T.low_state, {**conv.low_state_to_dict(low_state()), "rx_rate_hz": 500.0}, age_s)
  102      put(c, T.robot_states, {"current_mode": mode, "current_body_control": 3, "current_actions": [1]}, age_s)
  103      put(c, T.odometer, {"x": 1.0, "y": 2.0, "theta": 0.5}, age_s)
  104      put(c, T.fall_down, {"fall_down_state": fall, "is_recovery_available": False}, age_s)
  105      return c
  106  
  107  
  108  def tr(cache, link=WAITING, source=DataSource.ROS):
  109      return translate_robot_state(cache, SETTINGS, link, source, time.monotonic())
  110  
  111  
  112  def test_no_robot_data_is_disconnected_not_guessed():
  113      state = tr(TopicCache())
  114      assert state.link.state == LinkState.DISCONNECTED
  115      assert "No data on /low_state" in state.link.detail
  116      assert state.mode is None and state.imu is None and state.fall_state is None
  117  
  118  
  119  def test_fresh_robot_data_is_connected_with_names():
  120      state = tr(full_cache())
  121      assert state.link.state == LinkState.CONNECTED
  122      assert "500 Hz" in state.link.detail
  123      assert (state.mode, state.body_control, state.actions) == ("WALKING", "HUMANLIKE_GAIT", ["HAND_SHAKE"])
  124      assert state.fall_state == "IS_READY"
  125      assert state.motors.max_temp_c == 45 and state.odometry.theta == 0.5
  126  
  127  
  128  def test_only_low_state_is_degraded():
  129      c = TopicCache()
  130      put(c, T.low_state, conv.low_state_to_dict(low_state()))
  131      assert tr(c).link.state == LinkState.DEGRADED
  132  
  133  
  134  def test_degraded_detail_names_the_live_topic():
  135      c = full_cache()
  136      c._entries[T.low_state] = c._entries[T.low_state].__class__(
  137          raw=c._entries[T.low_state].raw, received_mono=time.monotonic() - 5, received_wall_ms=1, count=1, rate_hz=None
  138      )
  139      state = tr(c)
  140      assert state.link.state == LinkState.DEGRADED
  141      assert state.link.detail.startswith("Receiving /robot_states")
  142      assert "no fresh /low_state" in state.link.detail
  143      low = next(t for t in state.topics if t.key == "low_state")
  144      assert low.rate_hz is None  # stale topic shows no rate
  145  
  146  
  147  def test_stale_robot_data_is_disconnected():
  148      state = tr(full_cache(age_s=5.0))
  149      assert state.link.state == LinkState.DISCONNECTED
  150      assert "stopped" in state.link.detail
  151  
  152  
  153  def test_fall_down_is_event_topic_never_stale():
  154      state = tr(full_cache(age_s=30.0))
  155      fall = next(t for t in state.topics if t.key == "fall_down")
  156      assert fall.freshness.stale is False and fall.freshness.age_ms >= 30_000
  157  
  158  
  159  def test_unknown_enum_codes_are_reported_not_guessed():
  160      assert tr(full_cache(mode=9)).mode == "UNKNOWN(9)"
  161  
  162  
  163  def test_malformed_topic_reports_error():
  164      c = full_cache()
  165      c._entries[T.odometer] = CachedMessage(raw="{bad", received_mono=time.monotonic(), received_wall_ms=1, count=1, rate_hz=None)
  166      odo = next(t for t in tr(c).topics if t.key == "odometer")
  167      assert odo.error and "invalid JSON" in odo.error
  168  
  169  
  170  def test_feed_error_and_mock_pass_through():
  171      err = Link(state=LinkState.ERROR, detail="booster_interface not available")
  172      assert tr(full_cache(), link=err).link.state == LinkState.ERROR
  173      mock = Link(state=LinkState.MOCK, detail="sim")
  174      assert tr(full_cache(), link=mock, source=DataSource.MOCK).link.state == LinkState.MOCK
  175  
  176  
  177  # -- derived health / alerts -----------------------------------------------
  178  
  179  
  180  @pytest.fixture
  181  def bridge_teleop():
  182      from app.robots.booster_t2.translator import translate_bridge_status, translate_teleop_status
  183  
  184      now = time.monotonic()
  185      return translate_bridge_status(None, 2000, now), translate_teleop_status(None, 1000, now)
  186  
  187  
  188  def test_fallen_robot_raises_error(bridge_teleop):
  189      bridge, teleop = bridge_teleop
  190      robot = tr(full_cache(fall=2))
  191      ros = Link(state=LinkState.CONNECTED, detail="")
  192      alerts = derive_alerts(DataSource.ROS, ros, bridge, teleop, robot)
  193      assert any(a.severity == Severity.ERROR and "HAS_FALLEN" in a.message for a in alerts)
  194      health = {h.key: h for h in derive_health(DataSource.ROS, ros, robot.link, bridge, teleop, robot)}
  195      assert health["robot"].state == SubsystemState.ERROR
  196  
  197  
  198  def test_connected_robot_health(bridge_teleop):
  199      bridge, teleop = bridge_teleop
  200      robot = tr(full_cache())
  201      ros = Link(state=LinkState.CONNECTED, detail="")
  202      health = {h.key: h for h in derive_health(DataSource.ROS, ros, robot.link, bridge, teleop, robot)}
  203      assert health["robot"].state == SubsystemState.OK
  204      assert health["network"].state == SubsystemState.OK
  205      assert health["sensors"].state == SubsystemState.OK
  206      assert "3 joints" in health["sensors"].detail
  207  
  208  
  209  def test_disconnected_robot_health_and_alert(bridge_teleop):
  210      bridge, teleop = bridge_teleop
  211      robot = tr(TopicCache())
  212      ros = Link(state=LinkState.CONNECTED, detail="")
  213      health = {h.key: h for h in derive_health(DataSource.ROS, ros, robot.link, bridge, teleop, robot)}
  214      assert health["robot"].state == SubsystemState.OFFLINE
  215      assert health["network"].state == SubsystemState.OFFLINE
  216      alerts = derive_alerts(DataSource.ROS, ros, bridge, teleop, robot)
  217      assert any(a.subsystem == "robot" and a.severity == Severity.WARN for a in alerts)
  218  
  219  
  220  # -- API -------------------------------------------------------------------
  221  
  222  
  223  def test_api_ros_mode_with_robot_data(ros_client, ros_feed):
  224      for topic, data in (
  225          (T.low_state, {**conv.low_state_to_dict(low_state()), "rx_rate_hz": 480.0}),
  226          (T.robot_states, {"current_mode": 1, "current_body_control": 2, "current_actions": []}),
  227          (T.odometer, {"x": 0.0, "y": 0.0, "theta": 0.0}),
  228          (T.fall_down, {"fall_down_state": 0, "is_recovery_available": False}),
  229      ):
  230          ros_feed.cache.put(topic, json.dumps(data))
  231      snap = ros_client.get("/api/status").json()
  232      assert snap["connections"]["ros_robot"]["state"] == "CONNECTED"
  233      assert snap["robot"]["sdk"] == "OK"
  234      assert snap["robot"]["robot_mode"] == "PREPARE"
  235      assert snap["robot_state"]["motors"]["count"] == 3
  236      assert snap["robot_state"]["imu"]["yaw"] is None
  237  
  238  
  239  def test_api_mock_robot_state_is_mock(mock_client):
  240      snap = mock_client.get("/api/status").json()
  241      assert snap["robot_state"]["link"]["state"] == "MOCK"
  242      assert snap["robot_state"]["mode"] == "PREPARE"
  243      assert snap["robot_state"]["motors"]["count"] == 29
  244      joints = snap["robot_state"]["joints"]
  245      assert len(joints) == 29 and joints[0]["name"] == "head_yaw" and joints[28]["name"] == "crank_down_right"
  246      assert snap["robot_state"]["joint_layout"].startswith("T2")
  247      assert snap["robot_state"]["odometry"] == {"x": 0.0, "y": 0.0, "theta": 0.0}
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot topic conversion, translation and status derivation.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from types import SimpleNamespace as NS | Python import | from types import SimpleNamespace as NS | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from app.models.status import DataSource, Link, LinkState, Severity, SubsystemState | Python import | from app.models.status import DataSource, Link, LinkState, Severity, SubsystemState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from app.robots.booster_t2.ros import robot_msg_convert as conv | Python import | from app.robots.booster_t2.ros import robot_msg_convert as conv | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from app.robots.booster_t2.ros.robot_state_bridge import _Throttle | Python import | from app.robots.booster_t2.ros.robot_state_bridge import _Throttle | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from app.robots.booster_t2.ros.topic_cache import CachedMessage, TopicCache | Python import | from app.robots.booster_t2.ros.topic_cache import CachedMessage, TopicCache | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from app.robots.booster_t2.robot_translator import translate_robot_state | Python import | from app.robots.booster_t2.robot_translator import translate_robot_state | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from app.robots.booster_t2.status_service import derive_alerts, derive_health | Python import | from app.robots.booster_t2.status_service import derive_alerts, derive_health | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | SETTINGS = Settings(mock_mode=False) | Assignment / annotation | Updates SETTINGS from Settings(mock_mode=False). | Evaluated in module / file scope; state changes may affect later calls. | SETTINGS |
| 18 | T = SETTINGS.robot_topics | Assignment / annotation | Updates T from SETTINGS.robot_topics. | Evaluated in module / file scope; state changes may affect later calls. | T |
| 19 | WAITING = Link(state=LinkState.UNKNOWN, detail="Waiting for robot topics") | Assignment / annotation | Updates WAITING from Link(state=LinkState.UNKNOWN, detail='Waiting for robot topics'). | Evaluated in module / file scope; state changes may affect later calls. | WAITING |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | def motor(temp, lost=0): | Function definition | Binds motor with arguments temp, lost=0 . | Defines the callable during module or class initialization; body runs on invocation. | motor |
| 23 | return NS(mode=0, q=0.0, dq=0.0, ddq=0.0, tau_est=0.0, temperature=temp, lost=lost, reserve=[0, 0]) | Return | Exits with NS(mode=0, q=0.0, dq=0.0, ddq=0.0, tau_est=0.0, temperature=temp, lost=lost, reserve=[0, 0]). | Control and any result return to the caller. | Caller |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | def low_state(temps=(40, 45, 41), serial=True): | Function definition | Binds low_state with arguments temps=(40, 45, 41), serial=True . | Defines the callable during module or class initialization; body runs on invocation. | low_state |
| 27 | motors = [motor(t, 1) for t in temps] | Assignment / annotation | Updates motors from [motor(t, 1) for t in temps]. | Evaluated in low_state; state changes may affect later calls. | motors |
| 28 | return NS( | Return | Exits with NS(imu_state=NS(rpy=[0.1, -0.2, float('nan')], gyro=[0, 0, 0], acc=[0, 0, 9.8]), motor_state_serial=motors if serial else [], motor_state_parall…. | Control and any result return to the caller. | Caller |
| 29 | imu_state=NS(rpy=[0.1, -0.2, float("nan")], gyro=[0, 0, 0], acc=[0, 0, 9.8]), | Function or method call | Applies NS to the configured arguments. | Runs when low_state reaches the expression. | NS |
| 30 | motor_state_serial=motors if serial else [], | Statement / continuation | Contributes motor_state_serial=motors if serial else [], to the surrounding expression, declaration or configuration. | Interpreted in low_state; effects depend on adjacent lines. | Enclosing construct |
| 31 | motor_state_parallel=[] if serial else motors, | Statement / continuation | Contributes motor_state_parallel=[] if serial else motors, to the surrounding expression, declaration or configuration. | Interpreted in low_state; effects depend on adjacent lines. | Enclosing construct |
| 32 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | # -- converters ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | def test_low_state_summary(): | Function definition | Binds test_low_state_summary with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_low_state_summary |
| 39 | d = conv.low_state_to_dict(low_state()) | Assignment / annotation | Updates d from conv.low_state_to_dict(low_state()). | Evaluated in test_low_state_summary; state changes may affect later calls. | d |
| 40 | assert d["motors"] == {"count": 3, "max_temp_c": 45, "mean_temp_c": 42.0, "hottest_index": 1, "lost_total": 3} | Assertion | Checks d['motors'] == {'count': 3, 'max_temp_c': 45, 'mean_temp_c': 42.0, 'hottest_index': 1, 'lost_total': 3}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 41 | assert d["imu"]["rpy"] == [0.1, -0.2, None]  # NaN never passes through | Assertion | Checks d['imu']['rpy'] == [0.1, -0.2, None]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | def test_low_state_per_joint_values(): | Function definition | Binds test_low_state_per_joint_values with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_low_state_per_joint_values |
| 45 | d = conv.low_state_to_dict(low_state()) | Assignment / annotation | Updates d from conv.low_state_to_dict(low_state()). | Evaluated in test_low_state_per_joint_values; state changes may affect later calls. | d |
| 46 | assert d["joints"][1] == {"q": 0.0, "dq": 0.0, "tau": 0.0, "temp": 45, "lost": 1} | Assertion | Checks d['joints'][1] == {'q': 0.0, 'dq': 0.0, 'tau': 0.0, 'temp': 45, 'lost': 1}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | def test_joint_names_only_for_the_sdk_t2_layout(): | Function definition | Binds test_joint_names_only_for_the_sdk_t2_layout with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_joint_names_only_for_the_sdk_t2_layout |
| 50 | def joints(n): | Function definition | Binds joints with arguments n . | Defines the callable during module or class initialization; body runs on invocation. | joints |
| 51 | cache = TopicCache() | Assignment / annotation | Updates cache from TopicCache(). | Evaluated in test_joint_names_only_for_the_sdk_t2_layout.joints; state changes may affect later calls. | cache |
| 52 | put(cache, T.low_state, conv.low_state_to_dict(low_state(temps=[40] * n))) | Function or method call | Applies put to cache, T.low_state, conv.low_state_to_dict(low_state(temps=[40] * n)). | Runs when test_joint_names_only_for_the_sdk_t2_layout.joints reaches the expression. | put |
| 53 | st = translate_robot_state(cache, SETTINGS, WAITING, DataSource.ROS, time.monotonic()) | Assignment / annotation | Updates st from translate_robot_state(cache, SETTINGS, WAITING, DataSource.ROS, time.monotonic()). | Evaluated in test_joint_names_only_for_the_sdk_t2_layout.joints; state changes may affect later calls. | st |
| 54 | return st.joints, st.joint_layout | Return | Exits with (st.joints, st.joint_layout). | Control and any result return to the caller. | Caller |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | named, layout = joints(29) | Assignment / annotation | Updates (named, layout) from joints(29). | Evaluated in test_joint_names_only_for_the_sdk_t2_layout; state changes may affect later calls. | (named, layout) |
| 57 | assert [j.name for j in named[:3]] == ["head_yaw", "head_pitch", "left_shoulder_pitch"] | Assertion | Checks [j.name for j in named[:3]] == ['head_yaw', 'head_pitch', 'left_shoulder_pitch']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 58 | assert layout is not None | Assertion | Checks layout is not None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 59 | unnamed, layout = joints(31)  # unknown layout: never guess names | Assignment / annotation | Updates (unnamed, layout) from joints(31). | Evaluated in test_joint_names_only_for_the_sdk_t2_layout; state changes may affect later calls. | (unnamed, layout) |
| 60 | assert len(unnamed) == 31 and all(j.name is None for j in unnamed) and layout is None | Assertion | Checks len(unnamed) == 31 and all((j.name is None for j in unnamed)) and (layout is None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | def test_low_state_falls_back_to_parallel_motors(): | Function definition | Binds test_low_state_falls_back_to_parallel_motors with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_low_state_falls_back_to_parallel_motors |
| 64 | assert conv.low_state_to_dict(low_state(serial=False))["motors"]["count"] == 3 | Assertion | Checks conv.low_state_to_dict(low_state(serial=False))['motors']['count'] == 3. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | def test_robot_states_and_fall_down(): | Function definition | Binds test_robot_states_and_fall_down with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_robot_states_and_fall_down |
| 68 | rs = conv.robot_states_to_dict(NS(current_mode=2, current_body_control=3, current_actions=[2])) | Assignment / annotation | Updates rs from conv.robot_states_to_dict(NS(current_mode=2, current_body_control=3, current_actions=[2])). | Evaluated in test_robot_states_and_fall_down; state changes may affect later calls. | rs |
| 69 | assert rs == {"current_mode": 2, "current_body_control": 3, "current_actions": [2]} | Assertion | Checks rs == {'current_mode': 2, 'current_body_control': 3, 'current_actions': [2]}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 70 | fd = conv.fall_down_to_dict(NS(fall_down_state=2, is_recovery_available=True)) | Assignment / annotation | Updates fd from conv.fall_down_to_dict(NS(fall_down_state=2, is_recovery_available=True)). | Evaluated in test_robot_states_and_fall_down; state changes may affect later calls. | fd |
| 71 | assert fd == {"fall_down_state": 2, "is_recovery_available": True} | Assertion | Checks fd == {'fall_down_state': 2, 'is_recovery_available': True}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | def test_throttle_counts_all_but_emits_at_period(): | Function definition | Binds test_throttle_counts_all_but_emits_at_period with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_throttle_counts_all_but_emits_at_period |
| 75 | cache = TopicCache() | Assignment / annotation | Updates cache from TopicCache(). | Evaluated in test_throttle_counts_all_but_emits_at_period; state changes may affect later calls. | cache |
| 76 | th = _Throttle("/low_state", cache, lambda m: {"v": m}, period_s=10.0) | Assignment / annotation | Updates th from _Throttle('/low_state', cache, lambda m: {'v': m}, period_s=10.0). | Evaluated in test_throttle_counts_all_but_emits_at_period; state changes may affect later calls. | th |
| 77 | for i in range(100): | Iteration | Binds i for members of range(100). | Repeats the enclosed operations in test_throttle_counts_all_but_emits_at_period. | Loop body |
| 78 | th(i) | Function or method call | Applies th to i. | Runs when test_throttle_counts_all_but_emits_at_period reaches the expression. | th |
| 79 | assert cache.get("/low_state").count == 1 | Assertion | Checks cache.get('/low_state').count == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 80 | assert th.window_count == 100 or th.rate_hz is not None | Assertion | Checks th.window_count == 100 or th.rate_hz is not None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | def test_throttle_survives_bad_message(): | Function definition | Binds test_throttle_survives_bad_message with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_throttle_survives_bad_message |
| 84 | cache = TopicCache() | Assignment / annotation | Updates cache from TopicCache(). | Evaluated in test_throttle_survives_bad_message; state changes may affect later calls. | cache |
| 85 | _Throttle("/x", cache, lambda m: 1 / 0, 0.0)(None) | Function or method call | Applies _Throttle('/x', cache, lambda m: 1 / 0, 0.0) to None. | Runs when test_throttle_survives_bad_message reaches the expression. | _Throttle('/x', cache, lambda m: 1 / 0, 0.0) |
| 86 | assert "conversion failed" in json.loads(cache.get("/x").raw)["error"] | Assertion | Checks 'conversion failed' in json.loads(cache.get('/x').raw)['error']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | # -- translator ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | def put(cache, topic, data, age_s=0.0): | Function definition | Binds put with arguments cache, topic, data, age_s=0.0 . | Defines the callable during module or class initialization; body runs on invocation. | put |
| 93 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in put; state changes may affect later calls. | now |
| 94 | cache._entries[topic] = CachedMessage( | Assignment / annotation | Updates cache._entries[topic] from CachedMessage(raw=json.dumps(data), received_mono=now - age_s, received_wall_ms=1.0, count=1, rate_hz=None). | Evaluated in put; state changes may affect later calls. | cache._entries[topic] |
| 95 | raw=json.dumps(data), received_mono=now - age_s, received_wall_ms=1.0, count=1, rate_hz=None | Function or method call | Applies json.dumps to data. | Runs when put reaches the expression. | json.dumps |
| 96 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | def full_cache(age_s=0.0, mode=2, fall=0): | Function definition | Binds full_cache with arguments age_s=0.0, mode=2, fall=0 . | Defines the callable during module or class initialization; body runs on invocation. | full_cache |
| 100 | c = TopicCache() | Assignment / annotation | Updates c from TopicCache(). | Evaluated in full_cache; state changes may affect later calls. | c |
| 101 | put(c, T.low_state, {**conv.low_state_to_dict(low_state()), "rx_rate_hz": 500.0}, age_s) | Function or method call | Applies put to c, T.low_state, {**conv.low_state_to_dict(low_state()), 'rx_rate_hz': 500.0}, age_s. | Runs when full_cache reaches the expression. | put |
| 102 | put(c, T.robot_states, {"current_mode": mode, "current_body_control": 3, "current_actions": [1]}, age_s) | Function or method call | Applies put to c, T.robot_states, {'current_mode': mode, 'current_body_control': 3, 'current_actions': [1]}, age_s. | Runs when full_cache reaches the expression. | put |
| 103 | put(c, T.odometer, {"x": 1.0, "y": 2.0, "theta": 0.5}, age_s) | Function or method call | Applies put to c, T.odometer, {'x': 1.0, 'y': 2.0, 'theta': 0.5}, age_s. | Runs when full_cache reaches the expression. | put |
| 104 | put(c, T.fall_down, {"fall_down_state": fall, "is_recovery_available": False}, age_s) | Function or method call | Applies put to c, T.fall_down, {'fall_down_state': fall, 'is_recovery_available': False}, age_s. | Runs when full_cache reaches the expression. | put |
| 105 | return c | Return | Exits with c. | Control and any result return to the caller. | Caller |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | def tr(cache, link=WAITING, source=DataSource.ROS): | Function definition | Binds tr with arguments cache, link=WAITING, source=DataSource.ROS . | Defines the callable during module or class initialization; body runs on invocation. | tr |
| 109 | return translate_robot_state(cache, SETTINGS, link, source, time.monotonic()) | Return | Exits with translate_robot_state(cache, SETTINGS, link, source, time.monotonic()). | Control and any result return to the caller. | Caller |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | def test_no_robot_data_is_disconnected_not_guessed(): | Function definition | Binds test_no_robot_data_is_disconnected_not_guessed with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_no_robot_data_is_disconnected_not_guessed |
| 113 | state = tr(TopicCache()) | Assignment / annotation | Updates state from tr(TopicCache()). | Evaluated in test_no_robot_data_is_disconnected_not_guessed; state changes may affect later calls. | state |
| 114 | assert state.link.state == LinkState.DISCONNECTED | Assertion | Checks state.link.state == LinkState.DISCONNECTED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 115 | assert "No data on /low_state" in state.link.detail | Assertion | Checks 'No data on /low_state' in state.link.detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 116 | assert state.mode is None and state.imu is None and state.fall_state is None | Assertion | Checks state.mode is None and state.imu is None and (state.fall_state is None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | def test_fresh_robot_data_is_connected_with_names(): | Function definition | Binds test_fresh_robot_data_is_connected_with_names with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_fresh_robot_data_is_connected_with_names |
| 120 | state = tr(full_cache()) | Assignment / annotation | Updates state from tr(full_cache()). | Evaluated in test_fresh_robot_data_is_connected_with_names; state changes may affect later calls. | state |
| 121 | assert state.link.state == LinkState.CONNECTED | Assertion | Checks state.link.state == LinkState.CONNECTED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 122 | assert "500 Hz" in state.link.detail | Assertion | Checks '500 Hz' in state.link.detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 123 | assert (state.mode, state.body_control, state.actions) == ("WALKING", "HUMANLIKE_GAIT", ["HAND_SHAKE"]) | Assertion | Checks (state.mode, state.body_control, state.actions) == ('WALKING', 'HUMANLIKE_GAIT', ['HAND_SHAKE']). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 124 | assert state.fall_state == "IS_READY" | Assertion | Checks state.fall_state == 'IS_READY'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 125 | assert state.motors.max_temp_c == 45 and state.odometry.theta == 0.5 | Assertion | Checks state.motors.max_temp_c == 45 and state.odometry.theta == 0.5. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | def test_only_low_state_is_degraded(): | Function definition | Binds test_only_low_state_is_degraded with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_only_low_state_is_degraded |
| 129 | c = TopicCache() | Assignment / annotation | Updates c from TopicCache(). | Evaluated in test_only_low_state_is_degraded; state changes may affect later calls. | c |
| 130 | put(c, T.low_state, conv.low_state_to_dict(low_state())) | Function or method call | Applies put to c, T.low_state, conv.low_state_to_dict(low_state()). | Runs when test_only_low_state_is_degraded reaches the expression. | put |
| 131 | assert tr(c).link.state == LinkState.DEGRADED | Assertion | Checks tr(c).link.state == LinkState.DEGRADED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | def test_degraded_detail_names_the_live_topic(): | Function definition | Binds test_degraded_detail_names_the_live_topic with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_degraded_detail_names_the_live_topic |
| 135 | c = full_cache() | Assignment / annotation | Updates c from full_cache(). | Evaluated in test_degraded_detail_names_the_live_topic; state changes may affect later calls. | c |
| 136 | c._entries[T.low_state] = c._entries[T.low_state].__class__( | Assignment / annotation | Updates c._entries[T.low_state] from c._entries[T.low_state].__class__(raw=c._entries[T.low_state].raw, received_mono=time.monotonic() - 5, received_wall_ms=1, count=1, rate_hz=None). | Evaluated in test_degraded_detail_names_the_live_topic; state changes may affect later calls. | c._entries[T.low_state] |
| 137 | raw=c._entries[T.low_state].raw, received_mono=time.monotonic() - 5, received_wall_ms=1, count=1, rate_hz=None | Function or method call | Applies time.monotonic to the configured arguments. | Runs when test_degraded_detail_names_the_live_topic reaches the expression. | time.monotonic |
| 138 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 | state = tr(c) | Assignment / annotation | Updates state from tr(c). | Evaluated in test_degraded_detail_names_the_live_topic; state changes may affect later calls. | state |
| 140 | assert state.link.state == LinkState.DEGRADED | Assertion | Checks state.link.state == LinkState.DEGRADED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 141 | assert state.link.detail.startswith("Receiving /robot_states") | Assertion | Checks state.link.detail.startswith('Receiving /robot_states'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 142 | assert "no fresh /low_state" in state.link.detail | Assertion | Checks 'no fresh /low_state' in state.link.detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 143 | low = next(t for t in state.topics if t.key == "low_state") | Assignment / annotation | Updates low from next((t for t in state.topics if t.key == 'low_state')). | Evaluated in test_degraded_detail_names_the_live_topic; state changes may affect later calls. | low |
| 144 | assert low.rate_hz is None  # stale topic shows no rate | Assertion | Checks low.rate_hz is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | def test_stale_robot_data_is_disconnected(): | Function definition | Binds test_stale_robot_data_is_disconnected with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_stale_robot_data_is_disconnected |
| 148 | state = tr(full_cache(age_s=5.0)) | Assignment / annotation | Updates state from tr(full_cache(age_s=5.0)). | Evaluated in test_stale_robot_data_is_disconnected; state changes may affect later calls. | state |
| 149 | assert state.link.state == LinkState.DISCONNECTED | Assertion | Checks state.link.state == LinkState.DISCONNECTED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 150 | assert "stopped" in state.link.detail | Assertion | Checks 'stopped' in state.link.detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | def test_fall_down_is_event_topic_never_stale(): | Function definition | Binds test_fall_down_is_event_topic_never_stale with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_fall_down_is_event_topic_never_stale |
| 154 | state = tr(full_cache(age_s=30.0)) | Assignment / annotation | Updates state from tr(full_cache(age_s=30.0)). | Evaluated in test_fall_down_is_event_topic_never_stale; state changes may affect later calls. | state |
| 155 | fall = next(t for t in state.topics if t.key == "fall_down") | Assignment / annotation | Updates fall from next((t for t in state.topics if t.key == 'fall_down')). | Evaluated in test_fall_down_is_event_topic_never_stale; state changes may affect later calls. | fall |
| 156 | assert fall.freshness.stale is False and fall.freshness.age_ms &gt;= 30_000 | Assertion | Checks fall.freshness.stale is False and fall.freshness.age_ms &gt;= 30000. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | def test_unknown_enum_codes_are_reported_not_guessed(): | Function definition | Binds test_unknown_enum_codes_are_reported_not_guessed with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unknown_enum_codes_are_reported_not_guessed |
| 160 | assert tr(full_cache(mode=9)).mode == "UNKNOWN(9)" | Assertion | Checks tr(full_cache(mode=9)).mode == 'UNKNOWN(9)'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | def test_malformed_topic_reports_error(): | Function definition | Binds test_malformed_topic_reports_error with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_malformed_topic_reports_error |
| 164 | c = full_cache() | Assignment / annotation | Updates c from full_cache(). | Evaluated in test_malformed_topic_reports_error; state changes may affect later calls. | c |
| 165 | c._entries[T.odometer] = CachedMessage(raw="{bad", received_mono=time.monotonic(), received_wall_ms=1, count=1, rate_hz=None) | Assignment / annotation | Updates c._entries[T.odometer] from CachedMessage(raw='{bad', received_mono=time.monotonic(), received_wall_ms=1, count=1, rate_hz=None). | Evaluated in test_malformed_topic_reports_error; state changes may affect later calls. | c._entries[T.odometer] |
| 166 | odo = next(t for t in tr(c).topics if t.key == "odometer") | Assignment / annotation | Updates odo from next((t for t in tr(c).topics if t.key == 'odometer')). | Evaluated in test_malformed_topic_reports_error; state changes may affect later calls. | odo |
| 167 | assert odo.error and "invalid JSON" in odo.error | Assertion | Checks odo.error and 'invalid JSON' in odo.error. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | def test_feed_error_and_mock_pass_through(): | Function definition | Binds test_feed_error_and_mock_pass_through with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_feed_error_and_mock_pass_through |
| 171 | err = Link(state=LinkState.ERROR, detail="booster_interface not available") | Assignment / annotation | Updates err from Link(state=LinkState.ERROR, detail='booster_interface not available'). | Evaluated in test_feed_error_and_mock_pass_through; state changes may affect later calls. | err |
| 172 | assert tr(full_cache(), link=err).link.state == LinkState.ERROR | Assertion | Checks tr(full_cache(), link=err).link.state == LinkState.ERROR. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 173 | mock = Link(state=LinkState.MOCK, detail="sim") | Assignment / annotation | Updates mock from Link(state=LinkState.MOCK, detail='sim'). | Evaluated in test_feed_error_and_mock_pass_through; state changes may affect later calls. | mock |
| 174 | assert tr(full_cache(), link=mock, source=DataSource.MOCK).link.state == LinkState.MOCK | Assertion | Checks tr(full_cache(), link=mock, source=DataSource.MOCK).link.state == LinkState.MOCK. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | # -- derived health / alerts ----------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | @pytest.fixture | Statement / continuation | Contributes @pytest.fixture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | def bridge_teleop(): | Function definition | Binds bridge_teleop with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | bridge_teleop |
| 182 | from app.robots.booster_t2.translator import translate_bridge_status, translate_teleop_status | Python import | from app.robots.booster_t2.translator import translate_bridge_status, translate_teleop_status | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in bridge_teleop; state changes may affect later calls. | now |
| 185 | return translate_bridge_status(None, 2000, now), translate_teleop_status(None, 1000, now) | Return | Exits with (translate_bridge_status(None, 2000, now), translate_teleop_status(None, 1000, now)). | Control and any result return to the caller. | Caller |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | def test_fallen_robot_raises_error(bridge_teleop): | Function definition | Binds test_fallen_robot_raises_error with arguments bridge_teleop . | Defines the callable during module or class initialization; body runs on invocation. | test_fallen_robot_raises_error |
| 189 | bridge, teleop = bridge_teleop | Assignment / annotation | Updates (bridge, teleop) from bridge_teleop. | Evaluated in test_fallen_robot_raises_error; state changes may affect later calls. | (bridge, teleop) |
| 190 | robot = tr(full_cache(fall=2)) | Assignment / annotation | Updates robot from tr(full_cache(fall=2)). | Evaluated in test_fallen_robot_raises_error; state changes may affect later calls. | robot |
| 191 | ros = Link(state=LinkState.CONNECTED, detail="") | Assignment / annotation | Updates ros from Link(state=LinkState.CONNECTED, detail=''). | Evaluated in test_fallen_robot_raises_error; state changes may affect later calls. | ros |
| 192 | alerts = derive_alerts(DataSource.ROS, ros, bridge, teleop, robot) | Assignment / annotation | Updates alerts from derive_alerts(DataSource.ROS, ros, bridge, teleop, robot). | Evaluated in test_fallen_robot_raises_error; state changes may affect later calls. | alerts |
| 193 | assert any(a.severity == Severity.ERROR and "HAS_FALLEN" in a.message for a in alerts) | Assertion | Checks any((a.severity == Severity.ERROR and 'HAS_FALLEN' in a.message for a in alerts)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 194 | health = {h.key: h for h in derive_health(DataSource.ROS, ros, robot.link, bridge, teleop, robot)} | Assignment / annotation | Updates health from {h.key: h for h in derive_health(DataSource.ROS, ros, robot.link, bridge, teleop, robot)}. | Evaluated in test_fallen_robot_raises_error; state changes may affect later calls. | health |
| 195 | assert health["robot"].state == SubsystemState.ERROR | Assertion | Checks health['robot'].state == SubsystemState.ERROR. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | def test_connected_robot_health(bridge_teleop): | Function definition | Binds test_connected_robot_health with arguments bridge_teleop . | Defines the callable during module or class initialization; body runs on invocation. | test_connected_robot_health |
| 199 | bridge, teleop = bridge_teleop | Assignment / annotation | Updates (bridge, teleop) from bridge_teleop. | Evaluated in test_connected_robot_health; state changes may affect later calls. | (bridge, teleop) |
| 200 | robot = tr(full_cache()) | Assignment / annotation | Updates robot from tr(full_cache()). | Evaluated in test_connected_robot_health; state changes may affect later calls. | robot |
| 201 | ros = Link(state=LinkState.CONNECTED, detail="") | Assignment / annotation | Updates ros from Link(state=LinkState.CONNECTED, detail=''). | Evaluated in test_connected_robot_health; state changes may affect later calls. | ros |
| 202 | health = {h.key: h for h in derive_health(DataSource.ROS, ros, robot.link, bridge, teleop, robot)} | Assignment / annotation | Updates health from {h.key: h for h in derive_health(DataSource.ROS, ros, robot.link, bridge, teleop, robot)}. | Evaluated in test_connected_robot_health; state changes may affect later calls. | health |
| 203 | assert health["robot"].state == SubsystemState.OK | Assertion | Checks health['robot'].state == SubsystemState.OK. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 204 | assert health["network"].state == SubsystemState.OK | Assertion | Checks health['network'].state == SubsystemState.OK. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 205 | assert health["sensors"].state == SubsystemState.OK | Assertion | Checks health['sensors'].state == SubsystemState.OK. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 206 | assert "3 joints" in health["sensors"].detail | Assertion | Checks '3 joints' in health['sensors'].detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 | def test_disconnected_robot_health_and_alert(bridge_teleop): | Function definition | Binds test_disconnected_robot_health_and_alert with arguments bridge_teleop . | Defines the callable during module or class initialization; body runs on invocation. | test_disconnected_robot_health_and_alert |
| 210 | bridge, teleop = bridge_teleop | Assignment / annotation | Updates (bridge, teleop) from bridge_teleop. | Evaluated in test_disconnected_robot_health_and_alert; state changes may affect later calls. | (bridge, teleop) |
| 211 | robot = tr(TopicCache()) | Assignment / annotation | Updates robot from tr(TopicCache()). | Evaluated in test_disconnected_robot_health_and_alert; state changes may affect later calls. | robot |
| 212 | ros = Link(state=LinkState.CONNECTED, detail="") | Assignment / annotation | Updates ros from Link(state=LinkState.CONNECTED, detail=''). | Evaluated in test_disconnected_robot_health_and_alert; state changes may affect later calls. | ros |
| 213 | health = {h.key: h for h in derive_health(DataSource.ROS, ros, robot.link, bridge, teleop, robot)} | Assignment / annotation | Updates health from {h.key: h for h in derive_health(DataSource.ROS, ros, robot.link, bridge, teleop, robot)}. | Evaluated in test_disconnected_robot_health_and_alert; state changes may affect later calls. | health |
| 214 | assert health["robot"].state == SubsystemState.OFFLINE | Assertion | Checks health['robot'].state == SubsystemState.OFFLINE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 215 | assert health["network"].state == SubsystemState.OFFLINE | Assertion | Checks health['network'].state == SubsystemState.OFFLINE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 216 | alerts = derive_alerts(DataSource.ROS, ros, bridge, teleop, robot) | Assignment / annotation | Updates alerts from derive_alerts(DataSource.ROS, ros, bridge, teleop, robot). | Evaluated in test_disconnected_robot_health_and_alert; state changes may affect later calls. | alerts |
| 217 | assert any(a.subsystem == "robot" and a.severity == Severity.WARN for a in alerts) | Assertion | Checks any((a.subsystem == 'robot' and a.severity == Severity.WARN for a in alerts)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | # -- API ------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 | def test_api_ros_mode_with_robot_data(ros_client, ros_feed): | Function definition | Binds test_api_ros_mode_with_robot_data with arguments ros_client, ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_api_ros_mode_with_robot_data |
| 224 | for topic, data in ( | Iteration | Binds (topic, data) for members of ((T.low_state, {**conv.low_state_to_dict(low_state()), 'rx_rate_hz': 480.0}), (T.robot_states, {'current_mode': 1, 'current_body_control': …. | Repeats the enclosed operations in test_api_ros_mode_with_robot_data. | Loop body |
| 225 | (T.low_state, {**conv.low_state_to_dict(low_state()), "rx_rate_hz": 480.0}), | Function or method call | Applies conv.low_state_to_dict to low_state(). | Runs when test_api_ros_mode_with_robot_data reaches the expression. | conv.low_state_to_dict |
| 226 | (T.robot_states, {"current_mode": 1, "current_body_control": 2, "current_actions": []}), | Statement / continuation | Contributes (T.robot_states, {"current_mode": 1, "current_body_control": 2, "current_actions": []}), to the surrounding expression, declaration or configuration. | Interpreted in test_api_ros_mode_with_robot_data; effects depend on adjacent lines. | Enclosing construct |
| 227 | (T.odometer, {"x": 0.0, "y": 0.0, "theta": 0.0}), | Statement / continuation | Contributes (T.odometer, {"x": 0.0, "y": 0.0, "theta": 0.0}), to the surrounding expression, declaration or configuration. | Interpreted in test_api_ros_mode_with_robot_data; effects depend on adjacent lines. | Enclosing construct |
| 228 | (T.fall_down, {"fall_down_state": 0, "is_recovery_available": False}), | Statement / continuation | Contributes (T.fall_down, {"fall_down_state": 0, "is_recovery_available": False}), to the surrounding expression, declaration or configuration. | Interpreted in test_api_ros_mode_with_robot_data; effects depend on adjacent lines. | Enclosing construct |
| 229 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in test_api_ros_mode_with_robot_data; effects depend on adjacent lines. | Enclosing construct |
| 230 | ros_feed.cache.put(topic, json.dumps(data)) | Function or method call | Applies ros_feed.cache.put to topic, json.dumps(data). | Runs when test_api_ros_mode_with_robot_data reaches the expression. | ros_feed.cache.put |
| 231 | snap = ros_client.get("/api/status").json() | Assignment / annotation | Updates snap from ros_client.get('/api/status').json(). | Evaluated in test_api_ros_mode_with_robot_data; state changes may affect later calls. | snap |
| 232 | assert snap["connections"]["ros_robot"]["state"] == "CONNECTED" | Assertion | Checks snap['connections']['ros_robot']['state'] == 'CONNECTED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 233 | assert snap["robot"]["sdk"] == "OK" | Assertion | Checks snap['robot']['sdk'] == 'OK'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 234 | assert snap["robot"]["robot_mode"] == "PREPARE" | Assertion | Checks snap['robot']['robot_mode'] == 'PREPARE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 235 | assert snap["robot_state"]["motors"]["count"] == 3 | Assertion | Checks snap['robot_state']['motors']['count'] == 3. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 236 | assert snap["robot_state"]["imu"]["yaw"] is None | Assertion | Checks snap['robot_state']['imu']['yaw'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | def test_api_mock_robot_state_is_mock(mock_client): | Function definition | Binds test_api_mock_robot_state_is_mock with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_api_mock_robot_state_is_mock |
| 240 | snap = mock_client.get("/api/status").json() | Assignment / annotation | Updates snap from mock_client.get('/api/status').json(). | Evaluated in test_api_mock_robot_state_is_mock; state changes may affect later calls. | snap |
| 241 | assert snap["robot_state"]["link"]["state"] == "MOCK" | Assertion | Checks snap['robot_state']['link']['state'] == 'MOCK'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 242 | assert snap["robot_state"]["mode"] == "PREPARE" | Assertion | Checks snap['robot_state']['mode'] == 'PREPARE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 243 | assert snap["robot_state"]["motors"]["count"] == 29 | Assertion | Checks snap['robot_state']['motors']['count'] == 29. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 244 | joints = snap["robot_state"]["joints"] | Assignment / annotation | Updates joints from snap['robot_state']['joints']. | Evaluated in test_api_mock_robot_state_is_mock; state changes may affect later calls. | joints |
| 245 | assert len(joints) == 29 and joints[0]["name"] == "head_yaw" and joints[28]["name"] == "crank_down_right" | Assertion | Checks len(joints) == 29 and joints[0]['name'] == 'head_yaw' and (joints[28]['name'] == 'crank_down_right'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 246 | assert snap["robot_state"]["joint_layout"].startswith("T2") | Assertion | Checks snap['robot_state']['joint_layout'].startswith('T2'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 247 | assert snap["robot_state"]["odometry"] == {"x": 0.0, "y": 0.0, "theta": 0.0} | Assertion | Checks snap['robot_state']['odometry'] == {'x': 0.0, 'y': 0.0, 'theta': 0.0}. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-2de8e3bb64f8d5"></a>

#### 10.428 Booster_T2/dashboard/backend/tests/test_robots.py

- Package and format — · python · test/development. 64 lines.
- Role Multi-robot registry/API contract tests..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions test_robot_registry_lists_booster_and_unitree L4, test_booster_is_default_active_robot L26, test_unitree_is_selectable_for_its_motions_path L41, test_unknown_robot_rejected L57.

**Original source with line numbers**

```python
    1  """Multi-robot registry/API contract tests."""
    2  
    3  
    4  def test_robot_registry_lists_booster_and_unitree(
    5      mock_client,
    6  ):
    7      response = mock_client.get(
    8          "/api/robots"
    9      )
   10  
   11      assert response.status_code == 200
   12  
   13      robots = response.json()
   14  
   15      ids = {
   16          robot["id"]
   17          for robot in robots
   18      }
   19  
   20      assert ids == {
   21          "booster_t2",
   22          "unitree_r1",
   23      }
   24  
   25  
   26  def test_booster_is_default_active_robot(
   27      mock_client,
   28  ):
   29      response = mock_client.get(
   30          "/api/robots/active"
   31      )
   32  
   33      assert response.status_code == 200
   34  
   35      assert (
   36          response.json()["robot"]["id"]
   37          == "booster_t2"
   38      )
   39  
   40  
   41  def test_unitree_is_selectable_for_its_motions_path(
   42      mock_client,
   43  ):
   44      # Stage 19: selection is metadata only; it builds no Unitree runtime.
   45      response = mock_client.post(
   46          "/api/robots/active/unitree_r1"
   47      )
   48  
   49      assert response.status_code == 200
   50  
   51      assert (
   52          "unitree_r1"
   53          == response.json()["robot"]["id"]
   54      )
   55  
   56  
   57  def test_unknown_robot_rejected(
   58      mock_client,
   59  ):
   60      response = mock_client.post(
   61          "/api/robots/active/not_a_robot"
   62      )
   63  
   64      assert response.status_code == 404
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Multi-robot registry/API contract tests.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | def test_robot_registry_lists_booster_and_unitree( | Function definition | Binds test_robot_registry_lists_booster_and_unitree with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_robot_registry_lists_booster_and_unitree |
| 5 | mock_client, | Statement / continuation | Contributes mock_client, to the surrounding expression, declaration or configuration. | Interpreted in test_robot_registry_lists_booster_and_unitree; effects depend on adjacent lines. | Enclosing construct |
| 6 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in test_robot_registry_lists_booster_and_unitree; effects depend on adjacent lines. | Enclosing construct |
| 7 | response = mock_client.get( | Assignment / annotation | Updates response from mock_client.get('/api/robots'). | Evaluated in test_robot_registry_lists_booster_and_unitree; state changes may affect later calls. | response |
| 8 | "/api/robots" | Statement / continuation | Contributes "/api/robots" to the surrounding expression, declaration or configuration. | Interpreted in test_robot_registry_lists_booster_and_unitree; effects depend on adjacent lines. | Enclosing construct |
| 9 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | assert response.status_code == 200 | Assertion | Checks response.status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | robots = response.json() | Assignment / annotation | Updates robots from response.json(). | Evaluated in test_robot_registry_lists_booster_and_unitree; state changes may affect later calls. | robots |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | ids = { | Assignment / annotation | Updates ids from {robot['id'] for robot in robots}. | Evaluated in test_robot_registry_lists_booster_and_unitree; state changes may affect later calls. | ids |
| 16 | robot["id"] | Statement / continuation | Contributes robot["id"] to the surrounding expression, declaration or configuration. | Interpreted in test_robot_registry_lists_booster_and_unitree; effects depend on adjacent lines. | Enclosing construct |
| 17 | for robot in robots | Statement / continuation | Contributes for robot in robots to the surrounding expression, declaration or configuration. | Interpreted in test_robot_registry_lists_booster_and_unitree; effects depend on adjacent lines. | Enclosing construct |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | assert ids == { | Assertion | Checks ids == {'booster_t2', 'unitree_r1'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 21 | "booster_t2", | Statement / continuation | Contributes "booster_t2", to the surrounding expression, declaration or configuration. | Interpreted in test_robot_registry_lists_booster_and_unitree; effects depend on adjacent lines. | Enclosing construct |
| 22 | "unitree_r1", | Statement / continuation | Contributes "unitree_r1", to the surrounding expression, declaration or configuration. | Interpreted in test_robot_registry_lists_booster_and_unitree; effects depend on adjacent lines. | Enclosing construct |
| 23 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | def test_booster_is_default_active_robot( | Function definition | Binds test_booster_is_default_active_robot with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_is_default_active_robot |
| 27 | mock_client, | Statement / continuation | Contributes mock_client, to the surrounding expression, declaration or configuration. | Interpreted in test_booster_is_default_active_robot; effects depend on adjacent lines. | Enclosing construct |
| 28 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in test_booster_is_default_active_robot; effects depend on adjacent lines. | Enclosing construct |
| 29 | response = mock_client.get( | Assignment / annotation | Updates response from mock_client.get('/api/robots/active'). | Evaluated in test_booster_is_default_active_robot; state changes may affect later calls. | response |
| 30 | "/api/robots/active" | Statement / continuation | Contributes "/api/robots/active" to the surrounding expression, declaration or configuration. | Interpreted in test_booster_is_default_active_robot; effects depend on adjacent lines. | Enclosing construct |
| 31 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | assert response.status_code == 200 | Assertion | Checks response.status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | assert ( | Assertion | Checks response.json()['robot']['id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 36 | response.json()["robot"]["id"] | Function or method call | Applies response.json to the configured arguments. | Runs when test_booster_is_default_active_robot reaches the expression. | response.json |
| 37 | == "booster_t2" | Statement / continuation | Contributes == "booster_t2" to the surrounding expression, declaration or configuration. | Interpreted in test_booster_is_default_active_robot; effects depend on adjacent lines. | Enclosing construct |
| 38 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | def test_unitree_is_selectable_for_its_motions_path( | Function definition | Binds test_unitree_is_selectable_for_its_motions_path with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_is_selectable_for_its_motions_path |
| 42 | mock_client, | Statement / continuation | Contributes mock_client, to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_is_selectable_for_its_motions_path; effects depend on adjacent lines. | Enclosing construct |
| 43 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_is_selectable_for_its_motions_path; effects depend on adjacent lines. | Enclosing construct |
| 44 | # Stage 19: selection is metadata only; it builds no Unitree runtime. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | response = mock_client.post( | Assignment / annotation | Updates response from mock_client.post('/api/robots/active/unitree_r1'). | Evaluated in test_unitree_is_selectable_for_its_motions_path; state changes may affect later calls. | response |
| 46 | "/api/robots/active/unitree_r1" | Statement / continuation | Contributes "/api/robots/active/unitree_r1" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_is_selectable_for_its_motions_path; effects depend on adjacent lines. | Enclosing construct |
| 47 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | assert response.status_code == 200 | Assertion | Checks response.status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | assert ( | Assertion | Checks 'unitree_r1' == response.json()['robot']['id']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 52 | "unitree_r1" | Statement / continuation | Contributes "unitree_r1" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_is_selectable_for_its_motions_path; effects depend on adjacent lines. | Enclosing construct |
| 53 | == response.json()["robot"]["id"] | Function or method call | Applies response.json to the configured arguments. | Runs when test_unitree_is_selectable_for_its_motions_path reaches the expression. | response.json |
| 54 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | def test_unknown_robot_rejected( | Function definition | Binds test_unknown_robot_rejected with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_unknown_robot_rejected |
| 58 | mock_client, | Statement / continuation | Contributes mock_client, to the surrounding expression, declaration or configuration. | Interpreted in test_unknown_robot_rejected; effects depend on adjacent lines. | Enclosing construct |
| 59 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in test_unknown_robot_rejected; effects depend on adjacent lines. | Enclosing construct |
| 60 | response = mock_client.post( | Assignment / annotation | Updates response from mock_client.post('/api/robots/active/not_a_robot'). | Evaluated in test_unknown_robot_rejected; state changes may affect later calls. | response |
| 61 | "/api/robots/active/not_a_robot" | Statement / continuation | Contributes "/api/robots/active/not_a_robot" to the surrounding expression, declaration or configuration. | Interpreted in test_unknown_robot_rejected; effects depend on adjacent lines. | Enclosing construct |
| 62 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | assert response.status_code == 404 | Assertion | Checks response.status_code == 404. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-c5fe4084b67e10"></a>

#### 10.429 Booster_T2/dashboard/backend/tests/test_ros_domain.py

- Package and format — · python · test/development. 58 lines.
- Role The ROS domain the dashboard joins is the one its settings report (env, persisted or default)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](part_039.md#f-1df37cda30938b).
- Referenced by No incoming static filename match.
- Definitions fake_rclpy L16, test_rclpy_joins_the_configured_domain L40, test_persisted_domain_applies_without_the_environment_variable L46, test_out_of_range_environment_joins_the_domain_it_reports L53, create_node L22.

**Original source with line numbers**

```python
    1  """The ROS domain the dashboard joins is the one its settings report (env, persisted or default)."""
    2  
    3  from __future__ import annotations
    4  
    5  import asyncio
    6  import sys
    7  import types
    8  
    9  import pytest
   10  
   11  from app.config.settings import Settings, load_settings
   12  from app.robots.booster_t2.ros.ros_manager import RosManager
   13  
   14  
   15  @pytest.fixture
   16  def fake_rclpy(monkeypatch):
   17      """Records rclpy.init's arguments; create_node fails so start() stops right after init."""
   18      calls: list[dict] = []
   19      rclpy = types.ModuleType("rclpy")
   20      rclpy.init = lambda **kwargs: calls.append(kwargs)
   21  
   22      def create_node(*_a, **_k):
   23          raise RuntimeError("stop after init")
   24  
   25      rclpy.create_node = create_node
   26      context = types.ModuleType("rclpy.context")
   27      context.Context = object
   28      executors = types.ModuleType("rclpy.executors")
   29      executors.SingleThreadedExecutor = object
   30      for name, module in (("rclpy", rclpy), ("rclpy.context", context), ("rclpy.executors", executors)):
   31          monkeypatch.setitem(sys.modules, name, module)
   32      for name in ("status_bridge", "teleop_bridge"):
   33          stub = types.ModuleType(f"app.robots.booster_t2.ros.{name}")
   34          stub.StatusBridge = stub.TeleopBridge = object
   35          monkeypatch.setitem(sys.modules, stub.__name__, stub)
   36      return calls
   37  
   38  
   39  @pytest.mark.parametrize("domain_id", [0, 20, 232])
   40  def test_rclpy_joins_the_configured_domain(fake_rclpy, domain_id):
   41      asyncio.run(RosManager(Settings(ros_domain_id=domain_id)).start())
   42      assert len(fake_rclpy) == 1
   43      assert fake_rclpy[0]["domain_id"] == domain_id
   44  
   45  
   46  def test_persisted_domain_applies_without_the_environment_variable(fake_rclpy, monkeypatch):
   47      monkeypatch.delenv("ROS_DOMAIN_ID", raising=False)
   48      asyncio.run(RosManager(Settings(ros_domain_id=20)).start())
   49      assert fake_rclpy[0]["domain_id"] == 20
   50  
   51  
   52  @pytest.mark.parametrize("raw, reported", [("300", 232), ("abc", 0), ("-1", 0)])
   53  def test_out_of_range_environment_joins_the_domain_it_reports(fake_rclpy, monkeypatch, raw, reported):
   54      monkeypatch.setenv("ROS_DOMAIN_ID", raw)
   55      settings = load_settings()
   56      assert settings.ros_domain_id == reported
   57      asyncio.run(RosManager(settings).start())
   58      assert fake_rclpy[0]["domain_id"] == reported
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """The ROS domain the dashboard joins is the one its settings report (env, persisted or default).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import asyncio | Python import | import asyncio | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import types | Python import | import types | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from app.config.settings import Settings, load_settings | Python import | from app.config.settings import Settings, load_settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from app.robots.booster_t2.ros.ros_manager import RosManager | Python import | from app.robots.booster_t2.ros.ros_manager import RosManager | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | @pytest.fixture | Statement / continuation | Contributes @pytest.fixture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | def fake_rclpy(monkeypatch): | Function definition | Binds fake_rclpy with arguments monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | fake_rclpy |
| 17 | """Records rclpy.init's arguments; create_node fails so start() stops right after init.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 18 | calls: list[dict] = [] | Assignment / annotation | Updates calls from []. | Evaluated in fake_rclpy; state changes may affect later calls. | calls |
| 19 | rclpy = types.ModuleType("rclpy") | Assignment / annotation | Updates rclpy from types.ModuleType('rclpy'). | Evaluated in fake_rclpy; state changes may affect later calls. | rclpy |
| 20 | rclpy.init = lambda **kwargs: calls.append(kwargs) | Assignment / annotation | Updates rclpy.init from lambda **kwargs: calls.append(kwargs). | Evaluated in fake_rclpy; state changes may affect later calls. | rclpy.init |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | def create_node(*_a, **_k): | Function definition | Binds create_node with arguments *_a, **_k . | Defines the callable during module or class initialization; body runs on invocation. | create_node |
| 23 | raise RuntimeError("stop after init") | Exception | Raises RuntimeError('stop after init'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | rclpy.create_node = create_node | Assignment / annotation | Updates rclpy.create_node from create_node. | Evaluated in fake_rclpy; state changes may affect later calls. | rclpy.create_node |
| 26 | context = types.ModuleType("rclpy.context") | Assignment / annotation | Updates context from types.ModuleType('rclpy.context'). | Evaluated in fake_rclpy; state changes may affect later calls. | context |
| 27 | context.Context = object | Assignment / annotation | Updates context.Context from object. | Evaluated in fake_rclpy; state changes may affect later calls. | context.Context |
| 28 | executors = types.ModuleType("rclpy.executors") | Assignment / annotation | Updates executors from types.ModuleType('rclpy.executors'). | Evaluated in fake_rclpy; state changes may affect later calls. | executors |
| 29 | executors.SingleThreadedExecutor = object | Assignment / annotation | Updates executors.SingleThreadedExecutor from object. | Evaluated in fake_rclpy; state changes may affect later calls. | executors.SingleThreadedExecutor |
| 30 | for name, module in (("rclpy", rclpy), ("rclpy.context", context), ("rclpy.executors", executors)): | Iteration | Binds (name, module) for members of (('rclpy', rclpy), ('rclpy.context', context), ('rclpy.executors', executors)). | Repeats the enclosed operations in fake_rclpy. | Loop body |
| 31 | monkeypatch.setitem(sys.modules, name, module) | Function or method call | Applies monkeypatch.setitem to sys.modules, name, module. | Runs when fake_rclpy reaches the expression. | monkeypatch.setitem |
| 32 | for name in ("status_bridge", "teleop_bridge"): | Iteration | Binds name for members of ('status_bridge', 'teleop_bridge'). | Repeats the enclosed operations in fake_rclpy. | Loop body |
| 33 | stub = types.ModuleType(f"app.robots.booster_t2.ros.{name}") | Assignment / annotation | Updates stub from types.ModuleType(f'app.robots.booster_t2.ros.{name}'). | Evaluated in fake_rclpy; state changes may affect later calls. | stub |
| 34 | stub.StatusBridge = stub.TeleopBridge = object | Assignment / annotation | Updates stub.StatusBridge, stub.TeleopBridge from object. | Evaluated in fake_rclpy; state changes may affect later calls. | stub.StatusBridge, stub.TeleopBridge |
| 35 | monkeypatch.setitem(sys.modules, stub.__name__, stub) | Function or method call | Applies monkeypatch.setitem to sys.modules, stub.__name__, stub. | Runs when fake_rclpy reaches the expression. | monkeypatch.setitem |
| 36 | return calls | Return | Exits with calls. | Control and any result return to the caller. | Caller |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | @pytest.mark.parametrize("domain_id", [0, 20, 232]) | Function or method call | Applies pytest.mark.parametrize to 'domain_id', [0, 20, 232]. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 40 | def test_rclpy_joins_the_configured_domain(fake_rclpy, domain_id): | Function definition | Binds test_rclpy_joins_the_configured_domain with arguments fake_rclpy, domain_id . | Defines the callable during module or class initialization; body runs on invocation. | test_rclpy_joins_the_configured_domain |
| 41 | asyncio.run(RosManager(Settings(ros_domain_id=domain_id)).start()) | API call | Invokes asyncio.run with the resolved arguments. | RosManager(Settings(ros_domain_id=domain_id)).start(). Runs in test_rclpy_joins_the_configured_domain. | asyncio.run |
| 42 | assert len(fake_rclpy) == 1 | Assertion | Checks len(fake_rclpy) == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 43 | assert fake_rclpy[0]["domain_id"] == domain_id | Assertion | Checks fake_rclpy[0]['domain_id'] == domain_id. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | def test_persisted_domain_applies_without_the_environment_variable(fake_rclpy, monkeypatch): | Function definition | Binds test_persisted_domain_applies_without_the_environment_variable with arguments fake_rclpy, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_persisted_domain_applies_without_the_environment_variable |
| 47 | monkeypatch.delenv("ROS_DOMAIN_ID", raising=False) | Function or method call | Applies monkeypatch.delenv to 'ROS_DOMAIN_ID'. | Runs when test_persisted_domain_applies_without_the_environment_variable reaches the expression. | monkeypatch.delenv |
| 48 | asyncio.run(RosManager(Settings(ros_domain_id=20)).start()) | API call | Invokes asyncio.run with the resolved arguments. | RosManager(Settings(ros_domain_id=20)).start(). Runs in test_persisted_domain_applies_without_the_environment_variable. | asyncio.run |
| 49 | assert fake_rclpy[0]["domain_id"] == 20 | Assertion | Checks fake_rclpy[0]['domain_id'] == 20. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | @pytest.mark.parametrize("raw, reported", [("300", 232), ("abc", 0), ("-1", 0)]) | Function or method call | Applies pytest.mark.parametrize to 'raw, reported', [('300', 232), ('abc', 0), ('-1', 0)]. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 53 | def test_out_of_range_environment_joins_the_domain_it_reports(fake_rclpy, monkeypatch, raw, reported): | Function definition | Binds test_out_of_range_environment_joins_the_domain_it_reports with arguments fake_rclpy, monkeypatch, raw, reported . | Defines the callable during module or class initialization; body runs on invocation. | test_out_of_range_environment_joins_the_domain_it_reports |
| 54 | monkeypatch.setenv("ROS_DOMAIN_ID", raw) | Function or method call | Applies monkeypatch.setenv to 'ROS_DOMAIN_ID', raw. | Runs when test_out_of_range_environment_joins_the_domain_it_reports reaches the expression. | monkeypatch.setenv |
| 55 | settings = load_settings() | Assignment / annotation | Updates settings from load_settings(). | Evaluated in test_out_of_range_environment_joins_the_domain_it_reports; state changes may affect later calls. | settings |
| 56 | assert settings.ros_domain_id == reported | Assertion | Checks settings.ros_domain_id == reported. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 57 | asyncio.run(RosManager(settings).start()) | API call | Invokes asyncio.run with the resolved arguments. | RosManager(settings).start(). Runs in test_out_of_range_environment_joins_the_domain_it_reports. | asyncio.run |
| 58 | assert fake_rclpy[0]["domain_id"] == reported | Assertion | Checks fake_rclpy[0]['domain_id'] == reported. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-f899ae9bc4ab3b"></a>

#### 10.430 Booster_T2/dashboard/backend/tests/test_runtime_manager.py

- Package and format — · python · test/development. 441 lines.
- Role Stage 10: RobotRuntimeManager (runtime / connection lifecycle)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/models/runtime.py](part_037.md#f-4448b6ac67adf6), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/status_service.py](part_039.md#f-6af06d793df7de), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/robots/unitree_r1/lifecycle.py](part_040.md#f-1899c265c24887), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](part_040.md#f-283b9e3d572616), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/unitree_contract.py](part_049.md#f-b0fbb1447a4450), [Booster_T2/python/booster_t2_actions/lifecycle.py](part_076.md#f-1865fd5ba0c67d), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](part_002.md#f-a4a34ea45a117d).
- Referenced by [Booster_T2/dashboard/backend/tests/test_motion_execution.py](part_047.md#f-20e5d153e74592), [Booster_T2/dashboard/backend/tests/test_motions_bridge.py](part_047.md#f-93d19be14e52d7), [Booster_T2/dashboard/backend/tests/test_physical_policy.py](#f-16f789b76a75ef), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575), [Booster_T2/dashboard/backend/tests/test_teleop_bridge.py](part_049.md#f-1c36c1fe5abd21).
- Definitions reader_robot_class L34, unitree L66, unitree_manager L71, run L78, test_connection_precedence_is_the_stage01_order L85, test_initial_state_before_any_load L96, test_booster_lifecycle_loaded_running_loaded L105, test_a_failed_start_is_reported_not_fatal L131, test_a_failed_load_frees_the_slot_and_hides_the_exception L146, test_unitree_metadata_state_without_a_runtime L163, test_missing_interface_is_a_clean_unavailable_state L179, test_one_runtime_per_process_refuses_a_second_robot L190, test_one_unitree_runtime_construction_at_most L202, test_state_reader_starts_only_with_dds_ownership_and_start_is_never_called L222, test_state_reader_starts_once_at_the_manager_boundary L233, test_the_lifecycle_code_never_calls_r1robot_start L253, test_unitree_no_shutdown_is_represented_not_hidden L275, test_unitree_without_dds_can_be_released_before_reception L289, switch_app L303, test_switching_moves_selection_not_runtime_and_sends_nothing L312, test_switching_failure_keeps_the_previous_robot L333, test_commands_are_refused_while_switching L348, test_commands_are_refused_before_the_runtime_runs L380, _robot_topics_live L390, test_only_stop_passes_while_connecting L394, test_booster_commands_unchanged_when_running_and_connected L404, test_unitree_reads_never_touch_the_booster_runtime L412, test_booster_requests_never_build_a_unitree_runtime L421, test_no_environment_setting_enables_physical_commands L433, ReaderR1Robot L38, BrokenFeed L132, Exploding L147, broken L337, held_select L354, __init__ L39, start_state_reader L46, get_stream_health L52, start L60, start L133, load_runtime L148.

**Original source with line numbers**

```python
    1  """Stage 10: RobotRuntimeManager (runtime / connection lifecycle).
    2  
    3  Booster runs through the real container and lifespan. Unitree uses the real
    4  UnitreeR1Adapter and factory with the real R1Robot signature (Stage 09
    5  contract stand-in) plus the real read-path members: R1Robot.start() is a
    6  locomotion command and fails the test if anything calls it.
    7  """
    8  
    9  from __future__ import annotations
   10  
   11  import asyncio
   12  import threading
   13  
   14  import pytest
   15  from fastapi.testclient import TestClient
   16  
   17  from app.config.settings import Settings
   18  from app.main import create_app
   19  from app.models.runtime import ConnectionState, RuntimeState, worst_connection
   20  from app.models.status import Link, LinkState
   21  from app.robots.booster_t2 import BoosterT2Adapter
   22  from app.robots.booster_t2.status_service import StatusService
   23  from app.robots.paths import RuntimeNotReleasable, RuntimeUnavailable
   24  from app.robots.registry import RobotRegistry
   25  from app.robots.unitree_r1 import UnitreeR1Adapter, UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory
   26  from app.services.log_service import LogService
   27  from app.services.runtime_manager import RobotRuntimeManager, RuntimeOwnershipConflict
   28  from tests.conftest import LOCAL, FakeRosFeed, robot_variant
   29  from tests.unitree_contract import RecordingLoader, contract_robot_class, find_class, find_method, parse
   30  
   31  TEST_INTERFACE = "r1test0"
   32  
   33  
   34  def reader_robot_class():
   35      """Real-signature R1Robot stand-in with the real read-path members."""
   36      base = contract_robot_class()
   37  
   38      class ReaderR1Robot(base):  # type: ignore[misc, valid-type]
   39          def __init__(self, *args, **kwargs):
   40              super().__init__(*args, **kwargs)
   41              self.initialize_dds = bool(self.arguments["initialize_dds"])
   42              self.state_started = False
   43              self.reader_starts = 0
   44              self.streams = {"lowstate": "WAITING", "secondary_imu": "WAITING"}
   45  
   46          def start_state_reader(self):
   47              if self.state_started:
   48                  return
   49              self.reader_starts += 1
   50              self.state_started = True
   51  
   52          def get_stream_health(self):
   53              return {
   54                  key: {"topic": key, "count": 0 if status == "WAITING" else 10, "status": status,
   55                        "age_sec": None if status == "WAITING" else (0.2 if status == "OK" else 3.0),
   56                        "timeout_sec": 1.0, "average_hz": 0.0, "rolling_hz": 0.0}
   57                  for key, status in self.streams.items()
   58              }
   59  
   60          def start(self):  # R1Robot.start() is a locomotion command
   61              raise AssertionError("R1Robot.start() must never be called by the dashboard")
   62  
   63      return ReaderR1Robot
   64  
   65  
   66  def unitree(loader, *, interface=TEST_INTERFACE, dds=True):
   67      config = UnitreeR1RuntimeConfig(network_interface=interface, initialize_dds=dds)
   68      return UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=config, robot_class_loader=loader))
   69  
   70  
   71  def unitree_manager(loader, **config):
   72      """A process whose runtime slot is free (no Booster loaded)."""
   73      adapter = unitree(loader, **config)
   74      registry = RobotRegistry([BoosterT2Adapter(), adapter])
   75      return RobotRuntimeManager(registry, Settings(), LogService(100)), adapter
   76  
   77  
   78  def run(coro):
   79      return asyncio.run(coro)
   80  
   81  
   82  # ---- model ------------------------------------------------------------------------------------
   83  
   84  
   85  def test_connection_precedence_is_the_stage01_order():
   86      C = ConnectionState
   87      assert worst_connection([C.CONNECTED, C.STALE, C.DEGRADED]) == C.STALE
   88      assert worst_connection([C.CONNECTING, C.OFFLINE]) == C.OFFLINE
   89      assert worst_connection([C.OFFLINE, C.ERROR]) == C.ERROR
   90      assert worst_connection([]) == C.OFFLINE
   91  
   92  
   93  # ---- initial state and Booster lifecycle -------------------------------------------------------
   94  
   95  
   96  def test_initial_state_before_any_load():
   97      manager = RobotRuntimeManager(RobotRegistry(), Settings(), LogService(10))
   98      assert manager.owner_robot_id is None
   99      assert manager.state("booster_t2") == RuntimeState.UNLOADED
  100      snap = manager.snapshot("booster_t2")
  101      assert (snap.runtime_state, snap.connection_state, snap.runtime_loaded) == (RuntimeState.UNLOADED, ConnectionState.OFFLINE, False)
  102      assert snap.last_transition is None and snap.error is None
  103  
  104  
  105  def test_booster_lifecycle_loaded_running_loaded():
  106      app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False)
  107      manager = app.state.services.runtime_manager
  108      assert manager.owner_robot_id == "booster_t2"
  109      assert manager.state("booster_t2") == RuntimeState.LOADED  # building the app starts nothing
  110      with TestClient(app, **LOCAL) as client:
  111          snap = client.get("/api/robots/booster_t2/runtime").json()
  112          assert snap["runtime_state"] == "RUNNING" and snap["connection_state"] == "CONNECTED"
  113          assert snap["runtime_owner"] and snap["adapter_attached"] and snap["runtime_loaded"]
  114          assert snap["data_source"] == "MOCK" and snap["execution_mode"] == "MOCK"
  115          assert snap["transport_initialized"] is None  # mock feed: no transport
  116          assert snap["commands_enabled"] is True and snap["physical_commands_enabled"] is False
  117          assert snap["telemetry"]["received"] and not snap["telemetry"]["stale"]
  118          assert snap["last_transition"] is not None
  119      assert manager.state("booster_t2") == RuntimeState.LOADED
  120      messages = [e.message for e in app.state.services.logs.query(limit=50) if e.subsystem == "runtime"]
  121      assert messages == [
  122          "booster_t2 runtime: UNLOADED -> LOADING",
  123          "booster_t2 runtime: LOADING -> LOADED",
  124          "booster_t2 runtime: LOADED -> STARTING",
  125          "booster_t2 runtime: STARTING -> RUNNING",
  126          "booster_t2 runtime: RUNNING -> STOPPING",
  127          "booster_t2 runtime: STOPPING -> LOADED",
  128      ]
  129  
  130  
  131  def test_a_failed_start_is_reported_not_fatal():
  132      class BrokenFeed(FakeRosFeed):
  133          async def start(self):
  134              raise OSError("socket exploded")
  135  
  136      app = create_app(Settings(mock_mode=False), feed=BrokenFeed(), run_background=False)
  137      with TestClient(app, **LOCAL) as client:
  138          snap = client.get("/api/robots/booster_t2/runtime").json()
  139          assert snap["runtime_state"] == "FAILED" and snap["connection_state"] == "ERROR"
  140          assert snap["error"] == "start failed (OSError); see the backend log"  # no raw exception text
  141          response = client.post("/api/robots/booster_t2/teleop/stop")
  142          assert response.status_code == 503
  143          assert response.json()["detail"]["details"] == {"reason": "runtime_failed", "runtime_state": "FAILED"}
  144  
  145  
  146  def test_a_failed_load_frees_the_slot_and_hides_the_exception():
  147      class Exploding(BoosterT2Adapter):
  148          def load_runtime(self, context):
  149              raise ValueError("secret internal detail")
  150  
  151      registry = RobotRegistry([Exploding(), UnitreeR1Adapter()])
  152      manager = RobotRuntimeManager(registry, Settings(), LogService(10))
  153      with pytest.raises(ValueError):
  154          manager.load("booster_t2")
  155      snap = manager.snapshot("booster_t2")
  156      assert snap.runtime_state == RuntimeState.FAILED and manager.owner_robot_id is None
  157      assert "secret" not in snap.error and snap.error == "load failed (ValueError); see the backend log"
  158  
  159  
  160  # ---- Unitree: metadata, missing interface, laziness, policy -------------------------------------
  161  
  162  
  163  def test_unitree_metadata_state_without_a_runtime():
  164      loader = RecordingLoader()
  165      registry = RobotRegistry([BoosterT2Adapter(), unitree(loader)])
  166      app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False, registry=registry)
  167      with TestClient(app, **LOCAL) as client:
  168          snap = client.get("/api/robots/unitree_r1/runtime").json()
  169          client.get("/api/robots/unitree_r1/health")
  170          client.get("/api/health")
  171          client.get("/api/robots/unitree_r1/status")
  172      assert loader.calls == []
  173      assert snap["runtime_state"] == "UNLOADED" and snap["connection_state"] == "OFFLINE"
  174      assert snap["runtime_owner"] is False and snap["transport_initialized"] is False
  175      assert snap["commands_enabled"] is False and snap["command_block_code"] == "ROBOT_COMMAND_TARGET_MISMATCH"  # not active
  176      assert snap["detail"].startswith("Metadata only: this backend process owns the booster_t2 runtime")
  177  
  178  
  179  def test_missing_interface_is_a_clean_unavailable_state():
  180      loader = RecordingLoader(reader_robot_class())
  181      manager, adapter = unitree_manager(loader, interface=None)
  182      assert manager.snapshot("unitree_r1").runtime_state == RuntimeState.UNAVAILABLE  # before any attempt
  183      with pytest.raises(RuntimeUnavailable, match="no network interface configured"):
  184          manager.load("unitree_r1")
  185      snap = manager.snapshot("unitree_r1")
  186      assert snap.runtime_state == RuntimeState.UNAVAILABLE and snap.connection_state == ConnectionState.OFFLINE
  187      assert manager.owner_robot_id is None and loader.calls == [] and not adapter.runtime_loaded
  188  
  189  
  190  def test_one_runtime_per_process_refuses_a_second_robot():
  191      loader = RecordingLoader(reader_robot_class())
  192      registry = RobotRegistry([BoosterT2Adapter(), unitree(loader)])
  193      app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False, registry=registry)
  194      manager = app.state.services.runtime_manager
  195      with pytest.raises(RuntimeOwnershipConflict, match="owns the booster_t2 runtime"):
  196          manager.load("unitree_r1")
  197      assert loader.calls == [] and manager.owner_robot_id == "booster_t2"
  198      assert manager.state("unitree_r1") == RuntimeState.UNLOADED
  199      assert "owns the booster_t2 runtime" in manager.snapshot("unitree_r1").error
  200  
  201  
  202  def test_one_unitree_runtime_construction_at_most():
  203      robot_class = reader_robot_class()
  204      loader = RecordingLoader(robot_class)
  205      manager, adapter = unitree_manager(loader)
  206      threads = [threading.Thread(target=manager.load, args=("unitree_r1",)) for _ in range(8)]
  207      for t in threads:
  208          t.start()
  209      for t in threads:
  210          t.join()
  211      manager.load("unitree_r1")
  212      assert len(robot_class.instances) == 1 and len(loader.calls) == 1
  213      assert manager.owner_robot_id == "unitree_r1" and manager.state("unitree_r1") == RuntimeState.LOADED
  214      assert robot_class.instances[0].arguments == {
  215          "network_interface": TEST_INTERFACE, "enable_commands": False, "initialize_dds": True, "audit_enabled": True,
  216      }
  217  
  218  
  219  # ---- Unitree: state reader boundary, start() never called, no shutdown ---------------------------
  220  
  221  
  222  def test_state_reader_starts_only_with_dds_ownership_and_start_is_never_called():
  223      loader = RecordingLoader(reader_robot_class())
  224      manager, adapter = unitree_manager(loader, dds=False)
  225      manager.load("unitree_r1")
  226      robot = adapter.get_runtime()
  227      assert robot.reader_starts == 0  # loading never starts reception
  228      assert run(manager.start("unitree_r1")) == RuntimeState.LOADED
  229      assert robot.reader_starts == 0
  230      assert "DDS owned by this process" in manager.snapshot("unitree_r1").error
  231  
  232  
  233  def test_state_reader_starts_once_at_the_manager_boundary():
  234      loader = RecordingLoader(reader_robot_class())
  235      manager, adapter = unitree_manager(loader, dds=True)
  236      manager.load("unitree_r1")
  237      robot = adapter.get_runtime()
  238      adapter.runtime_status(), adapter.runtime_evidence(), manager.snapshot("unitree_r1")
  239      assert robot.reader_starts == 0  # status and evidence never start it
  240      assert run(manager.start("unitree_r1")) == RuntimeState.RUNNING
  241      run(manager.start("unitree_r1"))
  242      assert robot.reader_starts == 1
  243      snap = manager.snapshot("unitree_r1")
  244      assert snap.state_reception_started is True and snap.transport_initialized is True
  245      assert snap.connection_state == ConnectionState.CONNECTING  # streams WAITING: no evidence yet
  246      robot.streams = {"lowstate": "OK", "secondary_imu": "OK"}
  247      snap = manager.snapshot("unitree_r1")
  248      assert snap.connection_state == ConnectionState.CONNECTED and snap.telemetry.age_ms == 200
  249      robot.streams = {"lowstate": "STALE", "secondary_imu": "OK"}
  250      assert manager.snapshot("unitree_r1").connection_state == ConnectionState.STALE
  251  
  252  
  253  def test_the_lifecycle_code_never_calls_r1robot_start():
  254      """AST: only start_state_reader() is called on the runtime; never start()."""
  255      import ast
  256      from pathlib import Path
  257  
  258      package = Path(__file__).resolve().parents[1] / "app"
  259      for relative in ("robots/unitree_r1/lifecycle.py", "robots/unitree_r1/adapter.py", "services/runtime_manager.py"):
  260          tree = ast.parse((package / relative).read_text(encoding="utf-8"))
  261          calls = {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
  262          if relative.startswith("robots/unitree_r1"):
  263              assert "start" not in calls, relative
  264      lifecycle = ast.parse((package / "robots/unitree_r1/lifecycle.py").read_text(encoding="utf-8"))
  265      runtime_calls = [n.func.attr for n in ast.walk(lifecycle)
  266                       if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
  267                       and isinstance(n.func.value, ast.Attribute) and n.func.value.attr == "_runtime"]
  268      assert runtime_calls == ["start_state_reader"]
  269      # The real runtime still documents start() as a locomotion command and has no shutdown.
  270      robot = find_class(parse("robot"), "R1Robot")
  271      assert find_method(robot, "start_state_reader")
  272      assert not {"stop", "close", "shutdown", "stop_state_reader"} & {n.name for n in robot.body if hasattr(n, "name")}
  273  
  274  
  275  def test_unitree_no_shutdown_is_represented_not_hidden():
  276      loader = RecordingLoader(reader_robot_class())
  277      manager, adapter = unitree_manager(loader, dds=True)
  278      manager.load("unitree_r1")
  279      run(manager.start("unitree_r1"))
  280      assert run(manager.stop("unitree_r1")) == RuntimeState.RUNNING  # nothing pretends it stopped
  281      snap = manager.snapshot("unitree_r1")
  282      assert snap.releasable is False and "process-global" in snap.release_detail
  283      assert "Held until process exit" in snap.detail
  284      with pytest.raises(RuntimeNotReleasable):
  285          run(manager.release("unitree_r1"))
  286      assert manager.owner_robot_id == "unitree_r1" and adapter.runtime_loaded
  287  
  288  
  289  def test_unitree_without_dds_can_be_released_before_reception():
  290      loader = RecordingLoader(reader_robot_class())
  291      manager, adapter = unitree_manager(loader, dds=False)
  292      manager.load("unitree_r1")
  293      assert manager.snapshot("unitree_r1").releasable is True
  294      run(manager.release("unitree_r1"))
  295      assert manager.owner_robot_id is None and not adapter.runtime_loaded
  296      assert manager.state("unitree_r1") == RuntimeState.UNLOADED
  297  
  298  
  299  # ---- switching ------------------------------------------------------------------------------------
  300  
  301  
  302  @pytest.fixture
  303  def switch_app():
  304      """Booster owns the runtime; a test-only selectable second robot."""
  305      feed = FakeRosFeed()
  306      registry = RobotRegistry([BoosterT2Adapter(), robot_variant("unitree_r1", integration_state="available")])
  307      app = create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry)
  308      with TestClient(app, **LOCAL) as client:
  309          yield client, feed
  310  
  311  
  312  def test_switching_moves_selection_not_runtime_and_sends_nothing(switch_app):
  313      client, feed = switch_app
  314      manager = client.app.state.services.runtime_manager
  315      assert client.post("/api/robots/active/unitree_r1").json()["robot"]["id"] == "unitree_r1"
  316      assert feed.published == []  # no STOP or release sent on the switch
  317      assert manager.owner_robot_id == "booster_t2" and manager.state("booster_t2") == RuntimeState.RUNNING
  318      other = client.get("/api/robots/unitree_r1/runtime").json()
  319      assert other["selected"] and other["runtime_state"] == "UNLOADED" and not other["commands_enabled"]
  320      assert other["error"] is None and other["last_transition"] is None  # no load was even attempted
  321      runtime_log = [e.message for e in client.app.state.services.logs.query(limit=100) if e.subsystem == "runtime"]
  322      assert runtime_log[-1].startswith("Active robot: booster_t2 -> unitree_r1")
  323      assert not any(m.startswith("unitree_r1 runtime") for m in runtime_log)
  324      booster = client.get("/api/robots/booster_t2/runtime").json()
  325      assert not booster["selected"] and booster["command_block_code"] == "ROBOT_COMMAND_TARGET_MISMATCH"
  326      # A STOP addressed to the previous robot is refused, never redirected (G29 stays explicit).
  327      assert client.post("/api/robots/booster_t2/teleop/stop").status_code == 409
  328      assert feed.published == []
  329      assert client.post("/api/robots/active/booster_t2").status_code == 200
  330      assert client.post("/api/robots/booster_t2/teleop/stop").status_code == 200
  331  
  332  
  333  def test_switching_failure_keeps_the_previous_robot(switch_app, monkeypatch):
  334      client, feed = switch_app
  335      registry = client.app.state.services.registry
  336  
  337      def broken(robot_id):
  338          raise RuntimeError("registry write failed")
  339  
  340      monkeypatch.setattr(registry, "select", broken)
  341      response = client.post("/api/robots/active/unitree_r1")
  342      assert response.status_code == 503 and response.json()["detail"]["code"] == "ROBOT_UNAVAILABLE"
  343      assert registry.active().id == "booster_t2"
  344      assert client.post("/api/robots/booster_t2/teleop/stop").status_code == 200  # no switch left open
  345      assert "selection failed" in client.get("/api/robots/unitree_r1/runtime").json()["error"]
  346  
  347  
  348  def test_commands_are_refused_while_switching(switch_app, monkeypatch):
  349      client, feed = switch_app
  350      registry = client.app.state.services.registry
  351      entered, release = threading.Event(), threading.Event()
  352      original = registry.select
  353  
  354      def held_select(robot_id):
  355          entered.set()
  356          assert release.wait(5)
  357          return original(robot_id)
  358  
  359      monkeypatch.setattr(registry, "select", held_select)
  360      switcher = threading.Thread(target=client.post, args=("/api/robots/active/unitree_r1",))
  361      switcher.start()
  362      assert entered.wait(5)
  363      try:
  364          for path, body in (("teleop/stop", None), ("teleop/cmd-vel", {"vx": 0.1}), ("motions/damping/request", {"mode": "dry_run"})):
  365              response = client.post(f"/api/robots/booster_t2/{path}", json=body)
  366              assert response.status_code == 503, path
  367              detail = response.json()["detail"]
  368              assert detail["code"] == "RUNTIME_UNAVAILABLE" and detail["details"]["reason"] == "switching", path
  369          assert client.post("/api/robots/active/booster_t2").status_code == 200  # no-op: still active
  370      finally:
  371          release.set()
  372          switcher.join()
  373      assert feed.published == []
  374      assert registry.active().id == "unitree_r1"
  375  
  376  
  377  # ---- command isolation by lifecycle and connection --------------------------------------------------
  378  
  379  
  380  def test_commands_are_refused_before_the_runtime_runs():
  381      feed = FakeRosFeed()
  382      app = create_app(Settings(mock_mode=False), feed=feed, run_background=False)
  383      client = TestClient(app, **LOCAL)  # no lifespan: the runtime is LOADED, not RUNNING
  384      response = client.post("/api/robots/booster_t2/teleop/stop")
  385      assert response.status_code == 503
  386      assert response.json()["detail"]["details"] == {"reason": "runtime_unavailable", "runtime_state": "LOADED"}
  387      assert feed.published == []
  388  
  389  
  390  def _robot_topics_live(feed):
  391      feed.robot_live()  # robot state topics received and kept fresh (conftest.FakeRosFeed)
  392  
  393  
  394  def test_only_stop_passes_while_connecting(ros_client, ros_feed):
  395      _robot_topics_live(ros_feed)  # robot hop CONNECTED; the ROS hop is still discovering
  396      ros_feed.link = Link(state=LinkState.UNKNOWN, detail="Discovering ROS graph")
  397      refused = ros_client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.1})
  398      assert refused.status_code == 503
  399      assert refused.json()["detail"]["details"] == {"reason": "connecting", "connection_state": "CONNECTING"}
  400      assert ros_client.post("/api/robots/booster_t2/teleop/stop").status_code == 200
  401      assert ros_feed.published[0] == ("cmd_vel", 0.0, 0.0, 0.0)  # STOP only, nothing else
  402  
  403  
  404  def test_booster_commands_unchanged_when_running_and_connected(live_ros_client, ros_feed):
  405      assert live_ros_client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.1}).status_code == 200
  406      assert ros_feed.published == [("cmd_vel", 0.1, 0.0, 0.0)]
  407  
  408  
  409  # ---- isolation between robots -----------------------------------------------------------------
  410  
  411  
  412  def test_unitree_reads_never_touch_the_booster_runtime(mock_client, monkeypatch):
  413      calls = []
  414      original = StatusService.snapshot
  415      monkeypatch.setattr(StatusService, "snapshot", lambda self: calls.append(1) or original(self))
  416      for url in ("/api/robots/unitree_r1/runtime", "/api/robots/unitree_r1/health", "/api/robots/unitree_r1/status"):
  417          assert mock_client.get(url).status_code == 200, url
  418      assert calls == []
  419  
  420  
  421  def test_booster_requests_never_build_a_unitree_runtime():
  422      loader = RecordingLoader()
  423      registry = RobotRegistry([BoosterT2Adapter(), unitree(loader)])
  424      app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False, registry=registry)
  425      with TestClient(app, **LOCAL) as client:
  426          for url in ("/api/robots/booster_t2/runtime", "/api/robots/booster_t2/health", "/api/health", "/api/status"):
  427              assert client.get(url).status_code == 200, url
  428          client.post("/api/robots/booster_t2/teleop/stop")
  429          client.post("/api/robots/active/booster_t2")
  430      assert loader.calls == []
  431  
  432  
  433  def test_no_environment_setting_enables_physical_commands(monkeypatch):
  434      for name in ("DASHBOARD_UNITREE_R1_INTERFACE", "DASHBOARD_UNITREE_R1_INITIALIZE_DDS"):
  435          monkeypatch.setenv(name, "eth9" if name.endswith("INTERFACE") else "true")
  436      app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False)
  437      with TestClient(app, **LOCAL) as client:
  438          for robot_id in ("booster_t2", "unitree_r1"):
  439              assert client.get(f"/api/robots/{robot_id}/runtime").json()["physical_commands_enabled"] is False
  440          assert client.app.state.services.registry.adapter("unitree_r1").command_execution_enabled is False
  441          assert client.app.state.services.registry.adapter("unitree_r1").runtime_loaded is False
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 10: RobotRuntimeManager (runtime / connection lifecycle). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Booster runs through the real container and lifespan. Unitree uses the real | Statement / continuation | Contributes Booster runs through the real container and lifespan. Unitree uses the real to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | UnitreeR1Adapter and factory with the real R1Robot signature (Stage 09 | Statement / continuation | Contributes UnitreeR1Adapter and factory with the real R1Robot signature (Stage 09 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | contract stand-in) plus the real read-path members: R1Robot.start() is a | Statement / continuation | Contributes contract stand-in) plus the real read-path members: R1Robot.start() is a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | locomotion command and fails the test if anything calls it. | Statement / continuation | Contributes locomotion command and fails the test if anything calls it. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | import asyncio | Python import | import asyncio | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.models.runtime import ConnectionState, RuntimeState, worst_connection | Python import | from app.models.runtime import ConnectionState, RuntimeState, worst_connection | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from app.models.status import Link, LinkState | Python import | from app.models.status import Link, LinkState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.robots.booster_t2.status_service import StatusService | Python import | from app.robots.booster_t2.status_service import StatusService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from app.robots.paths import RuntimeNotReleasable, RuntimeUnavailable | Python import | from app.robots.paths import RuntimeNotReleasable, RuntimeUnavailable | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from app.robots.unitree_r1 import UnitreeR1Adapter, UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory | Python import | from app.robots.unitree_r1 import UnitreeR1Adapter, UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.services.runtime_manager import RobotRuntimeManager, RuntimeOwnershipConflict | Python import | from app.services.runtime_manager import RobotRuntimeManager, RuntimeOwnershipConflict | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from tests.conftest import LOCAL, FakeRosFeed, robot_variant | Python import | from tests.conftest import LOCAL, FakeRosFeed, robot_variant | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from tests.unitree_contract import RecordingLoader, contract_robot_class, find_class, find_method, parse | Python import | from tests.unitree_contract import RecordingLoader, contract_robot_class, find_class, find_method, parse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | TEST_INTERFACE = "r1test0" | Assignment / annotation | Updates TEST_INTERFACE from 'r1test0'. | Evaluated in module / file scope; state changes may affect later calls. | TEST_INTERFACE |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | def reader_robot_class(): | Function definition | Binds reader_robot_class with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | reader_robot_class |
| 35 | """Real-signature R1Robot stand-in with the real read-path members.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 36 | base = contract_robot_class() | Assignment / annotation | Updates base from contract_robot_class(). | Evaluated in reader_robot_class; state changes may affect later calls. | base |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | class ReaderR1Robot(base):  # type: ignore[misc, valid-type] | Class definition | Binds ReaderR1Robot with bases base. | Class body is evaluated when the definition is reached. | ReaderR1Robot |
| 39 | def __init__(self, *args, **kwargs): | Function definition | Binds __init__ with arguments self, *args, **kwargs . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 40 | super().__init__(*args, **kwargs) | Function or method call | Applies super().__init__ to *args. | Runs when reader_robot_class.ReaderR1Robot.__init__ reaches the expression. | super().__init__ |
| 41 | self.initialize_dds = bool(self.arguments["initialize_dds"]) | Assignment / annotation | Updates self.initialize_dds from bool(self.arguments['initialize_dds']). | Evaluated in reader_robot_class.ReaderR1Robot.__init__; state changes may affect later calls. | self.initialize_dds |
| 42 | self.state_started = False | Assignment / annotation | Updates self.state_started from False. | Evaluated in reader_robot_class.ReaderR1Robot.__init__; state changes may affect later calls. | self.state_started |
| 43 | self.reader_starts = 0 | Assignment / annotation | Updates self.reader_starts from 0. | Evaluated in reader_robot_class.ReaderR1Robot.__init__; state changes may affect later calls. | self.reader_starts |
| 44 | self.streams = {"lowstate": "WAITING", "secondary_imu": "WAITING"} | Assignment / annotation | Updates self.streams from {'lowstate': 'WAITING', 'secondary_imu': 'WAITING'}. | Evaluated in reader_robot_class.ReaderR1Robot.__init__; state changes may affect later calls. | self.streams |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | def start_state_reader(self): | Function definition | Binds start_state_reader with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | start_state_reader |
| 47 | if self.state_started: | Conditional | Checks self.state_started. | Only the matching branch executes in reader_robot_class.ReaderR1Robot.start_state_reader. | Branch body |
| 48 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 49 | self.reader_starts += 1 | Assignment / annotation | Updates self.reader_starts from 1. | Evaluated in reader_robot_class.ReaderR1Robot.start_state_reader; state changes may affect later calls. | self.reader_starts |
| 50 | self.state_started = True | Assignment / annotation | Updates self.state_started from True. | Evaluated in reader_robot_class.ReaderR1Robot.start_state_reader; state changes may affect later calls. | self.state_started |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | def get_stream_health(self): | Function definition | Binds get_stream_health with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | get_stream_health |
| 53 | return { | Return | Exits with {key: {'topic': key, 'count': 0 if status == 'WAITING' else 10, 'status': status, 'age_sec': None if status == 'WAITING' else 0.2 if status == '…. | Control and any result return to the caller. | Caller |
| 54 | key: {"topic": key, "count": 0 if status == "WAITING" else 10, "status": status, | Statement / continuation | Contributes key: {"topic": key, "count": 0 if status == "WAITING" else 10, "status": status, to the surrounding expression, declaration or configuration. | Interpreted in reader_robot_class.ReaderR1Robot.get_stream_health; effects depend on adjacent lines. | Enclosing construct |
| 55 | "age_sec": None if status == "WAITING" else (0.2 if status == "OK" else 3.0), | Statement / continuation | Contributes "age_sec": None if status == "WAITING" else (0.2 if status == "OK" else 3.0), to the surrounding expression, declaration or configuration. | Interpreted in reader_robot_class.ReaderR1Robot.get_stream_health; effects depend on adjacent lines. | Enclosing construct |
| 56 | "timeout_sec": 1.0, "average_hz": 0.0, "rolling_hz": 0.0} | Statement / continuation | Contributes "timeout_sec": 1.0, "average_hz": 0.0, "rolling_hz": 0.0} to the surrounding expression, declaration or configuration. | Interpreted in reader_robot_class.ReaderR1Robot.get_stream_health; effects depend on adjacent lines. | Enclosing construct |
| 57 | for key, status in self.streams.items() | Function or method call | Applies self.streams.items to the configured arguments. | Runs when reader_robot_class.ReaderR1Robot.get_stream_health reaches the expression. | self.streams.items |
| 58 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | def start(self):  # R1Robot.start() is a locomotion command | Function definition | Binds start with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | start |
| 61 | raise AssertionError("R1Robot.start() must never be called by the dashboard") | Exception | Raises AssertionError('R1Robot.start() must never be called by the dashboard'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | return ReaderR1Robot | Return | Exits with ReaderR1Robot. | Control and any result return to the caller. | Caller |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | def unitree(loader, *, interface=TEST_INTERFACE, dds=True): | Function definition | Binds unitree with arguments loader, *, interface=TEST_INTERFACE, dds=True . | Defines the callable during module or class initialization; body runs on invocation. | unitree |
| 67 | config = UnitreeR1RuntimeConfig(network_interface=interface, initialize_dds=dds) | Assignment / annotation | Updates config from UnitreeR1RuntimeConfig(network_interface=interface, initialize_dds=dds). | Evaluated in unitree; state changes may affect later calls. | config |
| 68 | return UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=config, robot_class_loader=loader)) | Return | Exits with UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=config, robot_class_loader=loader)). | Control and any result return to the caller. | Caller |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | def unitree_manager(loader, **config): | Function definition | Binds unitree_manager with arguments loader, **config . | Defines the callable during module or class initialization; body runs on invocation. | unitree_manager |
| 72 | """A process whose runtime slot is free (no Booster loaded).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 73 | adapter = unitree(loader, **config) | Assignment / annotation | Updates adapter from unitree(loader, **config). | Evaluated in unitree_manager; state changes may affect later calls. | adapter |
| 74 | registry = RobotRegistry([BoosterT2Adapter(), adapter]) | Assignment / annotation | Updates registry from RobotRegistry([BoosterT2Adapter(), adapter]). | Evaluated in unitree_manager; state changes may affect later calls. | registry |
| 75 | return RobotRuntimeManager(registry, Settings(), LogService(100)), adapter | Return | Exits with (RobotRuntimeManager(registry, Settings(), LogService(100)), adapter). | Control and any result return to the caller. | Caller |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | def run(coro): | Function definition | Binds run with arguments coro . | Defines the callable during module or class initialization; body runs on invocation. | run |
| 79 | return asyncio.run(coro) | API call | Invokes asyncio.run with the resolved arguments. | coro. Runs in run. | asyncio.run |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | # ---- model ------------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | def test_connection_precedence_is_the_stage01_order(): | Function definition | Binds test_connection_precedence_is_the_stage01_order with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_connection_precedence_is_the_stage01_order |
| 86 | C = ConnectionState | Assignment / annotation | Updates C from ConnectionState. | Evaluated in test_connection_precedence_is_the_stage01_order; state changes may affect later calls. | C |
| 87 | assert worst_connection([C.CONNECTED, C.STALE, C.DEGRADED]) == C.STALE | Assertion | Checks worst_connection([C.CONNECTED, C.STALE, C.DEGRADED]) == C.STALE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 88 | assert worst_connection([C.CONNECTING, C.OFFLINE]) == C.OFFLINE | Assertion | Checks worst_connection([C.CONNECTING, C.OFFLINE]) == C.OFFLINE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 89 | assert worst_connection([C.OFFLINE, C.ERROR]) == C.ERROR | Assertion | Checks worst_connection([C.OFFLINE, C.ERROR]) == C.ERROR. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 90 | assert worst_connection([]) == C.OFFLINE | Assertion | Checks worst_connection([]) == C.OFFLINE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | # ---- initial state and Booster lifecycle ------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | def test_initial_state_before_any_load(): | Function definition | Binds test_initial_state_before_any_load with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_initial_state_before_any_load |
| 97 | manager = RobotRuntimeManager(RobotRegistry(), Settings(), LogService(10)) | Assignment / annotation | Updates manager from RobotRuntimeManager(RobotRegistry(), Settings(), LogService(10)). | Evaluated in test_initial_state_before_any_load; state changes may affect later calls. | manager |
| 98 | assert manager.owner_robot_id is None | Assertion | Checks manager.owner_robot_id is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 99 | assert manager.state("booster_t2") == RuntimeState.UNLOADED | Assertion | Checks manager.state('booster_t2') == RuntimeState.UNLOADED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 100 | snap = manager.snapshot("booster_t2") | Assignment / annotation | Updates snap from manager.snapshot('booster_t2'). | Evaluated in test_initial_state_before_any_load; state changes may affect later calls. | snap |
| 101 | assert (snap.runtime_state, snap.connection_state, snap.runtime_loaded) == (RuntimeState.UNLOADED, ConnectionState.OFFLINE, False) | Assertion | Checks (snap.runtime_state, snap.connection_state, snap.runtime_loaded) == (RuntimeState.UNLOADED, ConnectionState.OFFLINE, False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 102 | assert snap.last_transition is None and snap.error is None | Assertion | Checks snap.last_transition is None and snap.error is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | def test_booster_lifecycle_loaded_running_loaded(): | Function definition | Binds test_booster_lifecycle_loaded_running_loaded with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_lifecycle_loaded_running_loaded |
| 106 | app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=True, mock_scenario='idle'), run_background=False). | Evaluated in test_booster_lifecycle_loaded_running_loaded; state changes may affect later calls. | app |
| 107 | manager = app.state.services.runtime_manager | Assignment / annotation | Updates manager from app.state.services.runtime_manager. | Evaluated in test_booster_lifecycle_loaded_running_loaded; state changes may affect later calls. | manager |
| 108 | assert manager.owner_robot_id == "booster_t2" | Assertion | Checks manager.owner_robot_id == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 109 | assert manager.state("booster_t2") == RuntimeState.LOADED  # building the app starts nothing | Assertion | Checks manager.state('booster_t2') == RuntimeState.LOADED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 110 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 111 | snap = client.get("/api/robots/booster_t2/runtime").json() | Assignment / annotation | Updates snap from client.get('/api/robots/booster_t2/runtime').json(). | Evaluated in test_booster_lifecycle_loaded_running_loaded; state changes may affect later calls. | snap |
| 112 | assert snap["runtime_state"] == "RUNNING" and snap["connection_state"] == "CONNECTED" | Assertion | Checks snap['runtime_state'] == 'RUNNING' and snap['connection_state'] == 'CONNECTED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 113 | assert snap["runtime_owner"] and snap["adapter_attached"] and snap["runtime_loaded"] | Assertion | Checks snap['runtime_owner'] and snap['adapter_attached'] and snap['runtime_loaded']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 114 | assert snap["data_source"] == "MOCK" and snap["execution_mode"] == "MOCK" | Assertion | Checks snap['data_source'] == 'MOCK' and snap['execution_mode'] == 'MOCK'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 115 | assert snap["transport_initialized"] is None  # mock feed: no transport | Assertion | Checks snap['transport_initialized'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 116 | assert snap["commands_enabled"] is True and snap["physical_commands_enabled"] is False | Assertion | Checks snap['commands_enabled'] is True and snap['physical_commands_enabled'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 117 | assert snap["telemetry"]["received"] and not snap["telemetry"]["stale"] | Assertion | Checks snap['telemetry']['received'] and (not snap['telemetry']['stale']). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 118 | assert snap["last_transition"] is not None | Assertion | Checks snap['last_transition'] is not None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 119 | assert manager.state("booster_t2") == RuntimeState.LOADED | Assertion | Checks manager.state('booster_t2') == RuntimeState.LOADED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 120 | messages = [e.message for e in app.state.services.logs.query(limit=50) if e.subsystem == "runtime"] | Assignment / annotation | Updates messages from [e.message for e in app.state.services.logs.query(limit=50) if e.subsystem == 'runtime']. | Evaluated in test_booster_lifecycle_loaded_running_loaded; state changes may affect later calls. | messages |
| 121 | assert messages == [ | Assertion | Checks messages == ['booster_t2 runtime: UNLOADED -&gt; LOADING', 'booster_t2 runtime: LOADING -&gt; LOADED', 'booster_t2 runtime: LOADED -&gt; STARTING', 'booster_t…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 122 | "booster_t2 runtime: UNLOADED -&gt; LOADING", | Statement / continuation | Contributes "booster_t2 runtime: UNLOADED -&gt; LOADING", to the surrounding expression, declaration or configuration. | Interpreted in test_booster_lifecycle_loaded_running_loaded; effects depend on adjacent lines. | Enclosing construct |
| 123 | "booster_t2 runtime: LOADING -&gt; LOADED", | Statement / continuation | Contributes "booster_t2 runtime: LOADING -&gt; LOADED", to the surrounding expression, declaration or configuration. | Interpreted in test_booster_lifecycle_loaded_running_loaded; effects depend on adjacent lines. | Enclosing construct |
| 124 | "booster_t2 runtime: LOADED -&gt; STARTING", | Statement / continuation | Contributes "booster_t2 runtime: LOADED -&gt; STARTING", to the surrounding expression, declaration or configuration. | Interpreted in test_booster_lifecycle_loaded_running_loaded; effects depend on adjacent lines. | Enclosing construct |
| 125 | "booster_t2 runtime: STARTING -&gt; RUNNING", | Statement / continuation | Contributes "booster_t2 runtime: STARTING -&gt; RUNNING", to the surrounding expression, declaration or configuration. | Interpreted in test_booster_lifecycle_loaded_running_loaded; effects depend on adjacent lines. | Enclosing construct |
| 126 | "booster_t2 runtime: RUNNING -&gt; STOPPING", | Statement / continuation | Contributes "booster_t2 runtime: RUNNING -&gt; STOPPING", to the surrounding expression, declaration or configuration. | Interpreted in test_booster_lifecycle_loaded_running_loaded; effects depend on adjacent lines. | Enclosing construct |
| 127 | "booster_t2 runtime: STOPPING -&gt; LOADED", | Statement / continuation | Contributes "booster_t2 runtime: STOPPING -&gt; LOADED", to the surrounding expression, declaration or configuration. | Interpreted in test_booster_lifecycle_loaded_running_loaded; effects depend on adjacent lines. | Enclosing construct |
| 128 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | def test_a_failed_start_is_reported_not_fatal(): | Function definition | Binds test_a_failed_start_is_reported_not_fatal with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_failed_start_is_reported_not_fatal |
| 132 | class BrokenFeed(FakeRosFeed): | Class definition | Binds BrokenFeed with bases FakeRosFeed. | Class body is evaluated when the definition is reached. | BrokenFeed |
| 133 | async def start(self): | Asynchronous function | Binds start with arguments self . | Body runs when called; await points may yield to the event loop. | start |
| 134 | raise OSError("socket exploded") | Exception | Raises OSError('socket exploded'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | app = create_app(Settings(mock_mode=False), feed=BrokenFeed(), run_background=False) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=False), feed=BrokenFeed(), run_background=False). | Evaluated in test_a_failed_start_is_reported_not_fatal; state changes may affect later calls. | app |
| 137 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 138 | snap = client.get("/api/robots/booster_t2/runtime").json() | Assignment / annotation | Updates snap from client.get('/api/robots/booster_t2/runtime').json(). | Evaluated in test_a_failed_start_is_reported_not_fatal; state changes may affect later calls. | snap |
| 139 | assert snap["runtime_state"] == "FAILED" and snap["connection_state"] == "ERROR" | Assertion | Checks snap['runtime_state'] == 'FAILED' and snap['connection_state'] == 'ERROR'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 140 | assert snap["error"] == "start failed (OSError); see the backend log"  # no raw exception text | Assertion | Checks snap['error'] == 'start failed (OSError); see the backend log'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 141 | response = client.post("/api/robots/booster_t2/teleop/stop") | Assignment / annotation | Updates response from client.post('/api/robots/booster_t2/teleop/stop'). | Evaluated in test_a_failed_start_is_reported_not_fatal; state changes may affect later calls. | response |
| 142 | assert response.status_code == 503 | Assertion | Checks response.status_code == 503. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 143 | assert response.json()["detail"]["details"] == {"reason": "runtime_failed", "runtime_state": "FAILED"} | Assertion | Checks response.json()['detail']['details'] == {'reason': 'runtime_failed', 'runtime_state': 'FAILED'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | def test_a_failed_load_frees_the_slot_and_hides_the_exception(): | Function definition | Binds test_a_failed_load_frees_the_slot_and_hides_the_exception with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_failed_load_frees_the_slot_and_hides_the_exception |
| 147 | class Exploding(BoosterT2Adapter): | Class definition | Binds Exploding with bases BoosterT2Adapter. | Class body is evaluated when the definition is reached. | Exploding |
| 148 | def load_runtime(self, context): | Function definition | Binds load_runtime with arguments self, context . | Defines the callable during module or class initialization; body runs on invocation. | load_runtime |
| 149 | raise ValueError("secret internal detail") | Exception | Raises ValueError('secret internal detail'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | registry = RobotRegistry([Exploding(), UnitreeR1Adapter()]) | Assignment / annotation | Updates registry from RobotRegistry([Exploding(), UnitreeR1Adapter()]). | Evaluated in test_a_failed_load_frees_the_slot_and_hides_the_exception; state changes may affect later calls. | registry |
| 152 | manager = RobotRuntimeManager(registry, Settings(), LogService(10)) | Assignment / annotation | Updates manager from RobotRuntimeManager(registry, Settings(), LogService(10)). | Evaluated in test_a_failed_load_frees_the_slot_and_hides_the_exception; state changes may affect later calls. | manager |
| 153 | with pytest.raises(ValueError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 154 | manager.load("booster_t2") | Function or method call | Applies manager.load to 'booster_t2'. | Runs when test_a_failed_load_frees_the_slot_and_hides_the_exception reaches the expression. | manager.load |
| 155 | snap = manager.snapshot("booster_t2") | Assignment / annotation | Updates snap from manager.snapshot('booster_t2'). | Evaluated in test_a_failed_load_frees_the_slot_and_hides_the_exception; state changes may affect later calls. | snap |
| 156 | assert snap.runtime_state == RuntimeState.FAILED and manager.owner_robot_id is None | Assertion | Checks snap.runtime_state == RuntimeState.FAILED and manager.owner_robot_id is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 157 | assert "secret" not in snap.error and snap.error == "load failed (ValueError); see the backend log" | Assertion | Checks 'secret' not in snap.error and snap.error == 'load failed (ValueError); see the backend log'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | # ---- Unitree: metadata, missing interface, laziness, policy ------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | def test_unitree_metadata_state_without_a_runtime(): | Function definition | Binds test_unitree_metadata_state_without_a_runtime with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_metadata_state_without_a_runtime |
| 164 | loader = RecordingLoader() | Assignment / annotation | Updates loader from RecordingLoader(). | Evaluated in test_unitree_metadata_state_without_a_runtime; state changes may affect later calls. | loader |
| 165 | registry = RobotRegistry([BoosterT2Adapter(), unitree(loader)]) | Assignment / annotation | Updates registry from RobotRegistry([BoosterT2Adapter(), unitree(loader)]). | Evaluated in test_unitree_metadata_state_without_a_runtime; state changes may affect later calls. | registry |
| 166 | app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False, registry=registry) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=True, mock_scenario='idle'), run_background=False, registry=registry). | Evaluated in test_unitree_metadata_state_without_a_runtime; state changes may affect later calls. | app |
| 167 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 168 | snap = client.get("/api/robots/unitree_r1/runtime").json() | Assignment / annotation | Updates snap from client.get('/api/robots/unitree_r1/runtime').json(). | Evaluated in test_unitree_metadata_state_without_a_runtime; state changes may affect later calls. | snap |
| 169 | client.get("/api/robots/unitree_r1/health") | Function or method call | Applies client.get to '/api/robots/unitree_r1/health'. | Runs when test_unitree_metadata_state_without_a_runtime reaches the expression. | client.get |
| 170 | client.get("/api/health") | Function or method call | Applies client.get to '/api/health'. | Runs when test_unitree_metadata_state_without_a_runtime reaches the expression. | client.get |
| 171 | client.get("/api/robots/unitree_r1/status") | Function or method call | Applies client.get to '/api/robots/unitree_r1/status'. | Runs when test_unitree_metadata_state_without_a_runtime reaches the expression. | client.get |
| 172 | assert loader.calls == [] | Assertion | Checks loader.calls == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 173 | assert snap["runtime_state"] == "UNLOADED" and snap["connection_state"] == "OFFLINE" | Assertion | Checks snap['runtime_state'] == 'UNLOADED' and snap['connection_state'] == 'OFFLINE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 174 | assert snap["runtime_owner"] is False and snap["transport_initialized"] is False | Assertion | Checks snap['runtime_owner'] is False and snap['transport_initialized'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 175 | assert snap["commands_enabled"] is False and snap["command_block_code"] == "ROBOT_COMMAND_TARGET_MISMATCH"  # not active | Assertion | Checks snap['commands_enabled'] is False and snap['command_block_code'] == 'ROBOT_COMMAND_TARGET_MISMATCH'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 176 | assert snap["detail"].startswith("Metadata only: this backend process owns the booster_t2 runtime") | Assertion | Checks snap['detail'].startswith('Metadata only: this backend process owns the booster_t2 runtime'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | def test_missing_interface_is_a_clean_unavailable_state(): | Function definition | Binds test_missing_interface_is_a_clean_unavailable_state with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_missing_interface_is_a_clean_unavailable_state |
| 180 | loader = RecordingLoader(reader_robot_class()) | Assignment / annotation | Updates loader from RecordingLoader(reader_robot_class()). | Evaluated in test_missing_interface_is_a_clean_unavailable_state; state changes may affect later calls. | loader |
| 181 | manager, adapter = unitree_manager(loader, interface=None) | Assignment / annotation | Updates (manager, adapter) from unitree_manager(loader, interface=None). | Evaluated in test_missing_interface_is_a_clean_unavailable_state; state changes may affect later calls. | (manager, adapter) |
| 182 | assert manager.snapshot("unitree_r1").runtime_state == RuntimeState.UNAVAILABLE  # before any attempt | Assertion | Checks manager.snapshot('unitree_r1').runtime_state == RuntimeState.UNAVAILABLE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 183 | with pytest.raises(RuntimeUnavailable, match="no network interface configured"): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 184 | manager.load("unitree_r1") | Function or method call | Applies manager.load to 'unitree_r1'. | Runs when test_missing_interface_is_a_clean_unavailable_state reaches the expression. | manager.load |
| 185 | snap = manager.snapshot("unitree_r1") | Assignment / annotation | Updates snap from manager.snapshot('unitree_r1'). | Evaluated in test_missing_interface_is_a_clean_unavailable_state; state changes may affect later calls. | snap |
| 186 | assert snap.runtime_state == RuntimeState.UNAVAILABLE and snap.connection_state == ConnectionState.OFFLINE | Assertion | Checks snap.runtime_state == RuntimeState.UNAVAILABLE and snap.connection_state == ConnectionState.OFFLINE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 187 | assert manager.owner_robot_id is None and loader.calls == [] and not adapter.runtime_loaded | Assertion | Checks manager.owner_robot_id is None and loader.calls == [] and (not adapter.runtime_loaded). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | def test_one_runtime_per_process_refuses_a_second_robot(): | Function definition | Binds test_one_runtime_per_process_refuses_a_second_robot with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_one_runtime_per_process_refuses_a_second_robot |
| 191 | loader = RecordingLoader(reader_robot_class()) | Assignment / annotation | Updates loader from RecordingLoader(reader_robot_class()). | Evaluated in test_one_runtime_per_process_refuses_a_second_robot; state changes may affect later calls. | loader |
| 192 | registry = RobotRegistry([BoosterT2Adapter(), unitree(loader)]) | Assignment / annotation | Updates registry from RobotRegistry([BoosterT2Adapter(), unitree(loader)]). | Evaluated in test_one_runtime_per_process_refuses_a_second_robot; state changes may affect later calls. | registry |
| 193 | app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False, registry=registry) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=True, mock_scenario='idle'), run_background=False, registry=registry). | Evaluated in test_one_runtime_per_process_refuses_a_second_robot; state changes may affect later calls. | app |
| 194 | manager = app.state.services.runtime_manager | Assignment / annotation | Updates manager from app.state.services.runtime_manager. | Evaluated in test_one_runtime_per_process_refuses_a_second_robot; state changes may affect later calls. | manager |
| 195 | with pytest.raises(RuntimeOwnershipConflict, match="owns the booster_t2 runtime"): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 196 | manager.load("unitree_r1") | Function or method call | Applies manager.load to 'unitree_r1'. | Runs when test_one_runtime_per_process_refuses_a_second_robot reaches the expression. | manager.load |
| 197 | assert loader.calls == [] and manager.owner_robot_id == "booster_t2" | Assertion | Checks loader.calls == [] and manager.owner_robot_id == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 198 | assert manager.state("unitree_r1") == RuntimeState.UNLOADED | Assertion | Checks manager.state('unitree_r1') == RuntimeState.UNLOADED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 199 | assert "owns the booster_t2 runtime" in manager.snapshot("unitree_r1").error | Assertion | Checks 'owns the booster_t2 runtime' in manager.snapshot('unitree_r1').error. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | def test_one_unitree_runtime_construction_at_most(): | Function definition | Binds test_one_unitree_runtime_construction_at_most with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_one_unitree_runtime_construction_at_most |
| 203 | robot_class = reader_robot_class() | Assignment / annotation | Updates robot_class from reader_robot_class(). | Evaluated in test_one_unitree_runtime_construction_at_most; state changes may affect later calls. | robot_class |
| 204 | loader = RecordingLoader(robot_class) | Assignment / annotation | Updates loader from RecordingLoader(robot_class). | Evaluated in test_one_unitree_runtime_construction_at_most; state changes may affect later calls. | loader |
| 205 | manager, adapter = unitree_manager(loader) | Assignment / annotation | Updates (manager, adapter) from unitree_manager(loader). | Evaluated in test_one_unitree_runtime_construction_at_most; state changes may affect later calls. | (manager, adapter) |
| 206 | threads = [threading.Thread(target=manager.load, args=("unitree_r1",)) for _ in range(8)] | Assignment / annotation | Updates threads from [threading.Thread(target=manager.load, args=('unitree_r1',)) for _ in range(8)]. | Evaluated in test_one_unitree_runtime_construction_at_most; state changes may affect later calls. | threads |
| 207 | for t in threads: | Iteration | Binds t for members of threads. | Repeats the enclosed operations in test_one_unitree_runtime_construction_at_most. | Loop body |
| 208 | t.start() | Function or method call | Applies t.start to the configured arguments. | Runs when test_one_unitree_runtime_construction_at_most reaches the expression. | t.start |
| 209 | for t in threads: | Iteration | Binds t for members of threads. | Repeats the enclosed operations in test_one_unitree_runtime_construction_at_most. | Loop body |
| 210 | t.join() | Function or method call | Applies t.join to the configured arguments. | Runs when test_one_unitree_runtime_construction_at_most reaches the expression. | t.join |
| 211 | manager.load("unitree_r1") | Function or method call | Applies manager.load to 'unitree_r1'. | Runs when test_one_unitree_runtime_construction_at_most reaches the expression. | manager.load |
| 212 | assert len(robot_class.instances) == 1 and len(loader.calls) == 1 | Assertion | Checks len(robot_class.instances) == 1 and len(loader.calls) == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 213 | assert manager.owner_robot_id == "unitree_r1" and manager.state("unitree_r1") == RuntimeState.LOADED | Assertion | Checks manager.owner_robot_id == 'unitree_r1' and manager.state('unitree_r1') == RuntimeState.LOADED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 214 | assert robot_class.instances[0].arguments == { | Assertion | Checks robot_class.instances[0].arguments == {'network_interface': TEST_INTERFACE, 'enable_commands': False, 'initialize_dds': True, 'audit_enabled': True}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 215 | "network_interface": TEST_INTERFACE, "enable_commands": False, "initialize_dds": True, "audit_enabled": True, | Statement / continuation | Contributes "network_interface": TEST_INTERFACE, "enable_commands": False, "initialize_dds": True, "audit_enabled": True, to the surrounding expression, declaration or configuration. | Interpreted in test_one_unitree_runtime_construction_at_most; effects depend on adjacent lines. | Enclosing construct |
| 216 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 | # ---- Unitree: state reader boundary, start() never called, no shutdown --------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | def test_state_reader_starts_only_with_dds_ownership_and_start_is_never_called(): | Function definition | Binds test_state_reader_starts_only_with_dds_ownership_and_start_is_never_called with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_state_reader_starts_only_with_dds_ownership_and_start_is_never_called |
| 223 | loader = RecordingLoader(reader_robot_class()) | Assignment / annotation | Updates loader from RecordingLoader(reader_robot_class()). | Evaluated in test_state_reader_starts_only_with_dds_ownership_and_start_is_never_called; state changes may affect later calls. | loader |
| 224 | manager, adapter = unitree_manager(loader, dds=False) | Assignment / annotation | Updates (manager, adapter) from unitree_manager(loader, dds=False). | Evaluated in test_state_reader_starts_only_with_dds_ownership_and_start_is_never_called; state changes may affect later calls. | (manager, adapter) |
| 225 | manager.load("unitree_r1") | Function or method call | Applies manager.load to 'unitree_r1'. | Runs when test_state_reader_starts_only_with_dds_ownership_and_start_is_never_called reaches the expression. | manager.load |
| 226 | robot = adapter.get_runtime() | Assignment / annotation | Updates robot from adapter.get_runtime(). | Evaluated in test_state_reader_starts_only_with_dds_ownership_and_start_is_never_called; state changes may affect later calls. | robot |
| 227 | assert robot.reader_starts == 0  # loading never starts reception | Assertion | Checks robot.reader_starts == 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 228 | assert run(manager.start("unitree_r1")) == RuntimeState.LOADED | Assertion | Checks run(manager.start('unitree_r1')) == RuntimeState.LOADED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 229 | assert robot.reader_starts == 0 | Assertion | Checks robot.reader_starts == 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 230 | assert "DDS owned by this process" in manager.snapshot("unitree_r1").error | Assertion | Checks 'DDS owned by this process' in manager.snapshot('unitree_r1').error. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | def test_state_reader_starts_once_at_the_manager_boundary(): | Function definition | Binds test_state_reader_starts_once_at_the_manager_boundary with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_state_reader_starts_once_at_the_manager_boundary |
| 234 | loader = RecordingLoader(reader_robot_class()) | Assignment / annotation | Updates loader from RecordingLoader(reader_robot_class()). | Evaluated in test_state_reader_starts_once_at_the_manager_boundary; state changes may affect later calls. | loader |
| 235 | manager, adapter = unitree_manager(loader, dds=True) | Assignment / annotation | Updates (manager, adapter) from unitree_manager(loader, dds=True). | Evaluated in test_state_reader_starts_once_at_the_manager_boundary; state changes may affect later calls. | (manager, adapter) |
| 236 | manager.load("unitree_r1") | Function or method call | Applies manager.load to 'unitree_r1'. | Runs when test_state_reader_starts_once_at_the_manager_boundary reaches the expression. | manager.load |
| 237 | robot = adapter.get_runtime() | Assignment / annotation | Updates robot from adapter.get_runtime(). | Evaluated in test_state_reader_starts_once_at_the_manager_boundary; state changes may affect later calls. | robot |
| 238 | adapter.runtime_status(), adapter.runtime_evidence(), manager.snapshot("unitree_r1") | Function or method call | Applies adapter.runtime_status to the configured arguments. | Runs when test_state_reader_starts_once_at_the_manager_boundary reaches the expression. | adapter.runtime_status |
| 239 | assert robot.reader_starts == 0  # status and evidence never start it | Assertion | Checks robot.reader_starts == 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 240 | assert run(manager.start("unitree_r1")) == RuntimeState.RUNNING | Assertion | Checks run(manager.start('unitree_r1')) == RuntimeState.RUNNING. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 241 | run(manager.start("unitree_r1")) | Function or method call | Applies run to manager.start('unitree_r1'). | Runs when test_state_reader_starts_once_at_the_manager_boundary reaches the expression. | run |
| 242 | assert robot.reader_starts == 1 | Assertion | Checks robot.reader_starts == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 243 | snap = manager.snapshot("unitree_r1") | Assignment / annotation | Updates snap from manager.snapshot('unitree_r1'). | Evaluated in test_state_reader_starts_once_at_the_manager_boundary; state changes may affect later calls. | snap |
| 244 | assert snap.state_reception_started is True and snap.transport_initialized is True | Assertion | Checks snap.state_reception_started is True and snap.transport_initialized is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 245 | assert snap.connection_state == ConnectionState.CONNECTING  # streams WAITING: no evidence yet | Assertion | Checks snap.connection_state == ConnectionState.CONNECTING. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 246 | robot.streams = {"lowstate": "OK", "secondary_imu": "OK"} | Assignment / annotation | Updates robot.streams from {'lowstate': 'OK', 'secondary_imu': 'OK'}. | Evaluated in test_state_reader_starts_once_at_the_manager_boundary; state changes may affect later calls. | robot.streams |
| 247 | snap = manager.snapshot("unitree_r1") | Assignment / annotation | Updates snap from manager.snapshot('unitree_r1'). | Evaluated in test_state_reader_starts_once_at_the_manager_boundary; state changes may affect later calls. | snap |
| 248 | assert snap.connection_state == ConnectionState.CONNECTED and snap.telemetry.age_ms == 200 | Assertion | Checks snap.connection_state == ConnectionState.CONNECTED and snap.telemetry.age_ms == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 249 | robot.streams = {"lowstate": "STALE", "secondary_imu": "OK"} | Assignment / annotation | Updates robot.streams from {'lowstate': 'STALE', 'secondary_imu': 'OK'}. | Evaluated in test_state_reader_starts_once_at_the_manager_boundary; state changes may affect later calls. | robot.streams |
| 250 | assert manager.snapshot("unitree_r1").connection_state == ConnectionState.STALE | Assertion | Checks manager.snapshot('unitree_r1').connection_state == ConnectionState.STALE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 251 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 | def test_the_lifecycle_code_never_calls_r1robot_start(): | Function definition | Binds test_the_lifecycle_code_never_calls_r1robot_start with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_lifecycle_code_never_calls_r1robot_start |
| 254 | """AST: only start_state_reader() is called on the runtime; never start().""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 255 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 256 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 257 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 258 | package = Path(__file__).resolve().parents[1] / "app" | Assignment / annotation | Updates package from Path(__file__).resolve().parents[1] / 'app'. | Evaluated in test_the_lifecycle_code_never_calls_r1robot_start; state changes may affect later calls. | package |
| 259 | for relative in ("robots/unitree_r1/lifecycle.py", "robots/unitree_r1/adapter.py", "services/runtime_manager.py"): | Iteration | Binds relative for members of ('robots/unitree_r1/lifecycle.py', 'robots/unitree_r1/adapter.py', 'services/runtime_manager.py'). | Repeats the enclosed operations in test_the_lifecycle_code_never_calls_r1robot_start. | Loop body |
| 260 | tree = ast.parse((package / relative).read_text(encoding="utf-8")) | API call | Invokes (package / relative).read_text with the resolved arguments. | encoding='utf-8'. Runs in test_the_lifecycle_code_never_calls_r1robot_start. | (package / relative).read_text |
| 261 | calls = {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)} | Assignment / annotation | Updates calls from {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}. | Evaluated in test_the_lifecycle_code_never_calls_r1robot_start; state changes may affect later calls. | calls |
| 262 | if relative.startswith("robots/unitree_r1"): | Conditional | Checks relative.startswith('robots/unitree_r1'). | Only the matching branch executes in test_the_lifecycle_code_never_calls_r1robot_start. | Branch body |
| 263 | assert "start" not in calls, relative | Assertion | Checks 'start' not in calls. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 264 | lifecycle = ast.parse((package / "robots/unitree_r1/lifecycle.py").read_text(encoding="utf-8")) | API call | Invokes (package / 'robots/unitree_r1/lifecycle.py').read_text with the resolved arguments. | encoding='utf-8'. Runs in test_the_lifecycle_code_never_calls_r1robot_start. | (package / 'robots/unitree_r1/lifecycle.py').read_text |
| 265 | runtime_calls = [n.func.attr for n in ast.walk(lifecycle) | Assignment / annotation | Updates runtime_calls from [n.func.attr for n in ast.walk(lifecycle) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Attribute) and (n.f…. | Evaluated in test_the_lifecycle_code_never_calls_r1robot_start; state changes may affect later calls. | runtime_calls |
| 266 | if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) | Function or method call | Applies isinstance to n, ast.Call. | Runs when test_the_lifecycle_code_never_calls_r1robot_start reaches the expression. | isinstance |
| 267 | and isinstance(n.func.value, ast.Attribute) and n.func.value.attr == "_runtime"] | Function or method call | Applies isinstance to n.func.value, ast.Attribute. | Runs when test_the_lifecycle_code_never_calls_r1robot_start reaches the expression. | isinstance |
| 268 | assert runtime_calls == ["start_state_reader"] | Assertion | Checks runtime_calls == ['start_state_reader']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 269 | # The real runtime still documents start() as a locomotion command and has no shutdown. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 270 | robot = find_class(parse("robot"), "R1Robot") | Assignment / annotation | Updates robot from find_class(parse('robot'), 'R1Robot'). | Evaluated in test_the_lifecycle_code_never_calls_r1robot_start; state changes may affect later calls. | robot |
| 271 | assert find_method(robot, "start_state_reader") | Assertion | Checks find_method(robot, 'start_state_reader'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 272 | assert not {"stop", "close", "shutdown", "stop_state_reader"} & {n.name for n in robot.body if hasattr(n, "name")} | Assertion | Checks not {'stop', 'close', 'shutdown', 'stop_state_reader'} & {n.name for n in robot.body if hasattr(n, 'name')}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 273 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 274 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 275 | def test_unitree_no_shutdown_is_represented_not_hidden(): | Function definition | Binds test_unitree_no_shutdown_is_represented_not_hidden with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_no_shutdown_is_represented_not_hidden |
| 276 | loader = RecordingLoader(reader_robot_class()) | Assignment / annotation | Updates loader from RecordingLoader(reader_robot_class()). | Evaluated in test_unitree_no_shutdown_is_represented_not_hidden; state changes may affect later calls. | loader |
| 277 | manager, adapter = unitree_manager(loader, dds=True) | Assignment / annotation | Updates (manager, adapter) from unitree_manager(loader, dds=True). | Evaluated in test_unitree_no_shutdown_is_represented_not_hidden; state changes may affect later calls. | (manager, adapter) |
| 278 | manager.load("unitree_r1") | Function or method call | Applies manager.load to 'unitree_r1'. | Runs when test_unitree_no_shutdown_is_represented_not_hidden reaches the expression. | manager.load |
| 279 | run(manager.start("unitree_r1")) | Function or method call | Applies run to manager.start('unitree_r1'). | Runs when test_unitree_no_shutdown_is_represented_not_hidden reaches the expression. | run |
| 280 | assert run(manager.stop("unitree_r1")) == RuntimeState.RUNNING  # nothing pretends it stopped | Assertion | Checks run(manager.stop('unitree_r1')) == RuntimeState.RUNNING. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 281 | snap = manager.snapshot("unitree_r1") | Assignment / annotation | Updates snap from manager.snapshot('unitree_r1'). | Evaluated in test_unitree_no_shutdown_is_represented_not_hidden; state changes may affect later calls. | snap |
| 282 | assert snap.releasable is False and "process-global" in snap.release_detail | Assertion | Checks snap.releasable is False and 'process-global' in snap.release_detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 283 | assert "Held until process exit" in snap.detail | Assertion | Checks 'Held until process exit' in snap.detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 284 | with pytest.raises(RuntimeNotReleasable): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 285 | run(manager.release("unitree_r1")) | Function or method call | Applies run to manager.release('unitree_r1'). | Runs when test_unitree_no_shutdown_is_represented_not_hidden reaches the expression. | run |
| 286 | assert manager.owner_robot_id == "unitree_r1" and adapter.runtime_loaded | Assertion | Checks manager.owner_robot_id == 'unitree_r1' and adapter.runtime_loaded. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 287 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 288 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 289 | def test_unitree_without_dds_can_be_released_before_reception(): | Function definition | Binds test_unitree_without_dds_can_be_released_before_reception with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_without_dds_can_be_released_before_reception |
| 290 | loader = RecordingLoader(reader_robot_class()) | Assignment / annotation | Updates loader from RecordingLoader(reader_robot_class()). | Evaluated in test_unitree_without_dds_can_be_released_before_reception; state changes may affect later calls. | loader |
| 291 | manager, adapter = unitree_manager(loader, dds=False) | Assignment / annotation | Updates (manager, adapter) from unitree_manager(loader, dds=False). | Evaluated in test_unitree_without_dds_can_be_released_before_reception; state changes may affect later calls. | (manager, adapter) |
| 292 | manager.load("unitree_r1") | Function or method call | Applies manager.load to 'unitree_r1'. | Runs when test_unitree_without_dds_can_be_released_before_reception reaches the expression. | manager.load |
| 293 | assert manager.snapshot("unitree_r1").releasable is True | Assertion | Checks manager.snapshot('unitree_r1').releasable is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 294 | run(manager.release("unitree_r1")) | Function or method call | Applies run to manager.release('unitree_r1'). | Runs when test_unitree_without_dds_can_be_released_before_reception reaches the expression. | run |
| 295 | assert manager.owner_robot_id is None and not adapter.runtime_loaded | Assertion | Checks manager.owner_robot_id is None and (not adapter.runtime_loaded). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 296 | assert manager.state("unitree_r1") == RuntimeState.UNLOADED | Assertion | Checks manager.state('unitree_r1') == RuntimeState.UNLOADED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 297 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 298 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 299 | # ---- switching ------------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 300 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 301 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 302 | @pytest.fixture | Statement / continuation | Contributes @pytest.fixture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 303 | def switch_app(): | Function definition | Binds switch_app with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | switch_app |
| 304 | """Booster owns the runtime; a test-only selectable second robot.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 305 | feed = FakeRosFeed() | Assignment / annotation | Updates feed from FakeRosFeed(). | Evaluated in switch_app; state changes may affect later calls. | feed |
| 306 | registry = RobotRegistry([BoosterT2Adapter(), robot_variant("unitree_r1", integration_state="available")]) | Assignment / annotation | Updates registry from RobotRegistry([BoosterT2Adapter(), robot_variant('unitree_r1', integration_state='available')]). | Evaluated in switch_app; state changes may affect later calls. | registry |
| 307 | app = create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry). | Evaluated in switch_app; state changes may affect later calls. | app |
| 308 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 309 | yield client, feed | Statement / continuation | Contributes yield client, feed to the surrounding expression, declaration or configuration. | Interpreted in switch_app; effects depend on adjacent lines. | Enclosing construct |
| 310 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 311 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 312 | def test_switching_moves_selection_not_runtime_and_sends_nothing(switch_app): | Function definition | Binds test_switching_moves_selection_not_runtime_and_sends_nothing with arguments switch_app . | Defines the callable during module or class initialization; body runs on invocation. | test_switching_moves_selection_not_runtime_and_sends_nothing |
| 313 | client, feed = switch_app | Assignment / annotation | Updates (client, feed) from switch_app. | Evaluated in test_switching_moves_selection_not_runtime_and_sends_nothing; state changes may affect later calls. | (client, feed) |
| 314 | manager = client.app.state.services.runtime_manager | Assignment / annotation | Updates manager from client.app.state.services.runtime_manager. | Evaluated in test_switching_moves_selection_not_runtime_and_sends_nothing; state changes may affect later calls. | manager |
| 315 | assert client.post("/api/robots/active/unitree_r1").json()["robot"]["id"] == "unitree_r1" | Assertion | Checks client.post('/api/robots/active/unitree_r1').json()['robot']['id'] == 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 316 | assert feed.published == []  # no STOP or release sent on the switch | Assertion | Checks feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 317 | assert manager.owner_robot_id == "booster_t2" and manager.state("booster_t2") == RuntimeState.RUNNING | Assertion | Checks manager.owner_robot_id == 'booster_t2' and manager.state('booster_t2') == RuntimeState.RUNNING. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 318 | other = client.get("/api/robots/unitree_r1/runtime").json() | Assignment / annotation | Updates other from client.get('/api/robots/unitree_r1/runtime').json(). | Evaluated in test_switching_moves_selection_not_runtime_and_sends_nothing; state changes may affect later calls. | other |
| 319 | assert other["selected"] and other["runtime_state"] == "UNLOADED" and not other["commands_enabled"] | Assertion | Checks other['selected'] and other['runtime_state'] == 'UNLOADED' and (not other['commands_enabled']). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 320 | assert other["error"] is None and other["last_transition"] is None  # no load was even attempted | Assertion | Checks other['error'] is None and other['last_transition'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 321 | runtime_log = [e.message for e in client.app.state.services.logs.query(limit=100) if e.subsystem == "runtime"] | Assignment / annotation | Updates runtime_log from [e.message for e in client.app.state.services.logs.query(limit=100) if e.subsystem == 'runtime']. | Evaluated in test_switching_moves_selection_not_runtime_and_sends_nothing; state changes may affect later calls. | runtime_log |
| 322 | assert runtime_log[-1].startswith("Active robot: booster_t2 -&gt; unitree_r1") | Assertion | Checks runtime_log[-1].startswith('Active robot: booster_t2 -&gt; unitree_r1'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 323 | assert not any(m.startswith("unitree_r1 runtime") for m in runtime_log) | Assertion | Checks not any((m.startswith('unitree_r1 runtime') for m in runtime_log)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 324 | booster = client.get("/api/robots/booster_t2/runtime").json() | Assignment / annotation | Updates booster from client.get('/api/robots/booster_t2/runtime').json(). | Evaluated in test_switching_moves_selection_not_runtime_and_sends_nothing; state changes may affect later calls. | booster |
| 325 | assert not booster["selected"] and booster["command_block_code"] == "ROBOT_COMMAND_TARGET_MISMATCH" | Assertion | Checks not booster['selected'] and booster['command_block_code'] == 'ROBOT_COMMAND_TARGET_MISMATCH'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 326 | # A STOP addressed to the previous robot is refused, never redirected (G29 stays explicit). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 327 | assert client.post("/api/robots/booster_t2/teleop/stop").status_code == 409 | Assertion | Checks client.post('/api/robots/booster_t2/teleop/stop').status_code == 409. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 328 | assert feed.published == [] | Assertion | Checks feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 329 | assert client.post("/api/robots/active/booster_t2").status_code == 200 | Assertion | Checks client.post('/api/robots/active/booster_t2').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 330 | assert client.post("/api/robots/booster_t2/teleop/stop").status_code == 200 | Assertion | Checks client.post('/api/robots/booster_t2/teleop/stop').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 331 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 332 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 333 | def test_switching_failure_keeps_the_previous_robot(switch_app, monkeypatch): | Function definition | Binds test_switching_failure_keeps_the_previous_robot with arguments switch_app, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_switching_failure_keeps_the_previous_robot |
| 334 | client, feed = switch_app | Assignment / annotation | Updates (client, feed) from switch_app. | Evaluated in test_switching_failure_keeps_the_previous_robot; state changes may affect later calls. | (client, feed) |
| 335 | registry = client.app.state.services.registry | Assignment / annotation | Updates registry from client.app.state.services.registry. | Evaluated in test_switching_failure_keeps_the_previous_robot; state changes may affect later calls. | registry |
| 336 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 337 | def broken(robot_id): | Function definition | Binds broken with arguments robot_id . | Defines the callable during module or class initialization; body runs on invocation. | broken |
| 338 | raise RuntimeError("registry write failed") | Exception | Raises RuntimeError('registry write failed'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 339 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 340 | monkeypatch.setattr(registry, "select", broken) | Function or method call | Applies monkeypatch.setattr to registry, 'select', broken. | Runs when test_switching_failure_keeps_the_previous_robot reaches the expression. | monkeypatch.setattr |
| 341 | response = client.post("/api/robots/active/unitree_r1") | Assignment / annotation | Updates response from client.post('/api/robots/active/unitree_r1'). | Evaluated in test_switching_failure_keeps_the_previous_robot; state changes may affect later calls. | response |
| 342 | assert response.status_code == 503 and response.json()["detail"]["code"] == "ROBOT_UNAVAILABLE" | Assertion | Checks response.status_code == 503 and response.json()['detail']['code'] == 'ROBOT_UNAVAILABLE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 343 | assert registry.active().id == "booster_t2" | Assertion | Checks registry.active().id == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 344 | assert client.post("/api/robots/booster_t2/teleop/stop").status_code == 200  # no switch left open | Assertion | Checks client.post('/api/robots/booster_t2/teleop/stop').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 345 | assert "selection failed" in client.get("/api/robots/unitree_r1/runtime").json()["error"] | Assertion | Checks 'selection failed' in client.get('/api/robots/unitree_r1/runtime').json()['error']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 346 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 347 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 348 | def test_commands_are_refused_while_switching(switch_app, monkeypatch): | Function definition | Binds test_commands_are_refused_while_switching with arguments switch_app, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_commands_are_refused_while_switching |
| 349 | client, feed = switch_app | Assignment / annotation | Updates (client, feed) from switch_app. | Evaluated in test_commands_are_refused_while_switching; state changes may affect later calls. | (client, feed) |
| 350 | registry = client.app.state.services.registry | Assignment / annotation | Updates registry from client.app.state.services.registry. | Evaluated in test_commands_are_refused_while_switching; state changes may affect later calls. | registry |
| 351 | entered, release = threading.Event(), threading.Event() | Assignment / annotation | Updates (entered, release) from (threading.Event(), threading.Event()). | Evaluated in test_commands_are_refused_while_switching; state changes may affect later calls. | (entered, release) |
| 352 | original = registry.select | Assignment / annotation | Updates original from registry.select. | Evaluated in test_commands_are_refused_while_switching; state changes may affect later calls. | original |
| 353 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 354 | def held_select(robot_id): | Function definition | Binds held_select with arguments robot_id . | Defines the callable during module or class initialization; body runs on invocation. | held_select |
| 355 | entered.set() | Function or method call | Applies entered.set to the configured arguments. | Runs when test_commands_are_refused_while_switching.held_select reaches the expression. | entered.set |
| 356 | assert release.wait(5) | Assertion | Checks release.wait(5). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 357 | return original(robot_id) | Return | Exits with original(robot_id). | Control and any result return to the caller. | Caller |
| 358 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 359 | monkeypatch.setattr(registry, "select", held_select) | Function or method call | Applies monkeypatch.setattr to registry, 'select', held_select. | Runs when test_commands_are_refused_while_switching reaches the expression. | monkeypatch.setattr |
| 360 | switcher = threading.Thread(target=client.post, args=("/api/robots/active/unitree_r1",)) | Assignment / annotation | Updates switcher from threading.Thread(target=client.post, args=('/api/robots/active/unitree_r1',)). | Evaluated in test_commands_are_refused_while_switching; state changes may affect later calls. | switcher |
| 361 | switcher.start() | Function or method call | Applies switcher.start to the configured arguments. | Runs when test_commands_are_refused_while_switching reaches the expression. | switcher.start |
| 362 | assert entered.wait(5) | Assertion | Checks entered.wait(5). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 363 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in test_commands_are_refused_while_switching; effects depend on adjacent lines. | Enclosing construct |
| 364 | for path, body in (("teleop/stop", None), ("teleop/cmd-vel", {"vx": 0.1}), ("motions/damping/request", {"mode": "dry_run"})): | Iteration | Binds (path, body) for members of (('teleop/stop', None), ('teleop/cmd-vel', {'vx': 0.1}), ('motions/damping/request', {'mode': 'dry_run'})). | Repeats the enclosed operations in test_commands_are_refused_while_switching. | Loop body |
| 365 | response = client.post(f"/api/robots/booster_t2/{path}", json=body) | Assignment / annotation | Updates response from client.post(f'/api/robots/booster_t2/{path}', json=body). | Evaluated in test_commands_are_refused_while_switching; state changes may affect later calls. | response |
| 366 | assert response.status_code == 503, path | Assertion | Checks response.status_code == 503. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 367 | detail = response.json()["detail"] | Assignment / annotation | Updates detail from response.json()['detail']. | Evaluated in test_commands_are_refused_while_switching; state changes may affect later calls. | detail |
| 368 | assert detail["code"] == "RUNTIME_UNAVAILABLE" and detail["details"]["reason"] == "switching", path | Assertion | Checks detail['code'] == 'RUNTIME_UNAVAILABLE' and detail['details']['reason'] == 'switching'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 369 | assert client.post("/api/robots/active/booster_t2").status_code == 200  # no-op: still active | Assertion | Checks client.post('/api/robots/active/booster_t2').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 370 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in test_commands_are_refused_while_switching; effects depend on adjacent lines. | Enclosing construct |
| 371 | release.set() | Function or method call | Applies release.set to the configured arguments. | Runs when test_commands_are_refused_while_switching reaches the expression. | release.set |
| 372 | switcher.join() | Function or method call | Applies switcher.join to the configured arguments. | Runs when test_commands_are_refused_while_switching reaches the expression. | switcher.join |
| 373 | assert feed.published == [] | Assertion | Checks feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 374 | assert registry.active().id == "unitree_r1" | Assertion | Checks registry.active().id == 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 375 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 376 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 377 | # ---- command isolation by lifecycle and connection -------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 378 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 379 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 380 | def test_commands_are_refused_before_the_runtime_runs(): | Function definition | Binds test_commands_are_refused_before_the_runtime_runs with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_commands_are_refused_before_the_runtime_runs |
| 381 | feed = FakeRosFeed() | Assignment / annotation | Updates feed from FakeRosFeed(). | Evaluated in test_commands_are_refused_before_the_runtime_runs; state changes may affect later calls. | feed |
| 382 | app = create_app(Settings(mock_mode=False), feed=feed, run_background=False) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=False), feed=feed, run_background=False). | Evaluated in test_commands_are_refused_before_the_runtime_runs; state changes may affect later calls. | app |
| 383 | client = TestClient(app, **LOCAL)  # no lifespan: the runtime is LOADED, not RUNNING | Assignment / annotation | Updates client from TestClient(app, **LOCAL). | Evaluated in test_commands_are_refused_before_the_runtime_runs; state changes may affect later calls. | client |
| 384 | response = client.post("/api/robots/booster_t2/teleop/stop") | Assignment / annotation | Updates response from client.post('/api/robots/booster_t2/teleop/stop'). | Evaluated in test_commands_are_refused_before_the_runtime_runs; state changes may affect later calls. | response |
| 385 | assert response.status_code == 503 | Assertion | Checks response.status_code == 503. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 386 | assert response.json()["detail"]["details"] == {"reason": "runtime_unavailable", "runtime_state": "LOADED"} | Assertion | Checks response.json()['detail']['details'] == {'reason': 'runtime_unavailable', 'runtime_state': 'LOADED'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 387 | assert feed.published == [] | Assertion | Checks feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 388 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 389 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 390 | def _robot_topics_live(feed): | Function definition | Binds _robot_topics_live with arguments feed . | Defines the callable during module or class initialization; body runs on invocation. | _robot_topics_live |
| 391 | feed.robot_live()  # robot state topics received and kept fresh (conftest.FakeRosFeed) | Function or method call | Applies feed.robot_live to the configured arguments. | Runs when _robot_topics_live reaches the expression. | feed.robot_live |
| 392 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 393 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 394 | def test_only_stop_passes_while_connecting(ros_client, ros_feed): | Function definition | Binds test_only_stop_passes_while_connecting with arguments ros_client, ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_only_stop_passes_while_connecting |
| 395 | _robot_topics_live(ros_feed)  # robot hop CONNECTED; the ROS hop is still discovering | Function or method call | Applies _robot_topics_live to ros_feed. | Runs when test_only_stop_passes_while_connecting reaches the expression. | _robot_topics_live |
| 396 | ros_feed.link = Link(state=LinkState.UNKNOWN, detail="Discovering ROS graph") | Assignment / annotation | Updates ros_feed.link from Link(state=LinkState.UNKNOWN, detail='Discovering ROS graph'). | Evaluated in test_only_stop_passes_while_connecting; state changes may affect later calls. | ros_feed.link |
| 397 | refused = ros_client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.1}) | Assignment / annotation | Updates refused from ros_client.post('/api/robots/booster_t2/teleop/cmd-vel', json={'vx': 0.1}). | Evaluated in test_only_stop_passes_while_connecting; state changes may affect later calls. | refused |
| 398 | assert refused.status_code == 503 | Assertion | Checks refused.status_code == 503. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 399 | assert refused.json()["detail"]["details"] == {"reason": "connecting", "connection_state": "CONNECTING"} | Assertion | Checks refused.json()['detail']['details'] == {'reason': 'connecting', 'connection_state': 'CONNECTING'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 400 | assert ros_client.post("/api/robots/booster_t2/teleop/stop").status_code == 200 | Assertion | Checks ros_client.post('/api/robots/booster_t2/teleop/stop').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 401 | assert ros_feed.published[0] == ("cmd_vel", 0.0, 0.0, 0.0)  # STOP only, nothing else | Assertion | Checks ros_feed.published[0] == ('cmd_vel', 0.0, 0.0, 0.0). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 402 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 403 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 404 | def test_booster_commands_unchanged_when_running_and_connected(live_ros_client, ros_feed): | Function definition | Binds test_booster_commands_unchanged_when_running_and_connected with arguments live_ros_client, ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_commands_unchanged_when_running_and_connected |
| 405 | assert live_ros_client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.1}).status_code == 200 | Assertion | Checks live_ros_client.post('/api/robots/booster_t2/teleop/cmd-vel', json={'vx': 0.1}).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 406 | assert ros_feed.published == [("cmd_vel", 0.1, 0.0, 0.0)] | Assertion | Checks ros_feed.published == [('cmd_vel', 0.1, 0.0, 0.0)]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 407 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 408 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 409 | # ---- isolation between robots ----------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 410 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 411 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 412 | def test_unitree_reads_never_touch_the_booster_runtime(mock_client, monkeypatch): | Function definition | Binds test_unitree_reads_never_touch_the_booster_runtime with arguments mock_client, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_reads_never_touch_the_booster_runtime |
| 413 | calls = [] | Assignment / annotation | Updates calls from []. | Evaluated in test_unitree_reads_never_touch_the_booster_runtime; state changes may affect later calls. | calls |
| 414 | original = StatusService.snapshot | Assignment / annotation | Updates original from StatusService.snapshot. | Evaluated in test_unitree_reads_never_touch_the_booster_runtime; state changes may affect later calls. | original |
| 415 | monkeypatch.setattr(StatusService, "snapshot", lambda self: calls.append(1) or original(self)) | Function or method call | Applies monkeypatch.setattr to StatusService, 'snapshot', lambda self: calls.append(1) or original(self). | Runs when test_unitree_reads_never_touch_the_booster_runtime reaches the expression. | monkeypatch.setattr |
| 416 | for url in ("/api/robots/unitree_r1/runtime", "/api/robots/unitree_r1/health", "/api/robots/unitree_r1/status"): | Iteration | Binds url for members of ('/api/robots/unitree_r1/runtime', '/api/robots/unitree_r1/health', '/api/robots/unitree_r1/status'). | Repeats the enclosed operations in test_unitree_reads_never_touch_the_booster_runtime. | Loop body |
| 417 | assert mock_client.get(url).status_code == 200, url | Assertion | Checks mock_client.get(url).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 418 | assert calls == [] | Assertion | Checks calls == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 419 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 420 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 421 | def test_booster_requests_never_build_a_unitree_runtime(): | Function definition | Binds test_booster_requests_never_build_a_unitree_runtime with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_requests_never_build_a_unitree_runtime |
| 422 | loader = RecordingLoader() | Assignment / annotation | Updates loader from RecordingLoader(). | Evaluated in test_booster_requests_never_build_a_unitree_runtime; state changes may affect later calls. | loader |
| 423 | registry = RobotRegistry([BoosterT2Adapter(), unitree(loader)]) | Assignment / annotation | Updates registry from RobotRegistry([BoosterT2Adapter(), unitree(loader)]). | Evaluated in test_booster_requests_never_build_a_unitree_runtime; state changes may affect later calls. | registry |
| 424 | app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False, registry=registry) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=True, mock_scenario='idle'), run_background=False, registry=registry). | Evaluated in test_booster_requests_never_build_a_unitree_runtime; state changes may affect later calls. | app |
| 425 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 426 | for url in ("/api/robots/booster_t2/runtime", "/api/robots/booster_t2/health", "/api/health", "/api/status"): | Iteration | Binds url for members of ('/api/robots/booster_t2/runtime', '/api/robots/booster_t2/health', '/api/health', '/api/status'). | Repeats the enclosed operations in test_booster_requests_never_build_a_unitree_runtime. | Loop body |
| 427 | assert client.get(url).status_code == 200, url | Assertion | Checks client.get(url).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 428 | client.post("/api/robots/booster_t2/teleop/stop") | Function or method call | Applies client.post to '/api/robots/booster_t2/teleop/stop'. | Runs when test_booster_requests_never_build_a_unitree_runtime reaches the expression. | client.post |
| 429 | client.post("/api/robots/active/booster_t2") | Function or method call | Applies client.post to '/api/robots/active/booster_t2'. | Runs when test_booster_requests_never_build_a_unitree_runtime reaches the expression. | client.post |
| 430 | assert loader.calls == [] | Assertion | Checks loader.calls == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 431 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 432 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 433 | def test_no_environment_setting_enables_physical_commands(monkeypatch): | Function definition | Binds test_no_environment_setting_enables_physical_commands with arguments monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_no_environment_setting_enables_physical_commands |
| 434 | for name in ("DASHBOARD_UNITREE_R1_INTERFACE", "DASHBOARD_UNITREE_R1_INITIALIZE_DDS"): | Iteration | Binds name for members of ('DASHBOARD_UNITREE_R1_INTERFACE', 'DASHBOARD_UNITREE_R1_INITIALIZE_DDS'). | Repeats the enclosed operations in test_no_environment_setting_enables_physical_commands. | Loop body |
| 435 | monkeypatch.setenv(name, "eth9" if name.endswith("INTERFACE") else "true") | Function or method call | Applies monkeypatch.setenv to name, 'eth9' if name.endswith('INTERFACE') else 'true'. | Runs when test_no_environment_setting_enables_physical_commands reaches the expression. | monkeypatch.setenv |
| 436 | app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=True, mock_scenario='idle'), run_background=False). | Evaluated in test_no_environment_setting_enables_physical_commands; state changes may affect later calls. | app |
| 437 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 438 | for robot_id in ("booster_t2", "unitree_r1"): | Iteration | Binds robot_id for members of ('booster_t2', 'unitree_r1'). | Repeats the enclosed operations in test_no_environment_setting_enables_physical_commands. | Loop body |
| 439 | assert client.get(f"/api/robots/{robot_id}/runtime").json()["physical_commands_enabled"] is False | Assertion | Checks client.get(f'/api/robots/{robot_id}/runtime').json()['physical_commands_enabled'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 440 | assert client.app.state.services.registry.adapter("unitree_r1").command_execution_enabled is False | Assertion | Checks client.app.state.services.registry.adapter('unitree_r1').command_execution_enabled is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 441 | assert client.app.state.services.registry.adapter("unitree_r1").runtime_loaded is False | Assertion | Checks client.app.state.services.registry.adapter('unitree_r1').runtime_loaded is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-974134d5c580eb"></a>

#### 10.431 Booster_T2/dashboard/backend/tests/test_safety.py

- Package and format — · python · test/development. 296 lines.
- Role Stage 24: robot-neutral safety status — observation and policy presentation only..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/models/safety.py](part_037.md#f-916c41d8ee1cb6), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/safety.py](part_039.md#f-37663c227f217d), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/robots/unitree_r1/safety.py](part_040.md#f-1894eefb235391), [Booster_T2/dashboard/backend/app/services/safety_service.py](part_043.md#f-d24116d4f0fe2a), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/test_robot_state.py](#f-a81d82669c311d), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575).
- Referenced by No incoming static filename match.
- Definitions safety L28, fact L34, client_for L38, unitree_with_session L43, test_unknown_cannot_be_presented_as_known L64, test_there_is_no_combined_safe_value L69, test_connected_booster L81, test_offline_booster L89, test_stale_booster L99, test_error_booster L112, test_fallen_robot_is_a_reported_fault L121, test_booster_reports_only_existing_facts_and_marks_mock L131, test_booster_without_robot_reports_is_unknown L139, test_physical_denied_and_hardware_not_accepted L152, test_unitree_without_runtime_keeps_unknowns_unknown L161, test_unitree_uninitialized_or_unarmed_is_never_ready L176, test_unitree_session_error_is_a_warning L187, test_hazardous_actions_stay_protected L197, test_catalog_protection_flag_matches_the_robots_classification L212, test_safety_is_read_only_and_nothing_enables_hardware L221, test_stop_is_teleop_stop_never_an_emergency_stop L234, test_robot_reads_never_touch_the_other_adapter L246, test_active_unitree_shows_no_booster_facts L255, test_unknown_robot L264, imported L271, test_common_safety_code_is_robot_neutral L279, test_safety_service_only_reads L283, test_unitree_safety_facts_never_build_or_command L293, Untouchable L247, safety_facts L248.

**Original source with line numbers**

```python
    1  """Stage 24: robot-neutral safety status — observation and policy presentation only."""
    2  
    3  from __future__ import annotations
    4  
    5  import ast
    6  import json
    7  import re
    8  from pathlib import Path
    9  
   10  import pytest
   11  from fastapi.testclient import TestClient
   12  from pydantic import ValidationError
   13  
   14  from app.config.settings import Settings
   15  from app.main import create_app
   16  from app.models.safety import FactSource, FactStatus, SafetyFact, SafetySnapshot
   17  from app.models.status import Link, LinkState
   18  from app.robots.booster_t2 import BoosterT2Adapter
   19  from app.robots.registry import RobotRegistry
   20  from app.robots.unitree_r1 import UnitreeR1Adapter
   21  from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry
   22  from tests.test_robot_state import T, full_cache
   23  from tests.test_sensors import loaded_unitree
   24  
   25  APP = Path(__file__).resolve().parents[1] / "app"
   26  
   27  
   28  def safety(client, robot="booster_t2") -> SafetySnapshot:
   29      r = client.get(f"/api/robots/{robot}/safety")
   30      assert r.status_code == 200, r.text
   31      return SafetySnapshot.model_validate(r.json())
   32  
   33  
   34  def fact(snap: SafetySnapshot, key: str) -> SafetyFact:
   35      return next(f for f in snap.facts() if f.key == key)
   36  
   37  
   38  def client_for(feed=None, registry=None, settings=None):
   39      settings = settings or Settings(mock_mode=feed is None)
   40      return TestClient(create_app(settings, feed=feed, run_background=False, registry=registry), **LOCAL)
   41  
   42  
   43  def unitree_with_session(**status):
   44      """A Unitree adapter with an R1 runtime loaded (contract stand-in) reporting this command status."""
   45      adapter = loaded_unitree()
   46      session = {"enable_commands": False, "initialized": False, "armed": False, "accepted_posture": "damp",
   47                 "last_command": None, "last_result": None, "last_error": None, **status}
   48      adapter._runtime.get_command_status = lambda: dict(session)
   49      return adapter
   50  
   51  
   52  # ---- model -----------------------------------------------------------------------------------
   53  
   54  
   55  @pytest.mark.parametrize(
   56      "fields",
   57      [
   58          {"source": FactSource.UNAVAILABLE, "status": FactStatus.OK},  # unknown shown as fine
   59          {"source": FactSource.UNAVAILABLE, "status": FactStatus.MET},
   60          {"source": FactSource.ROBOT, "status": FactStatus.UNKNOWN},
   61          {"source": FactSource.UNAVAILABLE, "status": FactStatus.UNKNOWN, "value": "armed"},
   62      ],
   63  )
   64  def test_unknown_cannot_be_presented_as_known(fields):
   65      with pytest.raises(ValidationError):
   66          SafetyFact(key="x", label="X", **fields)
   67  
   68  
   69  def test_there_is_no_combined_safe_value(mock_client):
   70      body = mock_client.get("/api/robots/booster_t2/safety").json()
   71      text = json.dumps(body).lower()
   72      assert '"safe"' not in text and '"is_safe"' not in text and '"overall"' not in text
   73      assert body["observation_only"] is True and "not a safety system" in body["summary"]["statement"]
   74      assert set(body["summary"]) == {"movement_commands", "stop_command", "physical_execution", "hardware_acceptance",
   75                                      "unknown_facts", "warnings", "faults", "statement"}
   76  
   77  
   78  # ---- link states (Stage 21 permissions presented, not changed) ----------------------------------
   79  
   80  
   81  def test_connected_booster():
   82      with client_for(FakeRosFeed().robot_live()) as c:
   83          snap = safety(c)
   84      assert fact(snap, "connection").status == FactStatus.OK and fact(snap, "connection").source == FactSource.RUNTIME
   85      assert snap.summary.movement_commands == FactStatus.ALLOWED and fact(snap, "command_movement").source == FactSource.POLICY
   86      assert snap.summary.physical_execution == FactStatus.DENIED  # connected and running: still denied
   87  
   88  
   89  def test_offline_booster():
   90      with client_for(FakeRosFeed()) as c:
   91          snap = safety(c)
   92      assert (fact(snap, "connection").value, fact(snap, "connection").status) == ("OFFLINE", FactStatus.WARNING)
   93      movement = fact(snap, "command_movement")
   94      assert movement.status == FactStatus.DENIED and movement.value == "robot_offline"
   95      assert snap.summary.stop_command == FactStatus.ALLOWED  # Stage 21 STOP rule unchanged
   96      assert fact(snap, "link_connected").status == FactStatus.NOT_MET
   97  
   98  
   99  def test_stale_booster():
  100      feed = FakeRosFeed()
  101      feed.cache = full_cache(age_s=5.0)
  102      with client_for(feed) as c:
  103          snap = safety(c)
  104      assert fact(snap, "connection").value == "STALE" and fact(snap, "connection").status == FactStatus.WARNING
  105      assert fact(snap, "telemetry").value == "STALE" and fact(snap, "telemetry").status == FactStatus.WARNING
  106      assert fact(snap, "command_movement").value == "telemetry_stale"
  107      # The stale link is not known to be connected: not evaluated, never shown met.
  108      assert fact(snap, "telemetry_fresh").status == FactStatus.NOT_MET
  109      assert fact(snap, "link_connected").status == FactStatus.UNKNOWN
  110  
  111  
  112  def test_error_booster():
  113      feed = FakeRosFeed().robot_live()
  114      feed.link = Link(state=LinkState.ERROR, detail="rclpy init failed")
  115      with client_for(feed) as c:
  116          snap = safety(c)
  117      assert fact(snap, "connection").status == FactStatus.FAULT and snap.summary.faults >= 1
  118      assert fact(snap, "command_movement").value == "connection_error"
  119  
  120  
  121  def test_fallen_robot_is_a_reported_fault():
  122      feed = FakeRosFeed().robot_live()
  123      feed.cache.put(T.fall_down, json.dumps({"fall_down_state": 2, "is_recovery_available": True}))
  124      with client_for(feed) as c:
  125          snap = safety(c)
  126      fall = fact(snap, "fall_state")
  127      assert (fall.source, fall.status, fall.value) == (FactSource.ROBOT, FactStatus.FAULT, "HAS_FALLEN")
  128      assert snap.summary.faults >= 1
  129  
  130  
  131  def test_booster_reports_only_existing_facts_and_marks_mock(mock_client):
  132      snap = safety(mock_client)
  133      keys = {f.key for f in snap.robot_reported}
  134      assert {"fall_state", "robot_mode", "teleop_stop_required", "teleop_watchdog", "application_state"} <= keys
  135      assert not any(re.search(r"e.?stop|emergency|joint.?limit", k) for k in keys)  # no invented authority
  136      assert all(f.simulated and f.detail.startswith("Simulated") for f in snap.robot_reported if f.source == FactSource.ROBOT)
  137  
  138  
  139  def test_booster_without_robot_reports_is_unknown():
  140      with client_for(FakeRosFeed()) as c:
  141          snap = safety(c)
  142      for key in ("fall_state", "robot_mode", "teleop_core", "application_state"):
  143          f = fact(snap, key)
  144          assert (f.source, f.status, f.value) == (FactSource.UNAVAILABLE, FactStatus.UNKNOWN, None), key
  145      assert snap.summary.unknown_facts >= 4
  146  
  147  
  148  # ---- physical policy and acceptance (Stage 22 presented, not changed) -----------------------------
  149  
  150  
  151  @pytest.mark.parametrize("robot", ["booster_t2", "unitree_r1"])
  152  def test_physical_denied_and_hardware_not_accepted(mock_client, robot):
  153      snap = safety(mock_client, robot)
  154      assert snap.physical_execution.status == FactStatus.DENIED and snap.physical_execution.source == FactSource.POLICY
  155      acc = snap.hardware_acceptance
  156      assert (acc.source, acc.status, acc.value) == (FactSource.POLICY, FactStatus.NOT_MET, "NOT_ACCEPTED")
  157      assert "not changeable" in acc.detail
  158      assert fact(snap, "policy_enabled").status == FactStatus.NOT_MET
  159  
  160  
  161  def test_unitree_without_runtime_keeps_unknowns_unknown(mock_client):
  162      snap = safety(mock_client, "unitree_r1")
  163      for key in ("initialized", "armed"):
  164          f = fact(snap, key)
  165          assert (f.source, f.status, f.value) == (FactSource.UNAVAILABLE, FactStatus.UNKNOWN, None)
  166      assert (fact(snap, "commands_enabled").source, fact(snap, "commands_enabled").status) == (FactSource.POLICY, FactStatus.NOT_MET)
  167      assert fact(snap, "dds_owned").status == FactStatus.NOT_MET
  168      # The guard refused at the runtime: the link checks after it were not evaluated.
  169      assert fact(snap, "runtime_ready").status == FactStatus.NOT_MET
  170      assert fact(snap, "link_connected").status == FactStatus.UNKNOWN and fact(snap, "telemetry_fresh").status == FactStatus.UNKNOWN
  171      assert fact(snap, "robot_safety_state").status == FactStatus.UNKNOWN
  172      assert fact(snap, "telemetry").status == FactStatus.UNKNOWN
  173  
  174  
  175  @pytest.mark.parametrize("initialized,armed", [(False, False), (True, False)])
  176  def test_unitree_uninitialized_or_unarmed_is_never_ready(initialized, armed):
  177      adapter = unitree_with_session(initialized=initialized, armed=armed)
  178      with client_for(registry=RobotRegistry([BoosterT2Adapter(), adapter])) as c:
  179          snap = safety(c, "unitree_r1")
  180      assert fact(snap, "initialized").status == (FactStatus.MET if initialized else FactStatus.NOT_MET)
  181      assert fact(snap, "armed").status == FactStatus.NOT_MET and fact(snap, "armed").source == FactSource.RUNTIME
  182      assert fact(snap, "robot_prerequisites_met").status == FactStatus.NOT_MET
  183      assert snap.physical_execution.status == FactStatus.DENIED
  184      assert fact(snap, "r1_posture").value == "damp" and "not physically confirmed" in fact(snap, "r1_posture").detail
  185  
  186  
  187  def test_unitree_session_error_is_a_warning():
  188      adapter = unitree_with_session(last_error="RPC timeout", last_command="stance")
  189      with client_for(registry=RobotRegistry([BoosterT2Adapter(), adapter])) as c:
  190          snap = safety(c, "unitree_r1")
  191      assert fact(snap, "r1_last_error").status == FactStatus.WARNING and snap.summary.warnings >= 1
  192  
  193  
  194  # ---- hazardous actions --------------------------------------------------------------------------
  195  
  196  
  197  def test_hazardous_actions_stay_protected(mock_client):
  198      booster = {h.action_id: h for h in safety(mock_client).hazardous_actions}
  199      unitree = {h.action_id: h for h in safety(mock_client, "unitree_r1").hazardous_actions}
  200      for actions, protected in ((booster, {"mode_damping", "lie_down"}), (unitree, {"zero_torque", "damp", "stand_to_lie"})):
  201          assert {a for a, h in actions.items() if h.protected} == protected
  202          for a in protected:
  203              assert actions[a].modes == ["dry_run"] and actions[a].detail.startswith("Protected")
  204      for robot, action in (("booster_t2", "mode_damping"), ("unitree_r1", "zero_torque")):
  205          if robot == "unitree_r1":
  206              mock_client.post("/api/robots/active/unitree_r1")
  207          for mode in ("simulate", "physical"):
  208              r = mock_client.post(f"/api/robots/{robot}/motions/{action}/request", json={"mode": mode})
  209              assert r.status_code >= 400, (robot, action, mode)
  210  
  211  
  212  def test_catalog_protection_flag_matches_the_robots_classification(mock_client):
  213      for robot in ("booster_t2", "unitree_r1"):
  214          for a in mock_client.get(f"/api/robots/{robot}/motions/catalog").json()["actions"]:
  215              assert a["protected"] == (a["mode_detail"] or "").startswith("Protected"), a["id"]
  216  
  217  
  218  # ---- no bypass, STOP wording ------------------------------------------------------------------------
  219  
  220  
  221  def test_safety_is_read_only_and_nothing_enables_hardware(mock_client):
  222      for method in ("post", "put", "patch", "delete"):
  223          assert getattr(mock_client, method)("/api/robots/booster_t2/safety").status_code == 405
  224      # Every API operation (OpenAPI: included routers are nested, app.routes does not list them).
  225      operations = {(path, method.upper()) for path, item in mock_client.app.openapi()["paths"].items() for method in item}
  226      assert ("/api/robots/{robot_id}/safety", "GET") in operations  # the scan sees the API
  227      writes = sorted(
  228          (path, method) for path, method in operations
  229          if method != "GET" and re.search(r"safety|accept|arm|physical|policy|enable|bypass", path)
  230      )
  231      assert writes == []
  232  
  233  
  234  def test_stop_is_teleop_stop_never_an_emergency_stop(mock_client):
  235      for robot in ("booster_t2", "unitree_r1"):
  236          snap = safety(mock_client, robot)
  237          assert snap.stop.label == "STOP semantics" and snap.stop.value == "teleop stop" and snap.stop.status == FactStatus.INFO
  238          assert "not an emergency stop" in snap.stop.detail
  239          text = mock_client.get(f"/api/robots/{robot}/safety").text
  240          assert not re.search(r"e-?stop", text, re.IGNORECASE)
  241  
  242  
  243  # ---- isolation --------------------------------------------------------------------------------
  244  
  245  
  246  def test_robot_reads_never_touch_the_other_adapter():
  247      class Untouchable(UnitreeR1Adapter):
  248          def safety_facts(self):
  249              raise AssertionError("Unitree facts read for a Booster request")
  250  
  251      with client_for(FakeRosFeed().robot_live(), RobotRegistry([BoosterT2Adapter(), Untouchable()])) as c:
  252          assert safety(c).robot_id == "booster_t2"
  253  
  254  
  255  def test_active_unitree_shows_no_booster_facts():
  256      with client_for(FakeRosFeed().robot_live(), FixedActiveRegistry("unitree_r1")) as c:
  257          snap = safety(c, "active")
  258          text = c.get("/api/robots/active/safety").text
  259      assert snap.robot_id == "unitree_r1" and snap.name == "Unitree R1"
  260      assert not {"fall_state", "teleop_watchdog", "port_physical_gate"} & {f.key for f in snap.facts()}
  261      assert "/fall_down" not in text and "Booster" not in text
  262  
  263  
  264  def test_unknown_robot(mock_client):
  265      assert mock_client.get("/api/robots/nao/safety").json()["detail"]["code"] == "ROBOT_NOT_FOUND"
  266  
  267  
  268  # ---- architecture -------------------------------------------------------------------------------------
  269  
  270  
  271  def imported(path: Path) -> set[str]:
  272      tree = ast.parse(path.read_text(encoding="utf-8"))
  273      return {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module} | {
  274          a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names
  275      }
  276  
  277  
  278  @pytest.mark.parametrize("module", ["models/safety.py", "services/safety_service.py"])
  279  def test_common_safety_code_is_robot_neutral(module):
  280      assert not {n for n in imported(APP / module) if n.startswith(("app.robots.booster_t2", "app.robots.unitree_r1", "rclpy", "unitree"))}
  281  
  282  
  283  def test_safety_service_only_reads():
  284      from app.services.safety_service import SafetyService
  285  
  286      public = {n for n in dir(SafetyService) if not n.startswith("_")}
  287      assert public == {"snapshot"}
  288      tree = ast.parse((APP / "services/safety_service.py").read_text(encoding="utf-8"))
  289      calls = {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
  290      assert not calls & {"require", "select", "load", "start", "stop", "release", "request", "cmd_vel", "execute_command"}
  291  
  292  
  293  def test_unitree_safety_facts_never_build_or_command():
  294      tree = ast.parse((APP / "robots/unitree_r1/safety.py").read_text(encoding="utf-8"))
  295      calls = {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
  296      assert calls <= {"get_command_status", "get", "append"}  # reads the session status; builds, starts, arms nothing
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 24: robot-neutral safety status — observation and policy presentation only.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import re | Python import | import re | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from pydantic import ValidationError | Python import | from pydantic import ValidationError | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.models.safety import FactSource, FactStatus, SafetyFact, SafetySnapshot | Python import | from app.models.safety import FactSource, FactStatus, SafetyFact, SafetySnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.models.status import Link, LinkState | Python import | from app.models.status import Link, LinkState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from app.robots.unitree_r1 import UnitreeR1Adapter | Python import | from app.robots.unitree_r1 import UnitreeR1Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry | Python import | from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from tests.test_robot_state import T, full_cache | Python import | from tests.test_robot_state import T, full_cache | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from tests.test_sensors import loaded_unitree | Python import | from tests.test_sensors import loaded_unitree | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | APP = Path(__file__).resolve().parents[1] / "app" | Assignment / annotation | Updates APP from Path(__file__).resolve().parents[1] / 'app'. | Evaluated in module / file scope; state changes may affect later calls. | APP |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | def safety(client, robot="booster_t2") -&gt; SafetySnapshot: | Function definition | Binds safety with arguments client, robot='booster_t2' . | Defines the callable during module or class initialization; body runs on invocation. | safety |
| 29 | r = client.get(f"/api/robots/{robot}/safety") | Assignment / annotation | Updates r from client.get(f'/api/robots/{robot}/safety'). | Evaluated in safety; state changes may affect later calls. | r |
| 30 | assert r.status_code == 200, r.text | Assertion | Checks r.status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 31 | return SafetySnapshot.model_validate(r.json()) | Return | Exits with SafetySnapshot.model_validate(r.json()). | Control and any result return to the caller. | Caller |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | def fact(snap: SafetySnapshot, key: str) -&gt; SafetyFact: | Function definition | Binds fact with arguments snap: SafetySnapshot, key: str . | Defines the callable during module or class initialization; body runs on invocation. | fact |
| 35 | return next(f for f in snap.facts() if f.key == key) | Return | Exits with next((f for f in snap.facts() if f.key == key)). | Control and any result return to the caller. | Caller |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | def client_for(feed=None, registry=None, settings=None): | Function definition | Binds client_for with arguments feed=None, registry=None, settings=None . | Defines the callable during module or class initialization; body runs on invocation. | client_for |
| 39 | settings = settings or Settings(mock_mode=feed is None) | Assignment / annotation | Updates settings from settings or Settings(mock_mode=feed is None). | Evaluated in client_for; state changes may affect later calls. | settings |
| 40 | return TestClient(create_app(settings, feed=feed, run_background=False, registry=registry), **LOCAL) | Return | Exits with TestClient(create_app(settings, feed=feed, run_background=False, registry=registry), **LOCAL). | Control and any result return to the caller. | Caller |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | def unitree_with_session(**status): | Function definition | Binds unitree_with_session with arguments **status . | Defines the callable during module or class initialization; body runs on invocation. | unitree_with_session |
| 44 | """A Unitree adapter with an R1 runtime loaded (contract stand-in) reporting this command status.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 45 | adapter = loaded_unitree() | Assignment / annotation | Updates adapter from loaded_unitree(). | Evaluated in unitree_with_session; state changes may affect later calls. | adapter |
| 46 | session = {"enable_commands": False, "initialized": False, "armed": False, "accepted_posture": "damp", | Assignment / annotation | Updates session from {'enable_commands': False, 'initialized': False, 'armed': False, 'accepted_posture': 'damp', 'last_command': None, 'last_result': None, 'last_error': None, **s…. | Evaluated in unitree_with_session; state changes may affect later calls. | session |
| 47 | "last_command": None, "last_result": None, "last_error": None, **status} | Statement / continuation | Contributes "last_command": None, "last_result": None, "last_error": None, **status} to the surrounding expression, declaration or configuration. | Interpreted in unitree_with_session; effects depend on adjacent lines. | Enclosing construct |
| 48 | adapter._runtime.get_command_status = lambda: dict(session) | Assignment / annotation | Updates adapter._runtime.get_command_status from lambda: dict(session). | Evaluated in unitree_with_session; state changes may affect later calls. | adapter._runtime.get_command_status |
| 49 | return adapter | Return | Exits with adapter. | Control and any result return to the caller. | Caller |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | # ---- model ----------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | @pytest.mark.parametrize( | Function or method call | Applies pytest.mark.parametrize to 'fields', [{'source': FactSource.UNAVAILABLE, 'status': FactStatus.OK}, {'source': FactSource.UNAVAILABLE, 'status': FactStatus.MET}, {'source':…. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 56 | "fields", | Statement / continuation | Contributes "fields", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | {"source": FactSource.UNAVAILABLE, "status": FactStatus.OK},  # unknown shown as fine | Statement / continuation | Contributes {"source": FactSource.UNAVAILABLE, "status": FactStatus.OK}, # unknown shown as fine to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | {"source": FactSource.UNAVAILABLE, "status": FactStatus.MET}, | Statement / continuation | Contributes {"source": FactSource.UNAVAILABLE, "status": FactStatus.MET}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | {"source": FactSource.ROBOT, "status": FactStatus.UNKNOWN}, | Statement / continuation | Contributes {"source": FactSource.ROBOT, "status": FactStatus.UNKNOWN}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | {"source": FactSource.UNAVAILABLE, "status": FactStatus.UNKNOWN, "value": "armed"}, | Statement / continuation | Contributes {"source": FactSource.UNAVAILABLE, "status": FactStatus.UNKNOWN, "value": "armed"}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | def test_unknown_cannot_be_presented_as_known(fields): | Function definition | Binds test_unknown_cannot_be_presented_as_known with arguments fields . | Defines the callable during module or class initialization; body runs on invocation. | test_unknown_cannot_be_presented_as_known |
| 65 | with pytest.raises(ValidationError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 66 | SafetyFact(key="x", label="X", **fields) | Function or method call | Applies SafetyFact to the configured arguments. | Runs when test_unknown_cannot_be_presented_as_known reaches the expression. | SafetyFact |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | def test_there_is_no_combined_safe_value(mock_client): | Function definition | Binds test_there_is_no_combined_safe_value with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_there_is_no_combined_safe_value |
| 70 | body = mock_client.get("/api/robots/booster_t2/safety").json() | Assignment / annotation | Updates body from mock_client.get('/api/robots/booster_t2/safety').json(). | Evaluated in test_there_is_no_combined_safe_value; state changes may affect later calls. | body |
| 71 | text = json.dumps(body).lower() | Assignment / annotation | Updates text from json.dumps(body).lower(). | Evaluated in test_there_is_no_combined_safe_value; state changes may affect later calls. | text |
| 72 | assert '"safe"' not in text and '"is_safe"' not in text and '"overall"' not in text | Assertion | Checks '"safe"' not in text and '"is_safe"' not in text and ('"overall"' not in text). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 73 | assert body["observation_only"] is True and "not a safety system" in body["summary"]["statement"] | Assertion | Checks body['observation_only'] is True and 'not a safety system' in body['summary']['statement']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 74 | assert set(body["summary"]) == {"movement_commands", "stop_command", "physical_execution", "hardware_acceptance", | Assertion | Checks set(body['summary']) == {'movement_commands', 'stop_command', 'physical_execution', 'hardware_acceptance', 'unknown_facts', 'warnings', 'faults', 'st…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 75 | "unknown_facts", "warnings", "faults", "statement"} | Statement / continuation | Contributes "unknown_facts", "warnings", "faults", "statement"} to the surrounding expression, declaration or configuration. | Interpreted in test_there_is_no_combined_safe_value; effects depend on adjacent lines. | Enclosing construct |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | # ---- link states (Stage 21 permissions presented, not changed) ---------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | def test_connected_booster(): | Function definition | Binds test_connected_booster with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_connected_booster |
| 82 | with client_for(FakeRosFeed().robot_live()) as c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 83 | snap = safety(c) | Assignment / annotation | Updates snap from safety(c). | Evaluated in test_connected_booster; state changes may affect later calls. | snap |
| 84 | assert fact(snap, "connection").status == FactStatus.OK and fact(snap, "connection").source == FactSource.RUNTIME | Assertion | Checks fact(snap, 'connection').status == FactStatus.OK and fact(snap, 'connection').source == FactSource.RUNTIME. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 85 | assert snap.summary.movement_commands == FactStatus.ALLOWED and fact(snap, "command_movement").source == FactSource.POLICY | Assertion | Checks snap.summary.movement_commands == FactStatus.ALLOWED and fact(snap, 'command_movement').source == FactSource.POLICY. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 86 | assert snap.summary.physical_execution == FactStatus.DENIED  # connected and running: still denied | Assertion | Checks snap.summary.physical_execution == FactStatus.DENIED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | def test_offline_booster(): | Function definition | Binds test_offline_booster with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_offline_booster |
| 90 | with client_for(FakeRosFeed()) as c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 91 | snap = safety(c) | Assignment / annotation | Updates snap from safety(c). | Evaluated in test_offline_booster; state changes may affect later calls. | snap |
| 92 | assert (fact(snap, "connection").value, fact(snap, "connection").status) == ("OFFLINE", FactStatus.WARNING) | Assertion | Checks (fact(snap, 'connection').value, fact(snap, 'connection').status) == ('OFFLINE', FactStatus.WARNING). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 93 | movement = fact(snap, "command_movement") | Assignment / annotation | Updates movement from fact(snap, 'command_movement'). | Evaluated in test_offline_booster; state changes may affect later calls. | movement |
| 94 | assert movement.status == FactStatus.DENIED and movement.value == "robot_offline" | Assertion | Checks movement.status == FactStatus.DENIED and movement.value == 'robot_offline'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 95 | assert snap.summary.stop_command == FactStatus.ALLOWED  # Stage 21 STOP rule unchanged | Assertion | Checks snap.summary.stop_command == FactStatus.ALLOWED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 96 | assert fact(snap, "link_connected").status == FactStatus.NOT_MET | Assertion | Checks fact(snap, 'link_connected').status == FactStatus.NOT_MET. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | def test_stale_booster(): | Function definition | Binds test_stale_booster with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_stale_booster |
| 100 | feed = FakeRosFeed() | Assignment / annotation | Updates feed from FakeRosFeed(). | Evaluated in test_stale_booster; state changes may affect later calls. | feed |
| 101 | feed.cache = full_cache(age_s=5.0) | Assignment / annotation | Updates feed.cache from full_cache(age_s=5.0). | Evaluated in test_stale_booster; state changes may affect later calls. | feed.cache |
| 102 | with client_for(feed) as c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 103 | snap = safety(c) | Assignment / annotation | Updates snap from safety(c). | Evaluated in test_stale_booster; state changes may affect later calls. | snap |
| 104 | assert fact(snap, "connection").value == "STALE" and fact(snap, "connection").status == FactStatus.WARNING | Assertion | Checks fact(snap, 'connection').value == 'STALE' and fact(snap, 'connection').status == FactStatus.WARNING. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 105 | assert fact(snap, "telemetry").value == "STALE" and fact(snap, "telemetry").status == FactStatus.WARNING | Assertion | Checks fact(snap, 'telemetry').value == 'STALE' and fact(snap, 'telemetry').status == FactStatus.WARNING. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 106 | assert fact(snap, "command_movement").value == "telemetry_stale" | Assertion | Checks fact(snap, 'command_movement').value == 'telemetry_stale'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 107 | # The stale link is not known to be connected: not evaluated, never shown met. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 108 | assert fact(snap, "telemetry_fresh").status == FactStatus.NOT_MET | Assertion | Checks fact(snap, 'telemetry_fresh').status == FactStatus.NOT_MET. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 109 | assert fact(snap, "link_connected").status == FactStatus.UNKNOWN | Assertion | Checks fact(snap, 'link_connected').status == FactStatus.UNKNOWN. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | def test_error_booster(): | Function definition | Binds test_error_booster with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_error_booster |
| 113 | feed = FakeRosFeed().robot_live() | Assignment / annotation | Updates feed from FakeRosFeed().robot_live(). | Evaluated in test_error_booster; state changes may affect later calls. | feed |
| 114 | feed.link = Link(state=LinkState.ERROR, detail="rclpy init failed") | Assignment / annotation | Updates feed.link from Link(state=LinkState.ERROR, detail='rclpy init failed'). | Evaluated in test_error_booster; state changes may affect later calls. | feed.link |
| 115 | with client_for(feed) as c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 116 | snap = safety(c) | Assignment / annotation | Updates snap from safety(c). | Evaluated in test_error_booster; state changes may affect later calls. | snap |
| 117 | assert fact(snap, "connection").status == FactStatus.FAULT and snap.summary.faults &gt;= 1 | Assertion | Checks fact(snap, 'connection').status == FactStatus.FAULT and snap.summary.faults &gt;= 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 118 | assert fact(snap, "command_movement").value == "connection_error" | Assertion | Checks fact(snap, 'command_movement').value == 'connection_error'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | def test_fallen_robot_is_a_reported_fault(): | Function definition | Binds test_fallen_robot_is_a_reported_fault with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_fallen_robot_is_a_reported_fault |
| 122 | feed = FakeRosFeed().robot_live() | Assignment / annotation | Updates feed from FakeRosFeed().robot_live(). | Evaluated in test_fallen_robot_is_a_reported_fault; state changes may affect later calls. | feed |
| 123 | feed.cache.put(T.fall_down, json.dumps({"fall_down_state": 2, "is_recovery_available": True})) | Function or method call | Applies feed.cache.put to T.fall_down, json.dumps({'fall_down_state': 2, 'is_recovery_available': True}). | Runs when test_fallen_robot_is_a_reported_fault reaches the expression. | feed.cache.put |
| 124 | with client_for(feed) as c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 125 | snap = safety(c) | Assignment / annotation | Updates snap from safety(c). | Evaluated in test_fallen_robot_is_a_reported_fault; state changes may affect later calls. | snap |
| 126 | fall = fact(snap, "fall_state") | Assignment / annotation | Updates fall from fact(snap, 'fall_state'). | Evaluated in test_fallen_robot_is_a_reported_fault; state changes may affect later calls. | fall |
| 127 | assert (fall.source, fall.status, fall.value) == (FactSource.ROBOT, FactStatus.FAULT, "HAS_FALLEN") | Assertion | Checks (fall.source, fall.status, fall.value) == (FactSource.ROBOT, FactStatus.FAULT, 'HAS_FALLEN'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 128 | assert snap.summary.faults &gt;= 1 | Assertion | Checks snap.summary.faults &gt;= 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | def test_booster_reports_only_existing_facts_and_marks_mock(mock_client): | Function definition | Binds test_booster_reports_only_existing_facts_and_marks_mock with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_reports_only_existing_facts_and_marks_mock |
| 132 | snap = safety(mock_client) | Assignment / annotation | Updates snap from safety(mock_client). | Evaluated in test_booster_reports_only_existing_facts_and_marks_mock; state changes may affect later calls. | snap |
| 133 | keys = {f.key for f in snap.robot_reported} | Assignment / annotation | Updates keys from {f.key for f in snap.robot_reported}. | Evaluated in test_booster_reports_only_existing_facts_and_marks_mock; state changes may affect later calls. | keys |
| 134 | assert {"fall_state", "robot_mode", "teleop_stop_required", "teleop_watchdog", "application_state"} &lt;= keys | Assertion | Checks {'fall_state', 'robot_mode', 'teleop_stop_required', 'teleop_watchdog', 'application_state'} &lt;= keys. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 135 | assert not any(re.search(r"e.?stop\|emergency\|joint.?limit", k) for k in keys)  # no invented authority | Assertion | Checks not any((re.search('e.?stop\|emergency\|joint.?limit', k) for k in keys)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 136 | assert all(f.simulated and f.detail.startswith("Simulated") for f in snap.robot_reported if f.source == FactSource.ROBOT) | Assertion | Checks all((f.simulated and f.detail.startswith('Simulated') for f in snap.robot_reported if f.source == FactSource.ROBOT)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | def test_booster_without_robot_reports_is_unknown(): | Function definition | Binds test_booster_without_robot_reports_is_unknown with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_without_robot_reports_is_unknown |
| 140 | with client_for(FakeRosFeed()) as c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 141 | snap = safety(c) | Assignment / annotation | Updates snap from safety(c). | Evaluated in test_booster_without_robot_reports_is_unknown; state changes may affect later calls. | snap |
| 142 | for key in ("fall_state", "robot_mode", "teleop_core", "application_state"): | Iteration | Binds key for members of ('fall_state', 'robot_mode', 'teleop_core', 'application_state'). | Repeats the enclosed operations in test_booster_without_robot_reports_is_unknown. | Loop body |
| 143 | f = fact(snap, key) | Assignment / annotation | Updates f from fact(snap, key). | Evaluated in test_booster_without_robot_reports_is_unknown; state changes may affect later calls. | f |
| 144 | assert (f.source, f.status, f.value) == (FactSource.UNAVAILABLE, FactStatus.UNKNOWN, None), key | Assertion | Checks (f.source, f.status, f.value) == (FactSource.UNAVAILABLE, FactStatus.UNKNOWN, None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 145 | assert snap.summary.unknown_facts &gt;= 4 | Assertion | Checks snap.summary.unknown_facts &gt;= 4. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | # ---- physical policy and acceptance (Stage 22 presented, not changed) ----------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | @pytest.mark.parametrize("robot", ["booster_t2", "unitree_r1"]) | Function or method call | Applies pytest.mark.parametrize to 'robot', ['booster_t2', 'unitree_r1']. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 152 | def test_physical_denied_and_hardware_not_accepted(mock_client, robot): | Function definition | Binds test_physical_denied_and_hardware_not_accepted with arguments mock_client, robot . | Defines the callable during module or class initialization; body runs on invocation. | test_physical_denied_and_hardware_not_accepted |
| 153 | snap = safety(mock_client, robot) | Assignment / annotation | Updates snap from safety(mock_client, robot). | Evaluated in test_physical_denied_and_hardware_not_accepted; state changes may affect later calls. | snap |
| 154 | assert snap.physical_execution.status == FactStatus.DENIED and snap.physical_execution.source == FactSource.POLICY | Assertion | Checks snap.physical_execution.status == FactStatus.DENIED and snap.physical_execution.source == FactSource.POLICY. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 155 | acc = snap.hardware_acceptance | Assignment / annotation | Updates acc from snap.hardware_acceptance. | Evaluated in test_physical_denied_and_hardware_not_accepted; state changes may affect later calls. | acc |
| 156 | assert (acc.source, acc.status, acc.value) == (FactSource.POLICY, FactStatus.NOT_MET, "NOT_ACCEPTED") | Assertion | Checks (acc.source, acc.status, acc.value) == (FactSource.POLICY, FactStatus.NOT_MET, 'NOT_ACCEPTED'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 157 | assert "not changeable" in acc.detail | Assertion | Checks 'not changeable' in acc.detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 158 | assert fact(snap, "policy_enabled").status == FactStatus.NOT_MET | Assertion | Checks fact(snap, 'policy_enabled').status == FactStatus.NOT_MET. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | def test_unitree_without_runtime_keeps_unknowns_unknown(mock_client): | Function definition | Binds test_unitree_without_runtime_keeps_unknowns_unknown with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_without_runtime_keeps_unknowns_unknown |
| 162 | snap = safety(mock_client, "unitree_r1") | Assignment / annotation | Updates snap from safety(mock_client, 'unitree_r1'). | Evaluated in test_unitree_without_runtime_keeps_unknowns_unknown; state changes may affect later calls. | snap |
| 163 | for key in ("initialized", "armed"): | Iteration | Binds key for members of ('initialized', 'armed'). | Repeats the enclosed operations in test_unitree_without_runtime_keeps_unknowns_unknown. | Loop body |
| 164 | f = fact(snap, key) | Assignment / annotation | Updates f from fact(snap, key). | Evaluated in test_unitree_without_runtime_keeps_unknowns_unknown; state changes may affect later calls. | f |
| 165 | assert (f.source, f.status, f.value) == (FactSource.UNAVAILABLE, FactStatus.UNKNOWN, None) | Assertion | Checks (f.source, f.status, f.value) == (FactSource.UNAVAILABLE, FactStatus.UNKNOWN, None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 166 | assert (fact(snap, "commands_enabled").source, fact(snap, "commands_enabled").status) == (FactSource.POLICY, FactStatus.NOT_MET) | Assertion | Checks (fact(snap, 'commands_enabled').source, fact(snap, 'commands_enabled').status) == (FactSource.POLICY, FactStatus.NOT_MET). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 167 | assert fact(snap, "dds_owned").status == FactStatus.NOT_MET | Assertion | Checks fact(snap, 'dds_owned').status == FactStatus.NOT_MET. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 168 | # The guard refused at the runtime: the link checks after it were not evaluated. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 169 | assert fact(snap, "runtime_ready").status == FactStatus.NOT_MET | Assertion | Checks fact(snap, 'runtime_ready').status == FactStatus.NOT_MET. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 170 | assert fact(snap, "link_connected").status == FactStatus.UNKNOWN and fact(snap, "telemetry_fresh").status == FactStatus.UNKNOWN | Assertion | Checks fact(snap, 'link_connected').status == FactStatus.UNKNOWN and fact(snap, 'telemetry_fresh').status == FactStatus.UNKNOWN. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 171 | assert fact(snap, "robot_safety_state").status == FactStatus.UNKNOWN | Assertion | Checks fact(snap, 'robot_safety_state').status == FactStatus.UNKNOWN. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 172 | assert fact(snap, "telemetry").status == FactStatus.UNKNOWN | Assertion | Checks fact(snap, 'telemetry').status == FactStatus.UNKNOWN. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | @pytest.mark.parametrize("initialized,armed", [(False, False), (True, False)]) | Function or method call | Applies pytest.mark.parametrize to 'initialized,armed', [(False, False), (True, False)]. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 176 | def test_unitree_uninitialized_or_unarmed_is_never_ready(initialized, armed): | Function definition | Binds test_unitree_uninitialized_or_unarmed_is_never_ready with arguments initialized, armed . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_uninitialized_or_unarmed_is_never_ready |
| 177 | adapter = unitree_with_session(initialized=initialized, armed=armed) | Assignment / annotation | Updates adapter from unitree_with_session(initialized=initialized, armed=armed). | Evaluated in test_unitree_uninitialized_or_unarmed_is_never_ready; state changes may affect later calls. | adapter |
| 178 | with client_for(registry=RobotRegistry([BoosterT2Adapter(), adapter])) as c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 179 | snap = safety(c, "unitree_r1") | Assignment / annotation | Updates snap from safety(c, 'unitree_r1'). | Evaluated in test_unitree_uninitialized_or_unarmed_is_never_ready; state changes may affect later calls. | snap |
| 180 | assert fact(snap, "initialized").status == (FactStatus.MET if initialized else FactStatus.NOT_MET) | Assertion | Checks fact(snap, 'initialized').status == (FactStatus.MET if initialized else FactStatus.NOT_MET). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 181 | assert fact(snap, "armed").status == FactStatus.NOT_MET and fact(snap, "armed").source == FactSource.RUNTIME | Assertion | Checks fact(snap, 'armed').status == FactStatus.NOT_MET and fact(snap, 'armed').source == FactSource.RUNTIME. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 182 | assert fact(snap, "robot_prerequisites_met").status == FactStatus.NOT_MET | Assertion | Checks fact(snap, 'robot_prerequisites_met').status == FactStatus.NOT_MET. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 183 | assert snap.physical_execution.status == FactStatus.DENIED | Assertion | Checks snap.physical_execution.status == FactStatus.DENIED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 184 | assert fact(snap, "r1_posture").value == "damp" and "not physically confirmed" in fact(snap, "r1_posture").detail | Assertion | Checks fact(snap, 'r1_posture').value == 'damp' and 'not physically confirmed' in fact(snap, 'r1_posture').detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 | def test_unitree_session_error_is_a_warning(): | Function definition | Binds test_unitree_session_error_is_a_warning with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_session_error_is_a_warning |
| 188 | adapter = unitree_with_session(last_error="RPC timeout", last_command="stance") | Assignment / annotation | Updates adapter from unitree_with_session(last_error='RPC timeout', last_command='stance'). | Evaluated in test_unitree_session_error_is_a_warning; state changes may affect later calls. | adapter |
| 189 | with client_for(registry=RobotRegistry([BoosterT2Adapter(), adapter])) as c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 190 | snap = safety(c, "unitree_r1") | Assignment / annotation | Updates snap from safety(c, 'unitree_r1'). | Evaluated in test_unitree_session_error_is_a_warning; state changes may affect later calls. | snap |
| 191 | assert fact(snap, "r1_last_error").status == FactStatus.WARNING and snap.summary.warnings &gt;= 1 | Assertion | Checks fact(snap, 'r1_last_error').status == FactStatus.WARNING and snap.summary.warnings &gt;= 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | # ---- hazardous actions -------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | def test_hazardous_actions_stay_protected(mock_client): | Function definition | Binds test_hazardous_actions_stay_protected with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_hazardous_actions_stay_protected |
| 198 | booster = {h.action_id: h for h in safety(mock_client).hazardous_actions} | Assignment / annotation | Updates booster from {h.action_id: h for h in safety(mock_client).hazardous_actions}. | Evaluated in test_hazardous_actions_stay_protected; state changes may affect later calls. | booster |
| 199 | unitree = {h.action_id: h for h in safety(mock_client, "unitree_r1").hazardous_actions} | Assignment / annotation | Updates unitree from {h.action_id: h for h in safety(mock_client, 'unitree_r1').hazardous_actions}. | Evaluated in test_hazardous_actions_stay_protected; state changes may affect later calls. | unitree |
| 200 | for actions, protected in ((booster, {"mode_damping", "lie_down"}), (unitree, {"zero_torque", "damp", "stand_to_lie"})): | Iteration | Binds (actions, protected) for members of ((booster, {'mode_damping', 'lie_down'}), (unitree, {'zero_torque', 'damp', 'stand_to_lie'})). | Repeats the enclosed operations in test_hazardous_actions_stay_protected. | Loop body |
| 201 | assert {a for a, h in actions.items() if h.protected} == protected | Assertion | Checks {a for a, h in actions.items() if h.protected} == protected. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 202 | for a in protected: | Iteration | Binds a for members of protected. | Repeats the enclosed operations in test_hazardous_actions_stay_protected. | Loop body |
| 203 | assert actions[a].modes == ["dry_run"] and actions[a].detail.startswith("Protected") | Assertion | Checks actions[a].modes == ['dry_run'] and actions[a].detail.startswith('Protected'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 204 | for robot, action in (("booster_t2", "mode_damping"), ("unitree_r1", "zero_torque")): | Iteration | Binds (robot, action) for members of (('booster_t2', 'mode_damping'), ('unitree_r1', 'zero_torque')). | Repeats the enclosed operations in test_hazardous_actions_stay_protected. | Loop body |
| 205 | if robot == "unitree_r1": | Conditional | Checks robot == 'unitree_r1'. | Only the matching branch executes in test_hazardous_actions_stay_protected. | Branch body |
| 206 | mock_client.post("/api/robots/active/unitree_r1") | Function or method call | Applies mock_client.post to '/api/robots/active/unitree_r1'. | Runs when test_hazardous_actions_stay_protected reaches the expression. | mock_client.post |
| 207 | for mode in ("simulate", "physical"): | Iteration | Binds mode for members of ('simulate', 'physical'). | Repeats the enclosed operations in test_hazardous_actions_stay_protected. | Loop body |
| 208 | r = mock_client.post(f"/api/robots/{robot}/motions/{action}/request", json={"mode": mode}) | Assignment / annotation | Updates r from mock_client.post(f'/api/robots/{robot}/motions/{action}/request', json={'mode': mode}). | Evaluated in test_hazardous_actions_stay_protected; state changes may affect later calls. | r |
| 209 | assert r.status_code &gt;= 400, (robot, action, mode) | Assertion | Checks r.status_code &gt;= 400. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 | def test_catalog_protection_flag_matches_the_robots_classification(mock_client): | Function definition | Binds test_catalog_protection_flag_matches_the_robots_classification with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_catalog_protection_flag_matches_the_robots_classification |
| 213 | for robot in ("booster_t2", "unitree_r1"): | Iteration | Binds robot for members of ('booster_t2', 'unitree_r1'). | Repeats the enclosed operations in test_catalog_protection_flag_matches_the_robots_classification. | Loop body |
| 214 | for a in mock_client.get(f"/api/robots/{robot}/motions/catalog").json()["actions"]: | Iteration | Binds a for members of mock_client.get(f'/api/robots/{robot}/motions/catalog').json()['actions']. | Repeats the enclosed operations in test_catalog_protection_flag_matches_the_robots_classification. | Loop body |
| 215 | assert a["protected"] == (a["mode_detail"] or "").startswith("Protected"), a["id"] | Assertion | Checks a['protected'] == (a['mode_detail'] or '').startswith('Protected'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 | # ---- no bypass, STOP wording ------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 221 | def test_safety_is_read_only_and_nothing_enables_hardware(mock_client): | Function definition | Binds test_safety_is_read_only_and_nothing_enables_hardware with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_safety_is_read_only_and_nothing_enables_hardware |
| 222 | for method in ("post", "put", "patch", "delete"): | Iteration | Binds method for members of ('post', 'put', 'patch', 'delete'). | Repeats the enclosed operations in test_safety_is_read_only_and_nothing_enables_hardware. | Loop body |
| 223 | assert getattr(mock_client, method)("/api/robots/booster_t2/safety").status_code == 405 | Assertion | Checks getattr(mock_client, method)('/api/robots/booster_t2/safety').status_code == 405. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 224 | # Every API operation (OpenAPI: included routers are nested, app.routes does not list them). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 225 | operations = {(path, method.upper()) for path, item in mock_client.app.openapi()["paths"].items() for method in item} | Assignment / annotation | Updates operations from {(path, method.upper()) for path, item in mock_client.app.openapi()['paths'].items() for method in item}. | Evaluated in test_safety_is_read_only_and_nothing_enables_hardware; state changes may affect later calls. | operations |
| 226 | assert ("/api/robots/{robot_id}/safety", "GET") in operations  # the scan sees the API | Assertion | Checks ('/api/robots/{robot_id}/safety', 'GET') in operations. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 227 | writes = sorted( | Assignment / annotation | Updates writes from sorted(((path, method) for path, method in operations if method != 'GET' and re.search('safety\|accept\|arm\|physical\|policy\|enable\|bypass', path))). | Evaluated in test_safety_is_read_only_and_nothing_enables_hardware; state changes may affect later calls. | writes |
| 228 | (path, method) for path, method in operations | Statement / continuation | Contributes (path, method) for path, method in operations to the surrounding expression, declaration or configuration. | Interpreted in test_safety_is_read_only_and_nothing_enables_hardware; effects depend on adjacent lines. | Enclosing construct |
| 229 | if method != "GET" and re.search(r"safety\|accept\|arm\|physical\|policy\|enable\|bypass", path) | Function or method call | Applies re.search to 'safety\|accept\|arm\|physical\|policy\|enable\|bypass', path. | Runs when test_safety_is_read_only_and_nothing_enables_hardware reaches the expression. | re.search |
| 230 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 231 | assert writes == [] | Assertion | Checks writes == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | def test_stop_is_teleop_stop_never_an_emergency_stop(mock_client): | Function definition | Binds test_stop_is_teleop_stop_never_an_emergency_stop with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_stop_is_teleop_stop_never_an_emergency_stop |
| 235 | for robot in ("booster_t2", "unitree_r1"): | Iteration | Binds robot for members of ('booster_t2', 'unitree_r1'). | Repeats the enclosed operations in test_stop_is_teleop_stop_never_an_emergency_stop. | Loop body |
| 236 | snap = safety(mock_client, robot) | Assignment / annotation | Updates snap from safety(mock_client, robot). | Evaluated in test_stop_is_teleop_stop_never_an_emergency_stop; state changes may affect later calls. | snap |
| 237 | assert snap.stop.label == "STOP semantics" and snap.stop.value == "teleop stop" and snap.stop.status == FactStatus.INFO | Assertion | Checks snap.stop.label == 'STOP semantics' and snap.stop.value == 'teleop stop' and (snap.stop.status == FactStatus.INFO). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 238 | assert "not an emergency stop" in snap.stop.detail | Assertion | Checks 'not an emergency stop' in snap.stop.detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 239 | text = mock_client.get(f"/api/robots/{robot}/safety").text | Assignment / annotation | Updates text from mock_client.get(f'/api/robots/{robot}/safety').text. | Evaluated in test_stop_is_teleop_stop_never_an_emergency_stop; state changes may affect later calls. | text |
| 240 | assert not re.search(r"e-?stop", text, re.IGNORECASE) | Assertion | Checks not re.search('e-?stop', text, re.IGNORECASE). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | # ---- isolation -------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | def test_robot_reads_never_touch_the_other_adapter(): | Function definition | Binds test_robot_reads_never_touch_the_other_adapter with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_robot_reads_never_touch_the_other_adapter |
| 247 | class Untouchable(UnitreeR1Adapter): | Class definition | Binds Untouchable with bases UnitreeR1Adapter. | Class body is evaluated when the definition is reached. | Untouchable |
| 248 | def safety_facts(self): | Function definition | Binds safety_facts with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | safety_facts |
| 249 | raise AssertionError("Unitree facts read for a Booster request") | Exception | Raises AssertionError('Unitree facts read for a Booster request'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 | with client_for(FakeRosFeed().robot_live(), RobotRegistry([BoosterT2Adapter(), Untouchable()])) as c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 252 | assert safety(c).robot_id == "booster_t2" | Assertion | Checks safety(c).robot_id == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 255 | def test_active_unitree_shows_no_booster_facts(): | Function definition | Binds test_active_unitree_shows_no_booster_facts with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_active_unitree_shows_no_booster_facts |
| 256 | with client_for(FakeRosFeed().robot_live(), FixedActiveRegistry("unitree_r1")) as c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 257 | snap = safety(c, "active") | Assignment / annotation | Updates snap from safety(c, 'active'). | Evaluated in test_active_unitree_shows_no_booster_facts; state changes may affect later calls. | snap |
| 258 | text = c.get("/api/robots/active/safety").text | Assignment / annotation | Updates text from c.get('/api/robots/active/safety').text. | Evaluated in test_active_unitree_shows_no_booster_facts; state changes may affect later calls. | text |
| 259 | assert snap.robot_id == "unitree_r1" and snap.name == "Unitree R1" | Assertion | Checks snap.robot_id == 'unitree_r1' and snap.name == 'Unitree R1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 260 | assert not {"fall_state", "teleop_watchdog", "port_physical_gate"} & {f.key for f in snap.facts()} | Assertion | Checks not {'fall_state', 'teleop_watchdog', 'port_physical_gate'} & {f.key for f in snap.facts()}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 261 | assert "/fall_down" not in text and "Booster" not in text | Assertion | Checks '/fall_down' not in text and 'Booster' not in text. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 262 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 | def test_unknown_robot(mock_client): | Function definition | Binds test_unknown_robot with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_unknown_robot |
| 265 | assert mock_client.get("/api/robots/nao/safety").json()["detail"]["code"] == "ROBOT_NOT_FOUND" | Assertion | Checks mock_client.get('/api/robots/nao/safety').json()['detail']['code'] == 'ROBOT_NOT_FOUND'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 266 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | # ---- architecture ------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 271 | def imported(path: Path) -&gt; set[str]: | Function definition | Binds imported with arguments path: Path . | Defines the callable during module or class initialization; body runs on invocation. | imported |
| 272 | tree = ast.parse(path.read_text(encoding="utf-8")) | API call | Invokes path.read_text with the resolved arguments. | encoding='utf-8'. Runs in imported. | path.read_text |
| 273 | return {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module} \| { | Return | Exits with {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module} \| {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) …. | Control and any result return to the caller. | Caller |
| 274 | a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names | Function or method call | Applies ast.walk to tree. | Runs when imported reaches the expression. | ast.walk |
| 275 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 278 | @pytest.mark.parametrize("module", ["models/safety.py", "services/safety_service.py"]) | Function or method call | Applies pytest.mark.parametrize to 'module', ['models/safety.py', 'services/safety_service.py']. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 279 | def test_common_safety_code_is_robot_neutral(module): | Function definition | Binds test_common_safety_code_is_robot_neutral with arguments module . | Defines the callable during module or class initialization; body runs on invocation. | test_common_safety_code_is_robot_neutral |
| 280 | assert not {n for n in imported(APP / module) if n.startswith(("app.robots.booster_t2", "app.robots.unitree_r1", "rclpy", "unitree"))} | Assertion | Checks not {n for n in imported(APP / module) if n.startswith(('app.robots.booster_t2', 'app.robots.unitree_r1', 'rclpy', 'unitree'))}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 281 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 282 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 283 | def test_safety_service_only_reads(): | Function definition | Binds test_safety_service_only_reads with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_safety_service_only_reads |
| 284 | from app.services.safety_service import SafetyService | Python import | from app.services.safety_service import SafetyService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | public = {n for n in dir(SafetyService) if not n.startswith("_")} | Assignment / annotation | Updates public from {n for n in dir(SafetyService) if not n.startswith('_')}. | Evaluated in test_safety_service_only_reads; state changes may affect later calls. | public |
| 287 | assert public == {"snapshot"} | Assertion | Checks public == {'snapshot'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 288 | tree = ast.parse((APP / "services/safety_service.py").read_text(encoding="utf-8")) | API call | Invokes (APP / 'services/safety_service.py').read_text with the resolved arguments. | encoding='utf-8'. Runs in test_safety_service_only_reads. | (APP / 'services/safety_service.py').read_text |
| 289 | calls = {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)} | Assignment / annotation | Updates calls from {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}. | Evaluated in test_safety_service_only_reads; state changes may affect later calls. | calls |
| 290 | assert not calls & {"require", "select", "load", "start", "stop", "release", "request", "cmd_vel", "execute_command"} | Assertion | Checks not calls & {'require', 'select', 'load', 'start', 'stop', 'release', 'request', 'cmd_vel', 'execute_command'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 291 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 292 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 293 | def test_unitree_safety_facts_never_build_or_command(): | Function definition | Binds test_unitree_safety_facts_never_build_or_command with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_safety_facts_never_build_or_command |
| 294 | tree = ast.parse((APP / "robots/unitree_r1/safety.py").read_text(encoding="utf-8")) | API call | Invokes (APP / 'robots/unitree_r1/safety.py').read_text with the resolved arguments. | encoding='utf-8'. Runs in test_unitree_safety_facts_never_build_or_command. | (APP / 'robots/unitree_r1/safety.py').read_text |
| 295 | calls = {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)} | Assignment / annotation | Updates calls from {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}. | Evaluated in test_unitree_safety_facts_never_build_or_command; state changes may affect later calls. | calls |
| 296 | assert calls &lt;= {"get_command_status", "get", "append"}  # reads the session status; builds, starts, arms nothing | Assertion | Checks calls &lt;= {'get_command_status', 'get', 'append'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |

