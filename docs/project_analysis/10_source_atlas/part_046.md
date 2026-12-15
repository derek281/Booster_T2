# Source atlas · Part 46

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_045.md) · [Next part](part_047.md)

<a id="f-30e2ceb74c04ad"></a>

#### 10.404 Booster_T2/dashboard/backend/tests/test_config.py

- Package and format — · python · test/development. 249 lines.
- Role Stage 31: robot-neutral configuration schema: domains, sources, protected facts, validated changes..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/config/schema.py](part_035.md#f-c19f91981537a1), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/services/config_service.py](part_041.md#f-21f8990901bad7), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575).
- Referenced by No incoming static filename match.
- Definitions World L25, world L58, rejected L63, test_sections_are_dashboard_common_each_robot_and_protected L71, test_common_dashboard_field L82, test_booster_fields_are_booster_s_and_never_common L88, test_unitree_fields_are_environment_owned_and_read_builds_nothing L100, test_protected_runtime_facts_are_read_only L113, test_environment_source_and_override L124, test_valid_live_change_applies_and_is_logged L138, test_restart_required_values_stay_pending L151, test_invalid_read_only_protected_and_unknown_changes_are_refused L187, test_a_non_finite_number_is_refused L193, test_a_stale_revision_is_a_conflict L199, test_change_body_is_strict L206, test_sensitive_fields_are_never_returned_or_logged_raw L212, test_config_reads_build_no_runtime_for_unitree L222, test_common_config_code_knows_no_robot L233, test_no_field_can_enable_physical_execution_or_arm_a_robot L246, __init__ L26, __enter__ L37, __exit__ L41, view L44, fields L49, patch L52.

**Original source with line numbers**

```python
    1  """Stage 31: robot-neutral configuration schema: domains, sources, protected facts, validated changes."""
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
   12  from app.config.schema import FieldSpec
   13  from app.config.settings import Settings
   14  from app.main import create_app
   15  from app.robots.booster_t2 import BoosterT2Adapter
   16  from app.robots.registry import RobotRegistry
   17  from app.robots.unitree_r1 import UnitreeR1Adapter
   18  from app.services.config_service import ConfigService, MemoryConfigStore
   19  from tests.conftest import LOCAL, FakeRosFeed
   20  from tests.test_sensors import SpyFactory
   21  
   22  APP = Path(__file__).resolve().parents[1] / "app"
   23  
   24  
   25  class World:
   26      def __init__(self, tmp: Path | None = None, environ=None, unitree=None, extra_specs=None):
   27          self.feed = FakeRosFeed().robot_live()
   28          registry = RobotRegistry([BoosterT2Adapter(replay_root=(tmp or Path("/nonexistent")) / "rec"), unitree or UnitreeR1Adapter()])
   29          self.app = create_app(Settings(mock_mode=False), feed=self.feed, run_background=False, registry=registry)
   30          services = self.app.state.services
   31          if environ is not None or extra_specs is not None:  # rebuild with a controlled environment / test-only specs
   32              services.config = ConfigService(services.settings, registry, services.health, services.motion_requests, MemoryConfigStore(),
   33                                              environ or {}, services.logs, extra_specs=extra_specs)
   34              services.config.on_change("dashboard.telemetry_hz", services.hub.set_rate)
   35          self.client = TestClient(self.app, **LOCAL)
   36  
   37      def __enter__(self):
   38          self.client.__enter__()
   39          return self
   40  
   41      def __exit__(self, *exc):
   42          self.client.__exit__(*exc)
   43  
   44      def view(self):
   45          r = self.client.get("/api/config/schema")
   46          assert r.status_code == 200, r.text
   47          return r.json()
   48  
   49      def fields(self):
   50          return {f["key"]: f for s in self.view()["sections"] for f in s["fields"]}
   51  
   52      def patch(self, values, revision=None):
   53          rev = self.view()["revision"] if revision is None else revision
   54          return self.client.patch("/api/config/values", json={"expected_revision": rev, "values": values})
   55  
   56  
   57  @pytest.fixture
   58  def world():
   59      with World(environ={}) as w:
   60          yield w
   61  
   62  
   63  def rejected(r):
   64      assert r.status_code == 422, r.text
   65      return {x["key"]: x["reason"] for x in r.json()["detail"]["details"]["rejected"]}
   66  
   67  
   68  # ---- domains and sources ------------------------------------------------------------------------------
   69  
   70  
   71  def test_sections_are_dashboard_common_each_robot_and_protected(world):
   72      sections = world.view()["sections"]
   73      assert [(s["domain"], s["robot_id"], s["label"]) for s in sections] == [
   74          ("dashboard", None, "Dashboard"), ("common", None, "Common policy"), ("booster_t2", "booster_t2", "Booster T2"),
   75          ("unitree_r1", "unitree_r1", "Unitree R1"), ("protected", None, "Protected runtime status")]
   76      for s in sections:
   77          assert all(f["domain"] == s["domain"] for f in s["fields"])
   78          if s["domain"] in ("booster_t2", "unitree_r1"):
   79              assert all(f["robot_id"] == s["domain"] and f["key"].startswith(s["domain"] + ".") for f in s["fields"])
   80  
   81  
   82  def test_common_dashboard_field(world):
   83      f = world.fields()["dashboard.telemetry_hz"]
   84      assert (f["robot_id"], f["type"], f["units"], f["editable"], f["restart_required"], f["source"]) == (None, "float", "Hz", True, False, "default")
   85      assert (f["minimum"], f["maximum"], f["env"]) == (0.5, 20.0, "DASHBOARD_TELEMETRY_HZ")
   86  
   87  
   88  def test_booster_fields_are_booster_s_and_never_common(world):
   89      fields = world.fields()
   90      topic = fields["booster_t2.robot_topics.low_state"]
   91      assert (topic["effective_value"], topic["editable"], topic["restart_required"], topic["env"]) == (
   92          "/low_state", True, True, "DASHBOARD_ROBOT_LOW_STATE_TOPIC")
   93      assert fields["booster_t2.identity.variant"]["effective_value"] == "T2 · 31 DoF"
   94      assert not fields["booster_t2.limits.vx_max"]["editable"] and "code review" in fields["booster_t2.limits.vx_max"]["read_only_reason"]
   95      common = json.dumps([s for s in world.view()["sections"] if s["domain"] in ("dashboard", "common")])
   96      for booster_only in ("T2", "31 DoF", "/low_state", "booster", "Booster", "teleop", "/odometer"):
   97          assert booster_only not in common, booster_only
   98  
   99  
  100  def test_unitree_fields_are_environment_owned_and_read_builds_nothing():
  101      factory = SpyFactory()
  102      with World(environ={}, unitree=UnitreeR1Adapter(runtime_factory=factory)) as w:
  103          fields = w.fields()
  104      nic = fields["unitree_r1.network_interface"]
  105      assert (nic["robot_id"], nic["editable"], nic["env"]) == ("unitree_r1", False, "DASHBOARD_UNITREE_R1_INTERFACE")
  106      assert nic["effective_value"] == "r1test0" and fields["unitree_r1.initialize_dds"]["effective_value"] is True  # the spy's config
  107      assert "environment" in nic["read_only_reason"].lower()
  108      assert factory.calls == 0
  109      unitree = [k for k in fields if k.startswith("unitree_r1.")]
  110      assert not [k for k in unitree if "topic" in k or "teleop" in k or "limits" in k]  # Booster config never in Unitree's
  111  
  112  
  113  def test_protected_runtime_facts_are_read_only(world):
  114      protected = {k: f for k, f in world.fields().items() if k.startswith("protected.")}
  115      assert all(f["source"] == "runtime" and not f["editable"] and not f["persistable"] for f in protected.values())
  116      assert protected["protected.active_robot"]["effective_value"] == "booster_t2"
  117      assert protected["protected.booster_t2.physical_execution_allowed"]["effective_value"] is False
  118      assert protected["protected.booster_t2.hardware_acceptance"]["effective_value"] == "NOT_ACCEPTED"
  119      assert protected["protected.unitree_r1.prerequisite.initialized"]["effective_value"] is None  # unknown, never faked
  120      assert protected["protected.unitree_r1.prerequisite.armed"]["effective_value"] is None
  121      assert "protected.unitree_r1.prerequisite.dds_owned" in protected
  122  
  123  
  124  def test_environment_source_and_override():
  125      with World(environ={"DASHBOARD_TELEMETRY_HZ": "5", "DASHBOARD_ROBOT_STALE_MS": "1000"}) as w:
  126          f = w.fields()["dashboard.telemetry_hz"]
  127          assert f["source"] == "environment" and "Overridden by DASHBOARD_TELEMETRY_HZ" in f["read_only_reason"]
  128          r = w.patch({"dashboard.telemetry_hz": 12, "booster_t2.stale.robot_state_ms": 2000}).json()
  129          assert r["environment_overridden"] == ["dashboard.telemetry_hz", "booster_t2.stale.robot_state_ms"] and r["applied"] == []
  130          f = w.fields()["dashboard.telemetry_hz"]
  131          assert (f["effective_value"], f["configured_value"], f["source"]) == (5.0, 12.0, "environment")  # never claims 12 is active
  132          assert w.app.state.services.hub.rate_hz == 5.0
  133  
  134  
  135  # ---- changes ---------------------------------------------------------------------------------------
  136  
  137  
  138  def test_valid_live_change_applies_and_is_logged(world):
  139      r = world.patch({"dashboard.telemetry_hz": 10, "booster_t2.teleop_defaults.vx": 0.1})
  140      assert r.status_code == 200 and sorted(r.json()["applied"]) == ["booster_t2.teleop_defaults.vx", "dashboard.telemetry_hz"]
  141      assert r.json()["revision"] == 1
  142      assert world.app.state.services.hub.rate_hz == 10.0
  143      legacy = world.client.get("/api/config").json()
  144      assert legacy["telemetry_hz"] == 10.0 and legacy["teleop_defaults"]["vx"] == 0.1
  145      f = world.fields()["dashboard.telemetry_hz"]
  146      assert (f["effective_value"], f["source"], f["pending_restart"]) == (10.0, "persisted", False)
  147      [entry] = world.client.get("/api/logs", params={"category": "configuration"}).json()
  148      assert entry["code"] == "config_changed" and entry["details"]["values"] == {"dashboard.telemetry_hz": 10.0, "booster_t2.teleop_defaults.vx": 0.1}
  149  
  150  
  151  def test_restart_required_values_stay_pending(world):
  152      r = world.patch({"booster_t2.stale.robot_state_ms": 1500, "dashboard.mock_scenario": "idle"}).json()
  153      assert sorted(r["pending_restart"]) == ["booster_t2.stale.robot_state_ms", "dashboard.mock_scenario"]
  154      f = world.fields()["booster_t2.stale.robot_state_ms"]
  155      assert (f["effective_value"], f["configured_value"], f["pending_restart"]) == (1000, 1500, True)  # pending is not active
  156      assert world.app.state.services.settings.robot_stale_ms == 1000
  157      world.patch({"booster_t2.stale.robot_state_ms": 1000})
  158      assert world.fields()["booster_t2.stale.robot_state_ms"]["pending_restart"] is False
  159  
  160  
  161  @pytest.mark.parametrize("values,reason", [
  162      ({"dashboard.telemetry_hz": 100}, "invalid"),
  163      ({"dashboard.telemetry_hz": "fast"}, "invalid"),
  164      ({"dashboard.telemetry_hz": -1}, "invalid"),
  165      ({"dashboard.log_buffer_size": 10.5}, "invalid"),
  166      ({"dashboard.mock_mode": "yes"}, "invalid"),
  167      ({"dashboard.mock_scenario": "chaos"}, "invalid"),
  168      ({"booster_t2.robot_topics.low_state": "low_state; rm -rf /"}, "invalid"),
  169      ({"booster_t2.ros_namespace": "../../etc"}, "invalid"),
  170      ({"booster_t2.teleop_defaults.vx": 5.0}, "invalid"),  # above the vx limit
  171      ({"booster_t2.limits.vx_max": 3.0}, "read_only"),
  172      ({"booster_t2.deadman_lease_ms": 60000}, "read_only"),
  173      ({"unitree_r1.network_interface": "eth0"}, "read_only"),
  174      ({"unitree_r1.initialize_dds": True}, "read_only"),
  175      ({"dashboard.host": "0.0.0.0"}, "read_only"),
  176      ({"dashboard.data_dir": "/home/member1/robot_project/unitree_r1"}, "read_only"),
  177      ({"protected.physical_execution_policy": "allow"}, "protected"),
  178      ({"protected.booster_t2.physical_execution_allowed": True}, "protected"),
  179      ({"protected.booster_t2.hardware_acceptance": "ACCEPTED"}, "protected"),
  180      ({"protected.unitree_r1.prerequisite.armed": True}, "protected"),
  181      ({"protected.unitree_r1.prerequisite.initialized": True}, "protected"),
  182      ({"protected.unitree_r1.prerequisite.dds_owned": True}, "protected"),
  183      ({"protected.active_robot": "unitree_r1"}, "protected"),
  184      ({"physical_execution_enabled": True}, "unknown"),
  185      ({"common.physical_execution": "enabled"}, "unknown"),
  186  ])
  187  def test_invalid_read_only_protected_and_unknown_changes_are_refused(world, values, reason):
  188      r = world.patch({**values, "booster_t2.teleop_defaults.vy": 0.05})  # a valid value alongside: nothing is applied
  189      assert rejected(r) == {next(iter(values)): reason}
  190      assert world.view()["revision"] == 0 and world.fields()["booster_t2.teleop_defaults.vy"]["effective_value"] == 0.30
  191  
  192  
  193  def test_a_non_finite_number_is_refused(world):
  194      raw = '{"expected_revision": 0, "values": {"dashboard.telemetry_hz": 1e309}}'  # parses to infinity
  195      r = world.client.patch("/api/config/values", content=raw, headers={"Content-Type": "application/json"})
  196      assert rejected(r) == {"dashboard.telemetry_hz": "invalid"}
  197  
  198  
  199  def test_a_stale_revision_is_a_conflict(world):
  200      assert world.patch({"dashboard.telemetry_hz": 6}, revision=0).status_code == 200
  201      r = world.patch({"dashboard.telemetry_hz": 7}, revision=0)
  202      assert (r.status_code, r.json()["detail"]["code"]) == (409, "REVISION_CONFLICT")
  203      assert world.fields()["dashboard.telemetry_hz"]["effective_value"] == 6.0
  204  
  205  
  206  def test_change_body_is_strict(world):
  207      for body in ({"values": {"dashboard.telemetry_hz": 6}}, {"expected_revision": 0, "values": {}},
  208                   {"expected_revision": 0, "values": {"dashboard.telemetry_hz": 6}, "force": True}):
  209          assert world.client.patch("/api/config/values", json=body).status_code == 422
  210  
  211  
  212  def test_sensitive_fields_are_never_returned_or_logged_raw():
  213      secret = FieldSpec("dashboard.test_token", "dashboard", "Test token", "str", lambda s: "", "", editable=True, sensitive=True,
  214                         env="DASHBOARD_TEST_TOKEN")
  215      with World(environ={}, extra_specs=[secret]) as w:
  216          assert w.patch({"dashboard.test_token": "s3cr3t-value"}).status_code == 200
  217          body = json.dumps(w.view()) + json.dumps(w.client.get("/api/logs").json())
  218          assert "s3cr3t-value" not in body
  219          assert w.fields()["dashboard.test_token"]["configured_value"] == "[REDACTED]"
  220  
  221  
  222  def test_config_reads_build_no_runtime_for_unitree():
  223      factory = SpyFactory()
  224      with World(environ={}, unitree=UnitreeR1Adapter(runtime_factory=factory)) as w:
  225          w.view()
  226          w.client.get("/api/config")
  227      assert factory.calls == 0
  228  
  229  
  230  # ---- architecture --------------------------------------------------------------------------------------
  231  
  232  
  233  def test_common_config_code_knows_no_robot():
  234      for rel in ("config/schema.py", "services/config_service.py", "models/config.py"):
  235          text = (APP / rel).read_text()
  236          tree = ast.parse(text)
  237          strings = " ".join(n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)
  238                             and not (isinstance(n, ast.Constant) and n is getattr(tree.body[0], "value", None)))
  239          for word in ("T2", "31 DoF", "/low_state", "low_state", "DASHBOARD_UNITREE", "R1Robot", "eth0"):
  240              assert word not in strings, (rel, word)
  241          names = [a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names]
  242          names += [n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module]
  243          assert not [m for m in names if m.startswith(("app.robots.booster_t2", "app.robots.unitree_r1"))], rel
  244  
  245  
  246  def test_no_field_can_enable_physical_execution_or_arm_a_robot(world):
  247      editable = [k for k, f in world.fields().items() if f["editable"]]
  248      for word in ("physical", "accept", "arm", "initiali", "enable_commands", "dds", "safety", "bypass"):
  249          assert not [k for k in editable if word in k.lower() and k != "dashboard.mock_mode"], word
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 31: robot-neutral configuration schema: domains, sources, protected facts, validated changes.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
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
| 12 | from app.config.schema import FieldSpec | Python import | from app.config.schema import FieldSpec | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.robots.unitree_r1 import UnitreeR1Adapter | Python import | from app.robots.unitree_r1 import UnitreeR1Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.services.config_service import ConfigService, MemoryConfigStore | Python import | from app.services.config_service import ConfigService, MemoryConfigStore | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from tests.conftest import LOCAL, FakeRosFeed | Python import | from tests.conftest import LOCAL, FakeRosFeed | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from tests.test_sensors import SpyFactory | Python import | from tests.test_sensors import SpyFactory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | APP = Path(__file__).resolve().parents[1] / "app" | Assignment / annotation | Updates APP from Path(__file__).resolve().parents[1] / 'app'. | Evaluated in module / file scope; state changes may affect later calls. | APP |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | class World: | Class definition | Binds World with bases object. | Class body is evaluated when the definition is reached. | World |
| 26 | def __init__(self, tmp: Path \| None = None, environ=None, unitree=None, extra_specs=None): | Function definition | Binds __init__ with arguments self, tmp: Path \| None=None, environ=None, unitree=None, extra_specs=None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 27 | self.feed = FakeRosFeed().robot_live() | Assignment / annotation | Updates self.feed from FakeRosFeed().robot_live(). | Evaluated in World.__init__; state changes may affect later calls. | self.feed |
| 28 | registry = RobotRegistry([BoosterT2Adapter(replay_root=(tmp or Path("/nonexistent")) / "rec"), unitree or UnitreeR1Adapter()]) | Assignment / annotation | Updates registry from RobotRegistry([BoosterT2Adapter(replay_root=(tmp or Path('/nonexistent')) / 'rec'), unitree or UnitreeR1Adapter()]). | Evaluated in World.__init__; state changes may affect later calls. | registry |
| 29 | self.app = create_app(Settings(mock_mode=False), feed=self.feed, run_background=False, registry=registry) | Assignment / annotation | Updates self.app from create_app(Settings(mock_mode=False), feed=self.feed, run_background=False, registry=registry). | Evaluated in World.__init__; state changes may affect later calls. | self.app |
| 30 | services = self.app.state.services | Assignment / annotation | Updates services from self.app.state.services. | Evaluated in World.__init__; state changes may affect later calls. | services |
| 31 | if environ is not None or extra_specs is not None:  # rebuild with a controlled environment / test-only specs | Conditional | Checks environ is not None or extra_specs is not None. | Only the matching branch executes in World.__init__. | Branch body |
| 32 | services.config = ConfigService(services.settings, registry, services.health, services.motion_requests, MemoryConfigStore(), | Assignment / annotation | Updates services.config from ConfigService(services.settings, registry, services.health, services.motion_requests, MemoryConfigStore(), environ or {}, services.logs, extra_specs=extra_spec…. | Evaluated in World.__init__; state changes may affect later calls. | services.config |
| 33 | environ or {}, services.logs, extra_specs=extra_specs) | Statement / continuation | Contributes environ or {}, services.logs, extra_specs=extra_specs) to the surrounding expression, declaration or configuration. | Interpreted in World.__init__; effects depend on adjacent lines. | Enclosing construct |
| 34 | services.config.on_change("dashboard.telemetry_hz", services.hub.set_rate) | Function or method call | Applies services.config.on_change to 'dashboard.telemetry_hz', services.hub.set_rate. | Runs when World.__init__ reaches the expression. | services.config.on_change |
| 35 | self.client = TestClient(self.app, **LOCAL) | Assignment / annotation | Updates self.client from TestClient(self.app, **LOCAL). | Evaluated in World.__init__; state changes may affect later calls. | self.client |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | def __enter__(self): | Function definition | Binds __enter__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __enter__ |
| 38 | self.client.__enter__() | Function or method call | Applies self.client.__enter__ to the configured arguments. | Runs when World.__enter__ reaches the expression. | self.client.__enter__ |
| 39 | return self | Return | Exits with self. | Control and any result return to the caller. | Caller |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | def __exit__(self, *exc): | Function definition | Binds __exit__ with arguments self, *exc . | Defines the callable during module or class initialization; body runs on invocation. | __exit__ |
| 42 | self.client.__exit__(*exc) | Function or method call | Applies self.client.__exit__ to *exc. | Runs when World.__exit__ reaches the expression. | self.client.__exit__ |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | def view(self): | Function definition | Binds view with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | view |
| 45 | r = self.client.get("/api/config/schema") | Assignment / annotation | Updates r from self.client.get('/api/config/schema'). | Evaluated in World.view; state changes may affect later calls. | r |
| 46 | assert r.status_code == 200, r.text | Assertion | Checks r.status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 47 | return r.json() | Return | Exits with r.json(). | Control and any result return to the caller. | Caller |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | def fields(self): | Function definition | Binds fields with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | fields |
| 50 | return {f["key"]: f for s in self.view()["sections"] for f in s["fields"]} | Return | Exits with {f['key']: f for s in self.view()['sections'] for f in s['fields']}. | Control and any result return to the caller. | Caller |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | def patch(self, values, revision=None): | Function definition | Binds patch with arguments self, values, revision=None . | Defines the callable during module or class initialization; body runs on invocation. | patch |
| 53 | rev = self.view()["revision"] if revision is None else revision | Assignment / annotation | Updates rev from self.view()['revision'] if revision is None else revision. | Evaluated in World.patch; state changes may affect later calls. | rev |
| 54 | return self.client.patch("/api/config/values", json={"expected_revision": rev, "values": values}) | Return | Exits with self.client.patch('/api/config/values', json={'expected_revision': rev, 'values': values}). | Control and any result return to the caller. | Caller |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | @pytest.fixture | Statement / continuation | Contributes @pytest.fixture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | def world(): | Function definition | Binds world with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | world |
| 59 | with World(environ={}) as w: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 60 | yield w | Statement / continuation | Contributes yield w to the surrounding expression, declaration or configuration. | Interpreted in world; effects depend on adjacent lines. | Enclosing construct |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | def rejected(r): | Function definition | Binds rejected with arguments r . | Defines the callable during module or class initialization; body runs on invocation. | rejected |
| 64 | assert r.status_code == 422, r.text | Assertion | Checks r.status_code == 422. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 65 | return {x["key"]: x["reason"] for x in r.json()["detail"]["details"]["rejected"]} | Return | Exits with {x['key']: x['reason'] for x in r.json()['detail']['details']['rejected']}. | Control and any result return to the caller. | Caller |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | # ---- domains and sources ------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | def test_sections_are_dashboard_common_each_robot_and_protected(world): | Function definition | Binds test_sections_are_dashboard_common_each_robot_and_protected with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_sections_are_dashboard_common_each_robot_and_protected |
| 72 | sections = world.view()["sections"] | Assignment / annotation | Updates sections from world.view()['sections']. | Evaluated in test_sections_are_dashboard_common_each_robot_and_protected; state changes may affect later calls. | sections |
| 73 | assert [(s["domain"], s["robot_id"], s["label"]) for s in sections] == [ | Assertion | Checks [(s['domain'], s['robot_id'], s['label']) for s in sections] == [('dashboard', None, 'Dashboard'), ('common', None, 'Common policy'), ('booster_t2', …. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 74 | ("dashboard", None, "Dashboard"), ("common", None, "Common policy"), ("booster_t2", "booster_t2", "Booster T2"), | Statement / continuation | Contributes ("dashboard", None, "Dashboard"), ("common", None, "Common policy"), ("booster_t2", "booster_t2", "Booster T2"), to the surrounding expression, declaration or configuration. | Interpreted in test_sections_are_dashboard_common_each_robot_and_protected; effects depend on adjacent lines. | Enclosing construct |
| 75 | ("unitree_r1", "unitree_r1", "Unitree R1"), ("protected", None, "Protected runtime status")] | Statement / continuation | Contributes ("unitree_r1", "unitree_r1", "Unitree R1"), ("protected", None, "Protected runtime status")] to the surrounding expression, declaration or configuration. | Interpreted in test_sections_are_dashboard_common_each_robot_and_protected; effects depend on adjacent lines. | Enclosing construct |
| 76 | for s in sections: | Iteration | Binds s for members of sections. | Repeats the enclosed operations in test_sections_are_dashboard_common_each_robot_and_protected. | Loop body |
| 77 | assert all(f["domain"] == s["domain"] for f in s["fields"]) | Assertion | Checks all((f['domain'] == s['domain'] for f in s['fields'])). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 78 | if s["domain"] in ("booster_t2", "unitree_r1"): | Conditional | Checks s['domain'] in ('booster_t2', 'unitree_r1'). | Only the matching branch executes in test_sections_are_dashboard_common_each_robot_and_protected. | Branch body |
| 79 | assert all(f["robot_id"] == s["domain"] and f["key"].startswith(s["domain"] + ".") for f in s["fields"]) | Assertion | Checks all((f['robot_id'] == s['domain'] and f['key'].startswith(s['domain'] + '.') for f in s['fields'])). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | def test_common_dashboard_field(world): | Function definition | Binds test_common_dashboard_field with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_common_dashboard_field |
| 83 | f = world.fields()["dashboard.telemetry_hz"] | Assignment / annotation | Updates f from world.fields()['dashboard.telemetry_hz']. | Evaluated in test_common_dashboard_field; state changes may affect later calls. | f |
| 84 | assert (f["robot_id"], f["type"], f["units"], f["editable"], f["restart_required"], f["source"]) == (None, "float", "Hz", True, False, "default") | Assertion | Checks (f['robot_id'], f['type'], f['units'], f['editable'], f['restart_required'], f['source']) == (None, 'float', 'Hz', True, False, 'default'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 85 | assert (f["minimum"], f["maximum"], f["env"]) == (0.5, 20.0, "DASHBOARD_TELEMETRY_HZ") | Assertion | Checks (f['minimum'], f['maximum'], f['env']) == (0.5, 20.0, 'DASHBOARD_TELEMETRY_HZ'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | def test_booster_fields_are_booster_s_and_never_common(world): | Function definition | Binds test_booster_fields_are_booster_s_and_never_common with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_fields_are_booster_s_and_never_common |
| 89 | fields = world.fields() | Assignment / annotation | Updates fields from world.fields(). | Evaluated in test_booster_fields_are_booster_s_and_never_common; state changes may affect later calls. | fields |
| 90 | topic = fields["booster_t2.robot_topics.low_state"] | Assignment / annotation | Updates topic from fields['booster_t2.robot_topics.low_state']. | Evaluated in test_booster_fields_are_booster_s_and_never_common; state changes may affect later calls. | topic |
| 91 | assert (topic["effective_value"], topic["editable"], topic["restart_required"], topic["env"]) == ( | Assertion | Checks (topic['effective_value'], topic['editable'], topic['restart_required'], topic['env']) == ('/low_state', True, True, 'DASHBOARD_ROBOT_LOW_STATE_TOPIC…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 92 | "/low_state", True, True, "DASHBOARD_ROBOT_LOW_STATE_TOPIC") | Statement / continuation | Contributes "/low_state", True, True, "DASHBOARD_ROBOT_LOW_STATE_TOPIC") to the surrounding expression, declaration or configuration. | Interpreted in test_booster_fields_are_booster_s_and_never_common; effects depend on adjacent lines. | Enclosing construct |
| 93 | assert fields["booster_t2.identity.variant"]["effective_value"] == "T2 · 31 DoF" | Assertion | Checks fields['booster_t2.identity.variant']['effective_value'] == 'T2 · 31 DoF'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 94 | assert not fields["booster_t2.limits.vx_max"]["editable"] and "code review" in fields["booster_t2.limits.vx_max"]["read_only_reason"] | Assertion | Checks not fields['booster_t2.limits.vx_max']['editable'] and 'code review' in fields['booster_t2.limits.vx_max']['read_only_reason']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 95 | common = json.dumps([s for s in world.view()["sections"] if s["domain"] in ("dashboard", "common")]) | Assignment / annotation | Updates common from json.dumps([s for s in world.view()['sections'] if s['domain'] in ('dashboard', 'common')]). | Evaluated in test_booster_fields_are_booster_s_and_never_common; state changes may affect later calls. | common |
| 96 | for booster_only in ("T2", "31 DoF", "/low_state", "booster", "Booster", "teleop", "/odometer"): | Iteration | Binds booster_only for members of ('T2', '31 DoF', '/low_state', 'booster', 'Booster', 'teleop', '/odometer'). | Repeats the enclosed operations in test_booster_fields_are_booster_s_and_never_common. | Loop body |
| 97 | assert booster_only not in common, booster_only | Assertion | Checks booster_only not in common. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | def test_unitree_fields_are_environment_owned_and_read_builds_nothing(): | Function definition | Binds test_unitree_fields_are_environment_owned_and_read_builds_nothing with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_fields_are_environment_owned_and_read_builds_nothing |
| 101 | factory = SpyFactory() | Assignment / annotation | Updates factory from SpyFactory(). | Evaluated in test_unitree_fields_are_environment_owned_and_read_builds_nothing; state changes may affect later calls. | factory |
| 102 | with World(environ={}, unitree=UnitreeR1Adapter(runtime_factory=factory)) as w: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 103 | fields = w.fields() | Assignment / annotation | Updates fields from w.fields(). | Evaluated in test_unitree_fields_are_environment_owned_and_read_builds_nothing; state changes may affect later calls. | fields |
| 104 | nic = fields["unitree_r1.network_interface"] | Assignment / annotation | Updates nic from fields['unitree_r1.network_interface']. | Evaluated in test_unitree_fields_are_environment_owned_and_read_builds_nothing; state changes may affect later calls. | nic |
| 105 | assert (nic["robot_id"], nic["editable"], nic["env"]) == ("unitree_r1", False, "DASHBOARD_UNITREE_R1_INTERFACE") | Assertion | Checks (nic['robot_id'], nic['editable'], nic['env']) == ('unitree_r1', False, 'DASHBOARD_UNITREE_R1_INTERFACE'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 106 | assert nic["effective_value"] == "r1test0" and fields["unitree_r1.initialize_dds"]["effective_value"] is True  # the spy's config | Assertion | Checks nic['effective_value'] == 'r1test0' and fields['unitree_r1.initialize_dds']['effective_value'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 107 | assert "environment" in nic["read_only_reason"].lower() | Assertion | Checks 'environment' in nic['read_only_reason'].lower(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 108 | assert factory.calls == 0 | Assertion | Checks factory.calls == 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 109 | unitree = [k for k in fields if k.startswith("unitree_r1.")] | Assignment / annotation | Updates unitree from [k for k in fields if k.startswith('unitree_r1.')]. | Evaluated in test_unitree_fields_are_environment_owned_and_read_builds_nothing; state changes may affect later calls. | unitree |
| 110 | assert not [k for k in unitree if "topic" in k or "teleop" in k or "limits" in k]  # Booster config never in Unitree's | Assertion | Checks not [k for k in unitree if 'topic' in k or 'teleop' in k or 'limits' in k]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | def test_protected_runtime_facts_are_read_only(world): | Function definition | Binds test_protected_runtime_facts_are_read_only with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_protected_runtime_facts_are_read_only |
| 114 | protected = {k: f for k, f in world.fields().items() if k.startswith("protected.")} | Assignment / annotation | Updates protected from {k: f for k, f in world.fields().items() if k.startswith('protected.')}. | Evaluated in test_protected_runtime_facts_are_read_only; state changes may affect later calls. | protected |
| 115 | assert all(f["source"] == "runtime" and not f["editable"] and not f["persistable"] for f in protected.values()) | Assertion | Checks all((f['source'] == 'runtime' and (not f['editable']) and (not f['persistable']) for f in protected.values())). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 116 | assert protected["protected.active_robot"]["effective_value"] == "booster_t2" | Assertion | Checks protected['protected.active_robot']['effective_value'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 117 | assert protected["protected.booster_t2.physical_execution_allowed"]["effective_value"] is False | Assertion | Checks protected['protected.booster_t2.physical_execution_allowed']['effective_value'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 118 | assert protected["protected.booster_t2.hardware_acceptance"]["effective_value"] == "NOT_ACCEPTED" | Assertion | Checks protected['protected.booster_t2.hardware_acceptance']['effective_value'] == 'NOT_ACCEPTED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 119 | assert protected["protected.unitree_r1.prerequisite.initialized"]["effective_value"] is None  # unknown, never faked | Assertion | Checks protected['protected.unitree_r1.prerequisite.initialized']['effective_value'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 120 | assert protected["protected.unitree_r1.prerequisite.armed"]["effective_value"] is None | Assertion | Checks protected['protected.unitree_r1.prerequisite.armed']['effective_value'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 121 | assert "protected.unitree_r1.prerequisite.dds_owned" in protected | Assertion | Checks 'protected.unitree_r1.prerequisite.dds_owned' in protected. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | def test_environment_source_and_override(): | Function definition | Binds test_environment_source_and_override with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_environment_source_and_override |
| 125 | with World(environ={"DASHBOARD_TELEMETRY_HZ": "5", "DASHBOARD_ROBOT_STALE_MS": "1000"}) as w: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 126 | f = w.fields()["dashboard.telemetry_hz"] | Assignment / annotation | Updates f from w.fields()['dashboard.telemetry_hz']. | Evaluated in test_environment_source_and_override; state changes may affect later calls. | f |
| 127 | assert f["source"] == "environment" and "Overridden by DASHBOARD_TELEMETRY_HZ" in f["read_only_reason"] | Assertion | Checks f['source'] == 'environment' and 'Overridden by DASHBOARD_TELEMETRY_HZ' in f['read_only_reason']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 128 | r = w.patch({"dashboard.telemetry_hz": 12, "booster_t2.stale.robot_state_ms": 2000}).json() | Assignment / annotation | Updates r from w.patch({'dashboard.telemetry_hz': 12, 'booster_t2.stale.robot_state_ms': 2000}).json(). | Evaluated in test_environment_source_and_override; state changes may affect later calls. | r |
| 129 | assert r["environment_overridden"] == ["dashboard.telemetry_hz", "booster_t2.stale.robot_state_ms"] and r["applied"] == [] | Assertion | Checks r['environment_overridden'] == ['dashboard.telemetry_hz', 'booster_t2.stale.robot_state_ms'] and r['applied'] == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 130 | f = w.fields()["dashboard.telemetry_hz"] | Assignment / annotation | Updates f from w.fields()['dashboard.telemetry_hz']. | Evaluated in test_environment_source_and_override; state changes may affect later calls. | f |
| 131 | assert (f["effective_value"], f["configured_value"], f["source"]) == (5.0, 12.0, "environment")  # never claims 12 is active | Assertion | Checks (f['effective_value'], f['configured_value'], f['source']) == (5.0, 12.0, 'environment'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 132 | assert w.app.state.services.hub.rate_hz == 5.0 | Assertion | Checks w.app.state.services.hub.rate_hz == 5.0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | # ---- changes --------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | def test_valid_live_change_applies_and_is_logged(world): | Function definition | Binds test_valid_live_change_applies_and_is_logged with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_valid_live_change_applies_and_is_logged |
| 139 | r = world.patch({"dashboard.telemetry_hz": 10, "booster_t2.teleop_defaults.vx": 0.1}) | Assignment / annotation | Updates r from world.patch({'dashboard.telemetry_hz': 10, 'booster_t2.teleop_defaults.vx': 0.1}). | Evaluated in test_valid_live_change_applies_and_is_logged; state changes may affect later calls. | r |
| 140 | assert r.status_code == 200 and sorted(r.json()["applied"]) == ["booster_t2.teleop_defaults.vx", "dashboard.telemetry_hz"] | Assertion | Checks r.status_code == 200 and sorted(r.json()['applied']) == ['booster_t2.teleop_defaults.vx', 'dashboard.telemetry_hz']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 141 | assert r.json()["revision"] == 1 | Assertion | Checks r.json()['revision'] == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 142 | assert world.app.state.services.hub.rate_hz == 10.0 | Assertion | Checks world.app.state.services.hub.rate_hz == 10.0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 143 | legacy = world.client.get("/api/config").json() | Assignment / annotation | Updates legacy from world.client.get('/api/config').json(). | Evaluated in test_valid_live_change_applies_and_is_logged; state changes may affect later calls. | legacy |
| 144 | assert legacy["telemetry_hz"] == 10.0 and legacy["teleop_defaults"]["vx"] == 0.1 | Assertion | Checks legacy['telemetry_hz'] == 10.0 and legacy['teleop_defaults']['vx'] == 0.1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 145 | f = world.fields()["dashboard.telemetry_hz"] | Assignment / annotation | Updates f from world.fields()['dashboard.telemetry_hz']. | Evaluated in test_valid_live_change_applies_and_is_logged; state changes may affect later calls. | f |
| 146 | assert (f["effective_value"], f["source"], f["pending_restart"]) == (10.0, "persisted", False) | Assertion | Checks (f['effective_value'], f['source'], f['pending_restart']) == (10.0, 'persisted', False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 147 | [entry] = world.client.get("/api/logs", params={"category": "configuration"}).json() | Assignment / annotation | Updates [entry] from world.client.get('/api/logs', params={'category': 'configuration'}).json(). | Evaluated in test_valid_live_change_applies_and_is_logged; state changes may affect later calls. | [entry] |
| 148 | assert entry["code"] == "config_changed" and entry["details"]["values"] == {"dashboard.telemetry_hz": 10.0, "booster_t2.teleop_defaults.vx": 0.1} | Assertion | Checks entry['code'] == 'config_changed' and entry['details']['values'] == {'dashboard.telemetry_hz': 10.0, 'booster_t2.teleop_defaults.vx': 0.1}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | def test_restart_required_values_stay_pending(world): | Function definition | Binds test_restart_required_values_stay_pending with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_restart_required_values_stay_pending |
| 152 | r = world.patch({"booster_t2.stale.robot_state_ms": 1500, "dashboard.mock_scenario": "idle"}).json() | Assignment / annotation | Updates r from world.patch({'booster_t2.stale.robot_state_ms': 1500, 'dashboard.mock_scenario': 'idle'}).json(). | Evaluated in test_restart_required_values_stay_pending; state changes may affect later calls. | r |
| 153 | assert sorted(r["pending_restart"]) == ["booster_t2.stale.robot_state_ms", "dashboard.mock_scenario"] | Assertion | Checks sorted(r['pending_restart']) == ['booster_t2.stale.robot_state_ms', 'dashboard.mock_scenario']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 154 | f = world.fields()["booster_t2.stale.robot_state_ms"] | Assignment / annotation | Updates f from world.fields()['booster_t2.stale.robot_state_ms']. | Evaluated in test_restart_required_values_stay_pending; state changes may affect later calls. | f |
| 155 | assert (f["effective_value"], f["configured_value"], f["pending_restart"]) == (1000, 1500, True)  # pending is not active | Assertion | Checks (f['effective_value'], f['configured_value'], f['pending_restart']) == (1000, 1500, True). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 156 | assert world.app.state.services.settings.robot_stale_ms == 1000 | Assertion | Checks world.app.state.services.settings.robot_stale_ms == 1000. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 157 | world.patch({"booster_t2.stale.robot_state_ms": 1000}) | Function or method call | Applies world.patch to {'booster_t2.stale.robot_state_ms': 1000}. | Runs when test_restart_required_values_stay_pending reaches the expression. | world.patch |
| 158 | assert world.fields()["booster_t2.stale.robot_state_ms"]["pending_restart"] is False | Assertion | Checks world.fields()['booster_t2.stale.robot_state_ms']['pending_restart'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | @pytest.mark.parametrize("values,reason", [ | Function or method call | Applies pytest.mark.parametrize to 'values,reason', [({'dashboard.telemetry_hz': 100}, 'invalid'), ({'dashboard.telemetry_hz': 'fast'}, 'invalid'), ({'dashboard.telemetry_hz': -1}…. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 162 | ({"dashboard.telemetry_hz": 100}, "invalid"), | Statement / continuation | Contributes ({"dashboard.telemetry_hz": 100}, "invalid"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | ({"dashboard.telemetry_hz": "fast"}, "invalid"), | Statement / continuation | Contributes ({"dashboard.telemetry_hz": "fast"}, "invalid"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | ({"dashboard.telemetry_hz": -1}, "invalid"), | Statement / continuation | Contributes ({"dashboard.telemetry_hz": -1}, "invalid"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | ({"dashboard.log_buffer_size": 10.5}, "invalid"), | Statement / continuation | Contributes ({"dashboard.log_buffer_size": 10.5}, "invalid"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | ({"dashboard.mock_mode": "yes"}, "invalid"), | Statement / continuation | Contributes ({"dashboard.mock_mode": "yes"}, "invalid"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | ({"dashboard.mock_scenario": "chaos"}, "invalid"), | Statement / continuation | Contributes ({"dashboard.mock_scenario": "chaos"}, "invalid"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | ({"booster_t2.robot_topics.low_state": "low_state; rm -rf /"}, "invalid"), | Statement / continuation | Contributes ({"booster_t2.robot_topics.low_state": "low_state; rm -rf /"}, "invalid"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | ({"booster_t2.ros_namespace": "../../etc"}, "invalid"), | Statement / continuation | Contributes ({"booster_t2.ros_namespace": "../../etc"}, "invalid"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | ({"booster_t2.teleop_defaults.vx": 5.0}, "invalid"),  # above the vx limit | Statement / continuation | Contributes ({"booster_t2.teleop_defaults.vx": 5.0}, "invalid"), # above the vx limit to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | ({"booster_t2.limits.vx_max": 3.0}, "read_only"), | Statement / continuation | Contributes ({"booster_t2.limits.vx_max": 3.0}, "read_only"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | ({"booster_t2.deadman_lease_ms": 60000}, "read_only"), | Statement / continuation | Contributes ({"booster_t2.deadman_lease_ms": 60000}, "read_only"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | ({"unitree_r1.network_interface": "eth0"}, "read_only"), | Statement / continuation | Contributes ({"unitree_r1.network_interface": "eth0"}, "read_only"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | ({"unitree_r1.initialize_dds": True}, "read_only"), | Statement / continuation | Contributes ({"unitree_r1.initialize_dds": True}, "read_only"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | ({"dashboard.host": "0.0.0.0"}, "read_only"), | Statement / continuation | Contributes ({"dashboard.host": "0.0.0.0"}, "read_only"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | ({"dashboard.data_dir": "/home/member1/robot_project/unitree_r1"}, "read_only"), | Statement / continuation | Contributes ({"dashboard.data_dir": "/home/member1/robot_project/unitree_r1"}, "read_only"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | ({"protected.physical_execution_policy": "allow"}, "protected"), | Statement / continuation | Contributes ({"protected.physical_execution_policy": "allow"}, "protected"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | ({"protected.booster_t2.physical_execution_allowed": True}, "protected"), | Statement / continuation | Contributes ({"protected.booster_t2.physical_execution_allowed": True}, "protected"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | ({"protected.booster_t2.hardware_acceptance": "ACCEPTED"}, "protected"), | Statement / continuation | Contributes ({"protected.booster_t2.hardware_acceptance": "ACCEPTED"}, "protected"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | ({"protected.unitree_r1.prerequisite.armed": True}, "protected"), | Statement / continuation | Contributes ({"protected.unitree_r1.prerequisite.armed": True}, "protected"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | ({"protected.unitree_r1.prerequisite.initialized": True}, "protected"), | Statement / continuation | Contributes ({"protected.unitree_r1.prerequisite.initialized": True}, "protected"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | ({"protected.unitree_r1.prerequisite.dds_owned": True}, "protected"), | Statement / continuation | Contributes ({"protected.unitree_r1.prerequisite.dds_owned": True}, "protected"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | ({"protected.active_robot": "unitree_r1"}, "protected"), | Statement / continuation | Contributes ({"protected.active_robot": "unitree_r1"}, "protected"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | ({"physical_execution_enabled": True}, "unknown"), | Statement / continuation | Contributes ({"physical_execution_enabled": True}, "unknown"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | ({"common.physical_execution": "enabled"}, "unknown"), | Statement / continuation | Contributes ({"common.physical_execution": "enabled"}, "unknown"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | def test_invalid_read_only_protected_and_unknown_changes_are_refused(world, values, reason): | Function definition | Binds test_invalid_read_only_protected_and_unknown_changes_are_refused with arguments world, values, reason . | Defines the callable during module or class initialization; body runs on invocation. | test_invalid_read_only_protected_and_unknown_changes_are_refused |
| 188 | r = world.patch({**values, "booster_t2.teleop_defaults.vy": 0.05})  # a valid value alongside: nothing is applied | Assignment / annotation | Updates r from world.patch({**values, 'booster_t2.teleop_defaults.vy': 0.05}). | Evaluated in test_invalid_read_only_protected_and_unknown_changes_are_refused; state changes may affect later calls. | r |
| 189 | assert rejected(r) == {next(iter(values)): reason} | Assertion | Checks rejected(r) == {next(iter(values)): reason}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 190 | assert world.view()["revision"] == 0 and world.fields()["booster_t2.teleop_defaults.vy"]["effective_value"] == 0.30 | Assertion | Checks world.view()['revision'] == 0 and world.fields()['booster_t2.teleop_defaults.vy']['effective_value'] == 0.3. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 | def test_a_non_finite_number_is_refused(world): | Function definition | Binds test_a_non_finite_number_is_refused with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_a_non_finite_number_is_refused |
| 194 | raw = '{"expected_revision": 0, "values": {"dashboard.telemetry_hz": 1e309}}'  # parses to infinity | Assignment / annotation | Updates raw from '{"expected_revision": 0, "values": {"dashboard.telemetry_hz": 1e309}}'. | Evaluated in test_a_non_finite_number_is_refused; state changes may affect later calls. | raw |
| 195 | r = world.client.patch("/api/config/values", content=raw, headers={"Content-Type": "application/json"}) | Assignment / annotation | Updates r from world.client.patch('/api/config/values', content=raw, headers={'Content-Type': 'application/json'}). | Evaluated in test_a_non_finite_number_is_refused; state changes may affect later calls. | r |
| 196 | assert rejected(r) == {"dashboard.telemetry_hz": "invalid"} | Assertion | Checks rejected(r) == {'dashboard.telemetry_hz': 'invalid'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 | def test_a_stale_revision_is_a_conflict(world): | Function definition | Binds test_a_stale_revision_is_a_conflict with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_a_stale_revision_is_a_conflict |
| 200 | assert world.patch({"dashboard.telemetry_hz": 6}, revision=0).status_code == 200 | Assertion | Checks world.patch({'dashboard.telemetry_hz': 6}, revision=0).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 201 | r = world.patch({"dashboard.telemetry_hz": 7}, revision=0) | Assignment / annotation | Updates r from world.patch({'dashboard.telemetry_hz': 7}, revision=0). | Evaluated in test_a_stale_revision_is_a_conflict; state changes may affect later calls. | r |
| 202 | assert (r.status_code, r.json()["detail"]["code"]) == (409, "REVISION_CONFLICT") | Assertion | Checks (r.status_code, r.json()['detail']['code']) == (409, 'REVISION_CONFLICT'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 203 | assert world.fields()["dashboard.telemetry_hz"]["effective_value"] == 6.0 | Assertion | Checks world.fields()['dashboard.telemetry_hz']['effective_value'] == 6.0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | def test_change_body_is_strict(world): | Function definition | Binds test_change_body_is_strict with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_change_body_is_strict |
| 207 | for body in ({"values": {"dashboard.telemetry_hz": 6}}, {"expected_revision": 0, "values": {}}, | Iteration | Binds body for members of ({'values': {'dashboard.telemetry_hz': 6}}, {'expected_revision': 0, 'values': {}}, {'expected_revision': 0, 'values': {'dashboard.telemetr…. | Repeats the enclosed operations in test_change_body_is_strict. | Loop body |
| 208 | {"expected_revision": 0, "values": {"dashboard.telemetry_hz": 6}, "force": True}): | Statement / continuation | Contributes {"expected_revision": 0, "values": {"dashboard.telemetry_hz": 6}, "force": True}): to the surrounding expression, declaration or configuration. | Interpreted in test_change_body_is_strict; effects depend on adjacent lines. | Enclosing construct |
| 209 | assert world.client.patch("/api/config/values", json=body).status_code == 422 | Assertion | Checks world.client.patch('/api/config/values', json=body).status_code == 422. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 | def test_sensitive_fields_are_never_returned_or_logged_raw(): | Function definition | Binds test_sensitive_fields_are_never_returned_or_logged_raw with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_sensitive_fields_are_never_returned_or_logged_raw |
| 213 | secret = FieldSpec("dashboard.test_token", "dashboard", "Test token", "str", lambda s: "", "", editable=True, sensitive=True, | Assignment / annotation | Updates secret from FieldSpec('dashboard.test_token', 'dashboard', 'Test token', 'str', lambda s: '', '', editable=True, sensitive=True, env='DASHBOARD_TEST_TOKEN'). | Evaluated in test_sensitive_fields_are_never_returned_or_logged_raw; state changes may affect later calls. | secret |
| 214 | env="DASHBOARD_TEST_TOKEN") | Statement / continuation | Contributes env="DASHBOARD_TEST_TOKEN") to the surrounding expression, declaration or configuration. | Interpreted in test_sensitive_fields_are_never_returned_or_logged_raw; effects depend on adjacent lines. | Enclosing construct |
| 215 | with World(environ={}, extra_specs=[secret]) as w: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 216 | assert w.patch({"dashboard.test_token": "s3cr3t-value"}).status_code == 200 | Assertion | Checks w.patch({'dashboard.test_token': 's3cr3t-value'}).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 217 | body = json.dumps(w.view()) + json.dumps(w.client.get("/api/logs").json()) | Assignment / annotation | Updates body from json.dumps(w.view()) + json.dumps(w.client.get('/api/logs').json()). | Evaluated in test_sensitive_fields_are_never_returned_or_logged_raw; state changes may affect later calls. | body |
| 218 | assert "s3cr3t-value" not in body | Assertion | Checks 's3cr3t-value' not in body. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 219 | assert w.fields()["dashboard.test_token"]["configured_value"] == "[REDACTED]" | Assertion | Checks w.fields()['dashboard.test_token']['configured_value'] == '[REDACTED]'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | def test_config_reads_build_no_runtime_for_unitree(): | Function definition | Binds test_config_reads_build_no_runtime_for_unitree with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_config_reads_build_no_runtime_for_unitree |
| 223 | factory = SpyFactory() | Assignment / annotation | Updates factory from SpyFactory(). | Evaluated in test_config_reads_build_no_runtime_for_unitree; state changes may affect later calls. | factory |
| 224 | with World(environ={}, unitree=UnitreeR1Adapter(runtime_factory=factory)) as w: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 225 | w.view() | Function or method call | Applies w.view to the configured arguments. | Runs when test_config_reads_build_no_runtime_for_unitree reaches the expression. | w.view |
| 226 | w.client.get("/api/config") | Function or method call | Applies w.client.get to '/api/config'. | Runs when test_config_reads_build_no_runtime_for_unitree reaches the expression. | w.client.get |
| 227 | assert factory.calls == 0 | Assertion | Checks factory.calls == 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 228 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | # ---- architecture -------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | def test_common_config_code_knows_no_robot(): | Function definition | Binds test_common_config_code_knows_no_robot with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_common_config_code_knows_no_robot |
| 234 | for rel in ("config/schema.py", "services/config_service.py", "models/config.py"): | Iteration | Binds rel for members of ('config/schema.py', 'services/config_service.py', 'models/config.py'). | Repeats the enclosed operations in test_common_config_code_knows_no_robot. | Loop body |
| 235 | text = (APP / rel).read_text() | API call | Invokes (APP / rel).read_text with the resolved arguments. | (APP / rel).read_text. Runs in test_common_config_code_knows_no_robot. | (APP / rel).read_text |
| 236 | tree = ast.parse(text) | Assignment / annotation | Updates tree from ast.parse(text). | Evaluated in test_common_config_code_knows_no_robot; state changes may affect later calls. | tree |
| 237 | strings = " ".join(n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str) | Assignment / annotation | Updates strings from ' '.join((n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str) and (not (isinstance(n, ast.Constant) and n is getattr(tr…. | Evaluated in test_common_config_code_knows_no_robot; state changes may affect later calls. | strings |
| 238 | and not (isinstance(n, ast.Constant) and n is getattr(tree.body[0], "value", None))) | Function or method call | Applies isinstance to n, ast.Constant. | Runs when test_common_config_code_knows_no_robot reaches the expression. | isinstance |
| 239 | for word in ("T2", "31 DoF", "/low_state", "low_state", "DASHBOARD_UNITREE", "R1Robot", "eth0"): | Iteration | Binds word for members of ('T2', '31 DoF', '/low_state', 'low_state', 'DASHBOARD_UNITREE', 'R1Robot', 'eth0'). | Repeats the enclosed operations in test_common_config_code_knows_no_robot. | Loop body |
| 240 | assert word not in strings, (rel, word) | Assertion | Checks word not in strings. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 241 | names = [a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names] | Assignment / annotation | Updates names from [a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names]. | Evaluated in test_common_config_code_knows_no_robot; state changes may affect later calls. | names |
| 242 | names += [n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module] | Assignment / annotation | Updates names from [n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module]. | Evaluated in test_common_config_code_knows_no_robot; state changes may affect later calls. | names |
| 243 | assert not [m for m in names if m.startswith(("app.robots.booster_t2", "app.robots.unitree_r1"))], rel | Assertion | Checks not [m for m in names if m.startswith(('app.robots.booster_t2', 'app.robots.unitree_r1'))]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | def test_no_field_can_enable_physical_execution_or_arm_a_robot(world): | Function definition | Binds test_no_field_can_enable_physical_execution_or_arm_a_robot with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_no_field_can_enable_physical_execution_or_arm_a_robot |
| 247 | editable = [k for k, f in world.fields().items() if f["editable"]] | Assignment / annotation | Updates editable from [k for k, f in world.fields().items() if f['editable']]. | Evaluated in test_no_field_can_enable_physical_execution_or_arm_a_robot; state changes may affect later calls. | editable |
| 248 | for word in ("physical", "accept", "arm", "initiali", "enable_commands", "dds", "safety", "bypass"): | Iteration | Binds word for members of ('physical', 'accept', 'arm', 'initiali', 'enable_commands', 'dds', 'safety', 'bypass'). | Repeats the enclosed operations in test_no_field_can_enable_physical_execution_or_arm_a_robot. | Loop body |
| 249 | assert not [k for k in editable if word in k.lower() and k != "dashboard.mock_mode"], word | Assertion | Checks not [k for k in editable if word in k.lower() and k != 'dashboard.mock_mode']. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-c26eda95aa8bf3"></a>

#### 10.405 Booster_T2/dashboard/backend/tests/test_config_persistence.py

- Package and format — · python · test/development. 377 lines.
- Role Stage 32: configuration persistence: precedence, atomic writes, revisions, import / export, rollback, safety..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/config.py](part_035.md#f-a7c0d68f6a4d1c), [Booster_T2/dashboard/backend/app/config/persistence.py](part_035.md#f-64e6a33bdae023), [Booster_T2/dashboard/backend/app/config/schema.py](part_035.md#f-c19f91981537a1), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/models/config.py](part_036.md#f-6c99e62fb7c914), [Booster_T2/dashboard/backend/app/models/runtime.py](part_037.md#f-4448b6ac67adf6), [Booster_T2/dashboard/backend/app/robots/booster_t2/config.py](part_038.md#f-84ec4e0967b45c), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/robots/unitree_r1/config.py](part_040.md#f-981096676fe3e9), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](part_040.md#f-283b9e3d572616), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90).
- Referenced by No incoming static filename match.
- Definitions App L28, path L62, write L66, issue_codes L71, _clean_env L76, test_no_config_file_means_defaults_and_nothing_written L84, test_a_valid_file_overrides_defaults_at_startup L92, test_environment_overrides_persisted_values_and_shows_both L104, test_an_invalid_file_is_not_applied_at_all L122, test_a_supported_old_schema_is_migrated L137, test_a_future_schema_is_refused_and_never_overwritten L146, test_a_save_is_atomic_versioned_human_readable_and_keeps_a_backup L161, test_a_failed_write_keeps_the_previous_file_and_changes_nothing L177, test_a_stale_revision_never_overwrites_a_newer_change L195, test_concurrent_writers_from_one_revision_one_wins L203, test_a_pending_restart_value_persists_and_is_active_after_restart L218, test_runtime_facts_and_secrets_are_never_written L228, test_export_import_round_trip L244, test_imports_that_reach_beyond_configuration_are_refused_whole L275, test_import_documents_are_bounded_and_strict L286, test_import_apply_needs_the_current_revision L298, test_rollback_restores_the_previous_persisted_values L309, _unitree_state L324, test_persistence_never_writes_into_the_unitree_project L330, test_persistence_never_writes_into_the_booster_project L346, test_the_default_data_directory_is_outside_every_robot_project L353, test_persistence_never_writes_into_a_registered_robot_workspace L363, __init__ L29, __enter__ L40, __exit__ L44, config L48, view L51, field L54, patch L57, boom L183, write_from_zero L207.

**Original source with line numbers**

```python
    1  """Stage 32: configuration persistence: precedence, atomic writes, revisions, import / export, rollback, safety."""
    2  
    3  from __future__ import annotations
    4  
    5  import json
    6  import os
    7  import subprocess
    8  import threading
    9  from pathlib import Path
   10  
   11  import pytest
   12  from fastapi.testclient import TestClient
   13  
   14  from app.config.persistence import BACKUP_FILE, CONFIG_FILE
   15  from app.config.schema import FieldSpec
   16  from app.config.settings import Settings
   17  from app.main import create_app
   18  from app.models.config import MAX_IMPORT_BYTES
   19  from app.robots.booster_t2 import BoosterT2Adapter
   20  from app.robots.registry import RobotRegistry
   21  from app.robots.unitree_r1 import UnitreeR1Adapter
   22  from tests.conftest import LOCAL, FakeRosFeed
   23  
   24  UNITREE_REPO = Path.home() / "robot_project" / "unitree_r1"
   25  STALE = "booster_t2.stale.robot_state_ms"
   26  
   27  
   28  class App:
   29      def __init__(self, data: Path | None, settings: Settings | None = None, extra_specs=None):
   30          self.data = data
   31          registry = RobotRegistry([BoosterT2Adapter(replay_root=Path("/nonexistent/rec")), UnitreeR1Adapter()])
   32          if extra_specs:  # test-only fields join the schema of every adapter-declared field
   33              original = registry.adapters()[0].config_fields
   34              registry.adapters()[0].config_fields = lambda: original() + extra_specs  # type: ignore[method-assign]
   35          base = settings or Settings(mock_mode=False)
   36          self.app = create_app(Settings(**{**base.__dict__, "data_dir": str(data) if data else None}), feed=FakeRosFeed().robot_live(),
   37                                run_background=False, registry=registry)
   38          self.client = TestClient(self.app, **LOCAL)
   39  
   40      def __enter__(self):
   41          self.client.__enter__()
   42          return self
   43  
   44      def __exit__(self, *exc):
   45          self.client.__exit__(*exc)
   46  
   47      @property
   48      def config(self):
   49          return self.app.state.services.config
   50  
   51      def view(self):
   52          return self.client.get("/api/config/schema").json()
   53  
   54      def field(self, key):
   55          return next(f for s in self.view()["sections"] for f in s["fields"] if f["key"] == key)
   56  
   57      def patch(self, values, revision=None):
   58          rev = self.view()["revision"] if revision is None else revision
   59          return self.client.patch("/api/config/values", json={"expected_revision": rev, "values": values})
   60  
   61  
   62  def path(data: Path) -> Path:
   63      return data / "config" / CONFIG_FILE
   64  
   65  
   66  def write(data: Path, doc) -> None:  # type: ignore[no-untyped-def]
   67      path(data).parent.mkdir(parents=True, exist_ok=True)
   68      path(data).write_text(doc if isinstance(doc, str) else json.dumps(doc))
   69  
   70  
   71  def issue_codes(view):
   72      return {i["code"] for i in view["issues"]}
   73  
   74  
   75  @pytest.fixture(autouse=True)
   76  def _clean_env(monkeypatch):
   77      for name in ("DASHBOARD_ROBOT_STALE_MS", "DASHBOARD_TELEMETRY_HZ", "DASHBOARD_MOCK_SCENARIO", "DASHBOARD_LOG_BUFFER"):
   78          monkeypatch.delenv(name, raising=False)
   79  
   80  
   81  # ---- load, precedence -------------------------------------------------------------------------------
   82  
   83  
   84  def test_no_config_file_means_defaults_and_nothing_written(tmp_path):
   85      with App(tmp_path) as a:
   86          view = a.view()
   87          assert view["revision"] == 0 and view["persistence"]["enabled"] and not view["persistence"]["loaded"]
   88          assert a.field(STALE)["effective_value"] == 1000 and a.field(STALE)["source"] == "default"
   89      assert not path(tmp_path).exists()
   90  
   91  
   92  def test_a_valid_file_overrides_defaults_at_startup(tmp_path):
   93      write(tmp_path, {"schema_version": 1, "revision": 4, "values": {"booster_t2": {"stale.robot_state_ms": 1500},
   94                                                                         "dashboard": {"telemetry_hz": 8.0, "log_buffer_size": 300}}})
   95      with App(tmp_path) as a:
   96          f = a.field(STALE)
   97          assert (f["effective_value"], f["source"], f["pending_restart"]) == (1500, "persisted", False)
   98          services = a.app.state.services
   99          assert services.settings.robot_stale_ms == 1500 and services.hub.rate_hz == 8.0  # applied before the services were built
  100          assert a.view()["revision"] == 4 and a.view()["persistence"]["loaded"]
  101          assert len(services.logs.query(limit=2000)) <= 300 and services.logs._entries.maxlen == 300  # noqa: SLF001
  102  
  103  
  104  def test_environment_overrides_persisted_values_and_shows_both(tmp_path, monkeypatch):
  105      write(tmp_path, {"schema_version": 1, "revision": 1, "values": {"booster_t2": {"stale.robot_state_ms": 1500}}})
  106      monkeypatch.setenv("DASHBOARD_ROBOT_STALE_MS", "2000")
  107      with App(tmp_path, Settings(mock_mode=False, robot_stale_ms=2000)) as a:
  108          f = a.field(STALE)
  109          assert (f["effective_value"], f["configured_value"], f["source"], f["pending_restart"]) == (2000, 1500, "environment", False)
  110          assert a.app.state.services.settings.robot_stale_ms == 2000
  111  
  112  
  113  @pytest.mark.parametrize("doc,why", [
  114      ("{not json", "not valid JSON"),
  115      ({"schema_version": 1, "values": {"booster_t2": {"stale.robot_state_ms": 5}}}, "invalid"),  # below the minimum
  116      ({"schema_version": 1, "values": {"booster_t2": {"limits.vx_max": 3.0}}}, "read_only"),  # safety limit
  117      ({"schema_version": 1, "values": {"protected": {"booster_t2.hardware_acceptance": "ACCEPTED"}}}, "protected"),
  118      ({"schema_version": 1, "values": {"common": {"physical_execution": True}}}, "unknown"),
  119      ({"schema_version": 1, "values": {"dashboard": {"telemetry_hz": 8.0}}, "exec": "rm -rf /"}, "unknown top-level"),
  120      ([1, 2], "JSON object"),
  121  ])
  122  def test_an_invalid_file_is_not_applied_at_all(tmp_path, doc, why):
  123      valid_neighbour = {"dashboard": {"telemetry_hz": 9.0}}
  124      if isinstance(doc, dict) and "values" in doc:
  125          doc = {**doc, "values": {**valid_neighbour, **doc["values"]}}
  126      write(tmp_path, doc)
  127      before = path(tmp_path).read_bytes()
  128      with App(tmp_path) as a:
  129          view = a.view()
  130          assert "persisted_config_invalid" in issue_codes(view) and why in json.dumps(view["issues"])
  131          assert a.field("dashboard.telemetry_hz")["effective_value"] == 5.0  # nothing partly applied
  132          assert a.app.state.services.hub.rate_hz == 5.0
  133          assert a.field("protected.booster_t2.hardware_acceptance")["effective_value"] == "NOT_ACCEPTED"
  134      assert path(tmp_path).read_bytes() == before  # kept as it was
  135  
  136  
  137  def test_a_supported_old_schema_is_migrated(tmp_path):
  138      write(tmp_path, {"schema_version": 0, "values": {"booster_t2.stale.robot_state_ms": 1200}})
  139      with App(tmp_path) as a:
  140          assert a.field(STALE)["effective_value"] == 1200 and "persisted_config_migrated" in issue_codes(a.view())
  141          assert a.patch({"dashboard.telemetry_hz": 6}).status_code == 200
  142      saved = json.loads(path(tmp_path).read_text())
  143      assert saved["schema_version"] == 1 and saved["values"]["booster_t2"] == {"stale.robot_state_ms": 1200}
  144  
  145  
  146  def test_a_future_schema_is_refused_and_never_overwritten(tmp_path):
  147      write(tmp_path, {"schema_version": 2, "revision": 9, "values": {"dashboard": {"telemetry_hz": 12.0}}})
  148      before = path(tmp_path).read_bytes()
  149      with App(tmp_path) as a:
  150          view = a.view()
  151          assert "persisted_config_invalid" in issue_codes(view) and "not overwritten" in json.dumps(view["issues"])
  152          assert a.field("dashboard.telemetry_hz")["effective_value"] == 5.0 and not view["persistence"]["enabled"]
  153          r = a.patch({"dashboard.telemetry_hz": 6})
  154          assert (r.status_code, r.json()["detail"]["code"]) == (503, "CAPABILITY_UNAVAILABLE")
  155      assert path(tmp_path).read_bytes() == before
  156  
  157  
  158  # ---- saving -----------------------------------------------------------------------------------------
  159  
  160  
  161  def test_a_save_is_atomic_versioned_human_readable_and_keeps_a_backup(tmp_path):
  162      with App(tmp_path) as a:
  163          assert a.patch({"dashboard.telemetry_hz": 6}).json()["revision"] == 1
  164          first = path(tmp_path).read_text()
  165          assert a.patch({STALE: 1500}).json()["revision"] == 2
  166          assert a.patch({"booster_t2.teleop_defaults.vx": 0.1}).json()["revision"] == 3
  167      doc = json.loads(path(tmp_path).read_text())
  168      assert doc["schema_version"] == 1 and doc["revision"] == 3 and "saved_at" in doc
  169      assert doc["values"] == {"booster_t2": {"stale.robot_state_ms": 1500, "teleop_defaults.vx": 0.1}, "dashboard": {"telemetry_hz": 6.0}}
  170      assert path(tmp_path).read_text().startswith("{\n  ")  # indented, readable
  171      assert json.loads((tmp_path / "config" / BACKUP_FILE).read_text())["revision"] == 2
  172      assert json.loads(first)["revision"] == 1
  173      assert sorted(p.name for p in (tmp_path / "config").iterdir()) == sorted([BACKUP_FILE, CONFIG_FILE])  # no temp file left
  174  
  175  
  176  @pytest.mark.parametrize("fail_on", ["replace", "fsync"])
  177  def test_a_failed_write_keeps_the_previous_file_and_changes_nothing(tmp_path, fail_on):
  178      with App(tmp_path) as a:
  179          a.patch({"dashboard.telemetry_hz": 6})
  180          before = path(tmp_path).read_bytes()
  181          store = a.config._store  # noqa: SLF001
  182  
  183          def boom(*args):
  184              raise OSError("disk full")
  185  
  186          setattr(store, fail_on, boom)
  187          r = a.patch({"dashboard.telemetry_hz": 9})
  188          assert (r.status_code, r.json()["detail"]["code"]) == (503, "CAPABILITY_UNAVAILABLE")
  189          assert a.view()["revision"] == 1 and a.app.state.services.hub.rate_hz == 6.0  # not applied
  190          assert a.field("dashboard.telemetry_hz")["effective_value"] == 6.0
  191      assert path(tmp_path).read_bytes() == before
  192      assert sorted(p.name for p in (tmp_path / "config").iterdir() if p.name.endswith(".tmp")) == []
  193  
  194  
  195  def test_a_stale_revision_never_overwrites_a_newer_change(tmp_path):
  196      with App(tmp_path) as a:
  197          assert a.patch({"dashboard.telemetry_hz": 6}, revision=0).status_code == 200
  198          r = a.patch({"dashboard.telemetry_hz": 7}, revision=0)
  199          assert (r.status_code, r.json()["detail"]["code"]) == (409, "REVISION_CONFLICT")
  200      assert json.loads(path(tmp_path).read_text())["values"]["dashboard"]["telemetry_hz"] == 6.0
  201  
  202  
  203  def test_concurrent_writers_from_one_revision_one_wins(tmp_path):
  204      with App(tmp_path) as a:
  205          results: list[int] = []
  206  
  207          def write_from_zero(hz):  # type: ignore[no-untyped-def]
  208              results.append(a.client.patch("/api/config/values", json={"expected_revision": 0, "values": {"dashboard.telemetry_hz": hz}}).status_code)
  209  
  210          threads = [threading.Thread(target=write_from_zero, args=(hz,)) for hz in (6, 7, 8, 9)]
  211          for t in threads:
  212              t.start()
  213          for t in threads:
  214              t.join()
  215          assert sorted(results) == [200, 409, 409, 409] and a.view()["revision"] == 1
  216  
  217  
  218  def test_a_pending_restart_value_persists_and_is_active_after_restart(tmp_path):
  219      with App(tmp_path) as a:
  220          assert a.patch({STALE: 1700}).json()["pending_restart"] == [STALE]
  221          f = a.field(STALE)
  222          assert (f["effective_value"], f["configured_value"], f["pending_restart"]) == (1000, 1700, True)  # pending, not active
  223      with App(tmp_path) as b:  # the restart
  224          f = b.field(STALE)
  225          assert (f["effective_value"], f["configured_value"], f["pending_restart"], f["source"]) == (1700, None, False, "persisted")
  226  
  227  
  228  def test_runtime_facts_and_secrets_are_never_written(tmp_path):
  229      secret = FieldSpec("booster_t2.test_token", "booster_t2", "Test token", "str", lambda s: "", "", robot_id="booster_t2",
  230                         editable=True, sensitive=True)
  231      with App(tmp_path, extra_specs=[secret]) as a:
  232          assert a.patch({"booster_t2.test_token": "s3cr3t-value", "dashboard.telemetry_hz": 6}).status_code == 200
  233          assert a.field("booster_t2.test_token")["configured_value"] == "[REDACTED]"
  234          exported = a.client.get("/api/config/export").json()
  235      text = path(tmp_path).read_text() + json.dumps(exported)
  236      for forbidden in ("s3cr3t", "test_token", "protected", "hardware_acceptance", "physical", "armed", "initialized", "active_robot",
  237                        "runtime_state", "connection_state", "dds"):
  238          assert forbidden not in text, forbidden
  239  
  240  
  241  # ---- export / import --------------------------------------------------------------------------------
  242  
  243  
  244  def test_export_import_round_trip(tmp_path):
  245      with App(tmp_path / "a") as a:
  246          a.patch({"dashboard.telemetry_hz": 6, STALE: 1500, "booster_t2.ros_namespace": "/lab"})
  247          exported = a.client.get("/api/config/export").json()
  248      assert exported["values"] == {"booster_t2": {"ros_namespace": "/lab", "stale.robot_state_ms": 1500}, "dashboard": {"telemetry_hz": 6.0}}
  249      with App(tmp_path / "b") as b:
  250          content = json.dumps(exported)
  251          preview = b.client.post("/api/config/import/preview", json={"content": content}).json()
  252          assert preview["can_apply"] and {c["key"] for c in preview["changes"]} == {"dashboard.telemetry_hz", STALE, "booster_t2.ros_namespace"}
  253          assert {c["key"]: c["restart_required"] for c in preview["changes"]}[STALE] is True
  254          assert b.view()["revision"] == 0 and not path(tmp_path / "b").exists()  # a preview changes nothing
  255          applied = b.client.post("/api/config/import/apply", json={"content": content, "expected_revision": 0}).json()
  256          assert applied["revision"] == 1 and b.client.get("/api/config/export").json()["values"] == exported["values"]
  257  
  258  
  259  @pytest.mark.parametrize("values,reason", [
  260      ({"protected": {"booster_t2.hardware_acceptance": "ACCEPTED"}}, "protected"),
  261      ({"protected": {"physical_execution_policy": "allow"}}, "protected"),
  262      ({"protected": {"unitree_r1.prerequisite.armed": True}}, "protected"),
  263      ({"booster_t2": {"hardware_acceptance": "ACCEPTED"}}, "unknown"),
  264      ({"common": {"physical_execution": True}}, "unknown"),
  265      ({"booster_t2": {"limits.vx_max": 9.0}}, "read_only"),
  266      ({"unitree_r1": {"initialize_dds": True}}, "read_only"),
  267      ({"../../etc": {"passwd": "x"}}, "unknown"),
  268      ({"dashboard": {"../telemetry_hz": 6}}, "unknown"),
  269      ({"dashboard": {"telemetry_hz/../../x": 6}}, "unknown"),
  270      ({"dashboard": {"data_dir": "/home/member1/robot_project/unitree_r1"}}, "read_only"),
  271      ({"booster_t2": {"ros_namespace": "$(rm -rf ~)"}}, "invalid"),
  272      ({"dashboard": {"mock_scenario": "__import__('os')"}}, "invalid"),
  273      ({"dashboard": {"telemetry_hz": {"$eval": "1+1"}}}, "invalid"),
  274  ])
  275  def test_imports_that_reach_beyond_configuration_are_refused_whole(tmp_path, values, reason):
  276      content = json.dumps({"schema_version": 1, "values": {"dashboard": {"log_buffer_size": 500}, **values}})
  277      with App(tmp_path) as a:
  278          preview = a.client.post("/api/config/import/preview", json={"content": content}).json()
  279          assert not preview["can_apply"] and reason in {r["reason"] for r in preview["rejected"]}
  280          r = a.client.post("/api/config/import/apply", json={"content": content, "expected_revision": 0})
  281          assert r.status_code == 422 and a.view()["revision"] == 0
  282          assert a.field("dashboard.log_buffer_size")["configured_value"] is None  # the valid neighbour was not applied either
  283      assert not path(tmp_path).exists()
  284  
  285  
  286  def test_import_documents_are_bounded_and_strict(tmp_path):
  287      with App(tmp_path) as a:
  288          post = lambda content: a.client.post("/api/config/import/preview", json={"content": content})  # noqa: E731
  289          base = json.dumps({"schema_version": 1, "values": {}, "note": ""})
  290          exact = base.replace('"note": ""', '"note": "' + "x" * (MAX_IMPORT_BYTES - len(base)) + '"')
  291          assert len(exact.encode()) == MAX_IMPORT_BYTES and post(exact).status_code == 200  # the exact limit
  292          assert post(exact.replace('"note": "', '"note": "x', 1)).status_code == 422  # one byte over
  293          for bad in ('{"schema_version": 3, "values": {}}', '{"values": {"dashboard": {"telemetry_hz": NaN}}}', "[]", "not json"):
  294              assert post(bad).status_code == 422, bad
  295          assert a.client.post("/api/config/import/preview", json={"content": "{}", "path": "/etc/passwd"}).status_code == 422
  296  
  297  
  298  def test_import_apply_needs_the_current_revision(tmp_path):
  299      content = json.dumps({"schema_version": 1, "values": {"dashboard": {"telemetry_hz": 6}}})
  300      with App(tmp_path) as a:
  301          a.patch({"dashboard.log_buffer_size": 500})
  302          r = a.client.post("/api/config/import/apply", json={"content": content, "expected_revision": 0})
  303          assert (r.status_code, r.json()["detail"]["code"]) == (409, "REVISION_CONFLICT")
  304  
  305  
  306  # ---- rollback ----------------------------------------------------------------------------------------
  307  
  308  
  309  def test_rollback_restores_the_previous_persisted_values(tmp_path):
  310      with App(tmp_path) as a:
  311          assert a.client.post("/api/config/rollback", json={"expected_revision": 0}).status_code == 404  # nothing to roll back to
  312          a.patch({"dashboard.telemetry_hz": 6})
  313          a.patch({"dashboard.telemetry_hz": 9, STALE: 1500})
  314          assert a.app.state.services.hub.rate_hz == 9.0
  315          r = a.client.post("/api/config/rollback", json={"expected_revision": 2}).json()
  316          assert r["revision"] == 3 and a.app.state.services.hub.rate_hz == 6.0  # the live value is applied again
  317          assert a.field(STALE)["configured_value"] is None and a.field("dashboard.telemetry_hz")["effective_value"] == 6.0
  318      assert json.loads(path(tmp_path).read_text())["values"] == {"dashboard": {"telemetry_hz": 6.0}}
  319  
  320  
  321  # ---- where persistence may write ---------------------------------------------------------------------
  322  
  323  
  324  def _unitree_state():  # type: ignore[no-untyped-def]
  325      if not UNITREE_REPO.exists():
  326          return None
  327      return subprocess.run(["git", "-C", str(UNITREE_REPO), "status", "--short"], capture_output=True, text=True).stdout
  328  
  329  
  330  def test_persistence_never_writes_into_the_unitree_project(tmp_path):
  331      before = _unitree_state()
  332      target = UNITREE_REPO / "dashboard_data"
  333      with App(target) as a:
  334          view = a.view()
  335          assert not view["persistence"]["enabled"] and "persistence_refused" in issue_codes(view)
  336          r = a.patch({"dashboard.telemetry_hz": 6})
  337          assert r.status_code == 503
  338          content = json.dumps({"schema_version": 1, "values": {"dashboard": {"telemetry_hz": 6}}})
  339          assert a.client.post("/api/config/import/apply", json={"content": content, "expected_revision": 0}).status_code == 503
  340          replay = '{"type": "replay_session", "schema_version": 1, "session_id": "u", "robot_id": "unitree_r1"}\n' \
  341                   '{"sequence": 1, "timestamp_ns": 1, "stream": "imu", "payload": {}}'
  342          assert a.client.post("/api/replay/import", json={"file_name": "u", "content": replay}).status_code == 503
  343      assert not target.exists() and _unitree_state() == before
  344  
  345  
  346  def test_persistence_never_writes_into_the_booster_project(tmp_path):
  347      target = Path(BoosterT2Adapter().descriptor.workspace) / "dashboard_data_test"
  348      with App(target) as a:
  349          assert a.patch({"dashboard.telemetry_hz": 6}).status_code == 503
  350      assert not target.exists()
  351  
  352  
  353  def test_the_default_data_directory_is_outside_every_robot_project(monkeypatch):
  354      from app.config.settings import load_settings
  355  
  356      monkeypatch.delenv("DASHBOARD_DATA_DIR", raising=False)
  357      data = Path(load_settings().data_dir).resolve()
  358      for root in (UNITREE_REPO, Path(BoosterT2Adapter().descriptor.workspace)):
  359          assert root.resolve() not in data.parents and data != root.resolve()
  360      assert str(data).startswith(os.path.expanduser("~"))
  361  
  362  
  363  def test_persistence_never_writes_into_a_registered_robot_workspace(tmp_path):
  364      """Same rule with a stand-in R1 workspace, so a regression can never touch the real Unitree project."""
  365      from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory
  366  
  367      fake_r1 = tmp_path / "fake_unitree_r1"
  368      fake_r1.mkdir()
  369      unitree = UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=UnitreeR1RuntimeConfig(workspace=fake_r1)))
  370      registry = RobotRegistry([BoosterT2Adapter(replay_root=Path("/nonexistent/rec")), unitree])
  371      app = create_app(Settings(mock_mode=False, data_dir=str(fake_r1 / "dashboard_data")), feed=FakeRosFeed().robot_live(),
  372                       run_background=False, registry=registry)
  373      with TestClient(app, **LOCAL) as client:
  374          rev = client.get("/api/config/schema").json()["revision"]
  375          r = client.patch("/api/config/values", json={"expected_revision": rev, "values": {"dashboard.telemetry_hz": 6}})
  376          assert r.status_code == 503
  377      assert list(fake_r1.iterdir()) == []
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 32: configuration persistence: precedence, atomic writes, revisions, import / export, rollback, safety.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import subprocess | Python import | import subprocess | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from app.config.persistence import BACKUP_FILE, CONFIG_FILE | Python import | from app.config.persistence import BACKUP_FILE, CONFIG_FILE | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from app.config.schema import FieldSpec | Python import | from app.config.schema import FieldSpec | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.models.config import MAX_IMPORT_BYTES | Python import | from app.models.config import MAX_IMPORT_BYTES | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.robots.unitree_r1 import UnitreeR1Adapter | Python import | from app.robots.unitree_r1 import UnitreeR1Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from tests.conftest import LOCAL, FakeRosFeed | Python import | from tests.conftest import LOCAL, FakeRosFeed | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | UNITREE_REPO = Path.home() / "robot_project" / "unitree_r1" | Assignment / annotation | Updates UNITREE_REPO from Path.home() / 'robot_project' / 'unitree_r1'. | Evaluated in module / file scope; state changes may affect later calls. | UNITREE_REPO |
| 25 | STALE = "booster_t2.stale.robot_state_ms" | Assignment / annotation | Updates STALE from 'booster_t2.stale.robot_state_ms'. | Evaluated in module / file scope; state changes may affect later calls. | STALE |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | class App: | Class definition | Binds App with bases object. | Class body is evaluated when the definition is reached. | App |
| 29 | def __init__(self, data: Path \| None, settings: Settings \| None = None, extra_specs=None): | Function definition | Binds __init__ with arguments self, data: Path \| None, settings: Settings \| None=None, extra_specs=None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 30 | self.data = data | Assignment / annotation | Updates self.data from data. | Evaluated in App.__init__; state changes may affect later calls. | self.data |
| 31 | registry = RobotRegistry([BoosterT2Adapter(replay_root=Path("/nonexistent/rec")), UnitreeR1Adapter()]) | Assignment / annotation | Updates registry from RobotRegistry([BoosterT2Adapter(replay_root=Path('/nonexistent/rec')), UnitreeR1Adapter()]). | Evaluated in App.__init__; state changes may affect later calls. | registry |
| 32 | if extra_specs:  # test-only fields join the schema of every adapter-declared field | Conditional | Checks extra_specs. | Only the matching branch executes in App.__init__. | Branch body |
| 33 | original = registry.adapters()[0].config_fields | Assignment / annotation | Updates original from registry.adapters()[0].config_fields. | Evaluated in App.__init__; state changes may affect later calls. | original |
| 34 | registry.adapters()[0].config_fields = lambda: original() + extra_specs  # type: ignore[method-assign] | Assignment / annotation | Updates registry.adapters()[0].config_fields from lambda: original() + extra_specs. | Evaluated in App.__init__; state changes may affect later calls. | registry.adapters()[0].config_fields |
| 35 | base = settings or Settings(mock_mode=False) | Assignment / annotation | Updates base from settings or Settings(mock_mode=False). | Evaluated in App.__init__; state changes may affect later calls. | base |
| 36 | self.app = create_app(Settings(**{**base.__dict__, "data_dir": str(data) if data else None}), feed=FakeRosFeed().robot_live(), | Assignment / annotation | Updates self.app from create_app(Settings(**{**base.__dict__, 'data_dir': str(data) if data else None}), feed=FakeRosFeed().robot_live(), run_background=False, registry=registry). | Evaluated in App.__init__; state changes may affect later calls. | self.app |
| 37 | run_background=False, registry=registry) | Statement / continuation | Contributes run_background=False, registry=registry) to the surrounding expression, declaration or configuration. | Interpreted in App.__init__; effects depend on adjacent lines. | Enclosing construct |
| 38 | self.client = TestClient(self.app, **LOCAL) | Assignment / annotation | Updates self.client from TestClient(self.app, **LOCAL). | Evaluated in App.__init__; state changes may affect later calls. | self.client |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | def __enter__(self): | Function definition | Binds __enter__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __enter__ |
| 41 | self.client.__enter__() | Function or method call | Applies self.client.__enter__ to the configured arguments. | Runs when App.__enter__ reaches the expression. | self.client.__enter__ |
| 42 | return self | Return | Exits with self. | Control and any result return to the caller. | Caller |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | def __exit__(self, *exc): | Function definition | Binds __exit__ with arguments self, *exc . | Defines the callable during module or class initialization; body runs on invocation. | __exit__ |
| 45 | self.client.__exit__(*exc) | Function or method call | Applies self.client.__exit__ to *exc. | Runs when App.__exit__ reaches the expression. | self.client.__exit__ |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in App; effects depend on adjacent lines. | Enclosing construct |
| 48 | def config(self): | Function definition | Binds config with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | config |
| 49 | return self.app.state.services.config | Return | Exits with self.app.state.services.config. | Control and any result return to the caller. | Caller |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | def view(self): | Function definition | Binds view with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | view |
| 52 | return self.client.get("/api/config/schema").json() | Return | Exits with self.client.get('/api/config/schema').json(). | Control and any result return to the caller. | Caller |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | def field(self, key): | Function definition | Binds field with arguments self, key . | Defines the callable during module or class initialization; body runs on invocation. | field |
| 55 | return next(f for s in self.view()["sections"] for f in s["fields"] if f["key"] == key) | Return | Exits with next((f for s in self.view()['sections'] for f in s['fields'] if f['key'] == key)). | Control and any result return to the caller. | Caller |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | def patch(self, values, revision=None): | Function definition | Binds patch with arguments self, values, revision=None . | Defines the callable during module or class initialization; body runs on invocation. | patch |
| 58 | rev = self.view()["revision"] if revision is None else revision | Assignment / annotation | Updates rev from self.view()['revision'] if revision is None else revision. | Evaluated in App.patch; state changes may affect later calls. | rev |
| 59 | return self.client.patch("/api/config/values", json={"expected_revision": rev, "values": values}) | Return | Exits with self.client.patch('/api/config/values', json={'expected_revision': rev, 'values': values}). | Control and any result return to the caller. | Caller |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | def path(data: Path) -&gt; Path: | Function definition | Binds path with arguments data: Path . | Defines the callable during module or class initialization; body runs on invocation. | path |
| 63 | return data / "config" / CONFIG_FILE | Return | Exits with data / 'config' / CONFIG_FILE. | Control and any result return to the caller. | Caller |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | def write(data: Path, doc) -&gt; None:  # type: ignore[no-untyped-def] | Function definition | Binds write with arguments data: Path, doc . | Defines the callable during module or class initialization; body runs on invocation. | write |
| 67 | path(data).parent.mkdir(parents=True, exist_ok=True) | Function or method call | Applies path(data).parent.mkdir to the configured arguments. | Runs when write reaches the expression. | path(data).parent.mkdir |
| 68 | path(data).write_text(doc if isinstance(doc, str) else json.dumps(doc)) | Function or method call | Applies path(data).write_text to doc if isinstance(doc, str) else json.dumps(doc). | Runs when write reaches the expression. | path(data).write_text |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | def issue_codes(view): | Function definition | Binds issue_codes with arguments view . | Defines the callable during module or class initialization; body runs on invocation. | issue_codes |
| 72 | return {i["code"] for i in view["issues"]} | Return | Exits with {i['code'] for i in view['issues']}. | Control and any result return to the caller. | Caller |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | @pytest.fixture(autouse=True) | Function or method call | Applies pytest.fixture to the configured arguments. | Runs when module / file scope reaches the expression. | pytest.fixture |
| 76 | def _clean_env(monkeypatch): | Function definition | Binds _clean_env with arguments monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | _clean_env |
| 77 | for name in ("DASHBOARD_ROBOT_STALE_MS", "DASHBOARD_TELEMETRY_HZ", "DASHBOARD_MOCK_SCENARIO", "DASHBOARD_LOG_BUFFER"): | Iteration | Binds name for members of ('DASHBOARD_ROBOT_STALE_MS', 'DASHBOARD_TELEMETRY_HZ', 'DASHBOARD_MOCK_SCENARIO', 'DASHBOARD_LOG_BUFFER'). | Repeats the enclosed operations in _clean_env. | Loop body |
| 78 | monkeypatch.delenv(name, raising=False) | Function or method call | Applies monkeypatch.delenv to name. | Runs when _clean_env reaches the expression. | monkeypatch.delenv |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | # ---- load, precedence ------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | def test_no_config_file_means_defaults_and_nothing_written(tmp_path): | Function definition | Binds test_no_config_file_means_defaults_and_nothing_written with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_no_config_file_means_defaults_and_nothing_written |
| 85 | with App(tmp_path) as a: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 86 | view = a.view() | Assignment / annotation | Updates view from a.view(). | Evaluated in test_no_config_file_means_defaults_and_nothing_written; state changes may affect later calls. | view |
| 87 | assert view["revision"] == 0 and view["persistence"]["enabled"] and not view["persistence"]["loaded"] | Assertion | Checks view['revision'] == 0 and view['persistence']['enabled'] and (not view['persistence']['loaded']). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 88 | assert a.field(STALE)["effective_value"] == 1000 and a.field(STALE)["source"] == "default" | Assertion | Checks a.field(STALE)['effective_value'] == 1000 and a.field(STALE)['source'] == 'default'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 89 | assert not path(tmp_path).exists() | Assertion | Checks not path(tmp_path).exists(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | def test_a_valid_file_overrides_defaults_at_startup(tmp_path): | Function definition | Binds test_a_valid_file_overrides_defaults_at_startup with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_a_valid_file_overrides_defaults_at_startup |
| 93 | write(tmp_path, {"schema_version": 1, "revision": 4, "values": {"booster_t2": {"stale.robot_state_ms": 1500}, | Function or method call | Applies write to tmp_path, {'schema_version': 1, 'revision': 4, 'values': {'booster_t2': {'stale.robot_state_ms': 1500}, 'dashboard': {'telemetry_hz': 8.0, 'log_…. | Runs when test_a_valid_file_overrides_defaults_at_startup reaches the expression. | write |
| 94 | "dashboard": {"telemetry_hz": 8.0, "log_buffer_size": 300}}}) | Statement / continuation | Contributes "dashboard": {"telemetry_hz": 8.0, "log_buffer_size": 300}}}) to the surrounding expression, declaration or configuration. | Interpreted in test_a_valid_file_overrides_defaults_at_startup; effects depend on adjacent lines. | Enclosing construct |
| 95 | with App(tmp_path) as a: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 96 | f = a.field(STALE) | Assignment / annotation | Updates f from a.field(STALE). | Evaluated in test_a_valid_file_overrides_defaults_at_startup; state changes may affect later calls. | f |
| 97 | assert (f["effective_value"], f["source"], f["pending_restart"]) == (1500, "persisted", False) | Assertion | Checks (f['effective_value'], f['source'], f['pending_restart']) == (1500, 'persisted', False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 98 | services = a.app.state.services | Assignment / annotation | Updates services from a.app.state.services. | Evaluated in test_a_valid_file_overrides_defaults_at_startup; state changes may affect later calls. | services |
| 99 | assert services.settings.robot_stale_ms == 1500 and services.hub.rate_hz == 8.0  # applied before the services were built | Assertion | Checks services.settings.robot_stale_ms == 1500 and services.hub.rate_hz == 8.0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 100 | assert a.view()["revision"] == 4 and a.view()["persistence"]["loaded"] | Assertion | Checks a.view()['revision'] == 4 and a.view()['persistence']['loaded']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 101 | assert len(services.logs.query(limit=2000)) &lt;= 300 and services.logs._entries.maxlen == 300  # noqa: SLF001 | Assertion | Checks len(services.logs.query(limit=2000)) &lt;= 300 and services.logs._entries.maxlen == 300. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | def test_environment_overrides_persisted_values_and_shows_both(tmp_path, monkeypatch): | Function definition | Binds test_environment_overrides_persisted_values_and_shows_both with arguments tmp_path, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_environment_overrides_persisted_values_and_shows_both |
| 105 | write(tmp_path, {"schema_version": 1, "revision": 1, "values": {"booster_t2": {"stale.robot_state_ms": 1500}}}) | Function or method call | Applies write to tmp_path, {'schema_version': 1, 'revision': 1, 'values': {'booster_t2': {'stale.robot_state_ms': 1500}}}. | Runs when test_environment_overrides_persisted_values_and_shows_both reaches the expression. | write |
| 106 | monkeypatch.setenv("DASHBOARD_ROBOT_STALE_MS", "2000") | Function or method call | Applies monkeypatch.setenv to 'DASHBOARD_ROBOT_STALE_MS', '2000'. | Runs when test_environment_overrides_persisted_values_and_shows_both reaches the expression. | monkeypatch.setenv |
| 107 | with App(tmp_path, Settings(mock_mode=False, robot_stale_ms=2000)) as a: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 108 | f = a.field(STALE) | Assignment / annotation | Updates f from a.field(STALE). | Evaluated in test_environment_overrides_persisted_values_and_shows_both; state changes may affect later calls. | f |
| 109 | assert (f["effective_value"], f["configured_value"], f["source"], f["pending_restart"]) == (2000, 1500, "environment", False) | Assertion | Checks (f['effective_value'], f['configured_value'], f['source'], f['pending_restart']) == (2000, 1500, 'environment', False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 110 | assert a.app.state.services.settings.robot_stale_ms == 2000 | Assertion | Checks a.app.state.services.settings.robot_stale_ms == 2000. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | @pytest.mark.parametrize("doc,why", [ | Function or method call | Applies pytest.mark.parametrize to 'doc,why', [('{not json', 'not valid JSON'), ({'schema_version': 1, 'values': {'booster_t2': {'stale.robot_state_ms': 5}}}, 'invalid'), ({'schem…. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 114 | ("{not json", "not valid JSON"), | Statement / continuation | Contributes ("{not json", "not valid JSON"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | ({"schema_version": 1, "values": {"booster_t2": {"stale.robot_state_ms": 5}}}, "invalid"),  # below the minimum | Statement / continuation | Contributes ({"schema_version": 1, "values": {"booster_t2": {"stale.robot_state_ms": 5}}}, "invalid"), # below the minimum to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | ({"schema_version": 1, "values": {"booster_t2": {"limits.vx_max": 3.0}}}, "read_only"),  # safety limit | Statement / continuation | Contributes ({"schema_version": 1, "values": {"booster_t2": {"limits.vx_max": 3.0}}}, "read_only"), # safety limit to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | ({"schema_version": 1, "values": {"protected": {"booster_t2.hardware_acceptance": "ACCEPTED"}}}, "protected"), | Statement / continuation | Contributes ({"schema_version": 1, "values": {"protected": {"booster_t2.hardware_acceptance": "ACCEPTED"}}}, "protected"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | ({"schema_version": 1, "values": {"common": {"physical_execution": True}}}, "unknown"), | Statement / continuation | Contributes ({"schema_version": 1, "values": {"common": {"physical_execution": True}}}, "unknown"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | ({"schema_version": 1, "values": {"dashboard": {"telemetry_hz": 8.0}}, "exec": "rm -rf /"}, "unknown top-level"), | Statement / continuation | Contributes ({"schema_version": 1, "values": {"dashboard": {"telemetry_hz": 8.0}}, "exec": "rm -rf /"}, "unknown top-level"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | ([1, 2], "JSON object"), | Statement / continuation | Contributes ([1, 2], "JSON object"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | def test_an_invalid_file_is_not_applied_at_all(tmp_path, doc, why): | Function definition | Binds test_an_invalid_file_is_not_applied_at_all with arguments tmp_path, doc, why . | Defines the callable during module or class initialization; body runs on invocation. | test_an_invalid_file_is_not_applied_at_all |
| 123 | valid_neighbour = {"dashboard": {"telemetry_hz": 9.0}} | Assignment / annotation | Updates valid_neighbour from {'dashboard': {'telemetry_hz': 9.0}}. | Evaluated in test_an_invalid_file_is_not_applied_at_all; state changes may affect later calls. | valid_neighbour |
| 124 | if isinstance(doc, dict) and "values" in doc: | Conditional | Checks isinstance(doc, dict) and 'values' in doc. | Only the matching branch executes in test_an_invalid_file_is_not_applied_at_all. | Branch body |
| 125 | doc = {**doc, "values": {**valid_neighbour, **doc["values"]}} | Assignment / annotation | Updates doc from {**doc, 'values': {**valid_neighbour, **doc['values']}}. | Evaluated in test_an_invalid_file_is_not_applied_at_all; state changes may affect later calls. | doc |
| 126 | write(tmp_path, doc) | Function or method call | Applies write to tmp_path, doc. | Runs when test_an_invalid_file_is_not_applied_at_all reaches the expression. | write |
| 127 | before = path(tmp_path).read_bytes() | Assignment / annotation | Updates before from path(tmp_path).read_bytes(). | Evaluated in test_an_invalid_file_is_not_applied_at_all; state changes may affect later calls. | before |
| 128 | with App(tmp_path) as a: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 129 | view = a.view() | Assignment / annotation | Updates view from a.view(). | Evaluated in test_an_invalid_file_is_not_applied_at_all; state changes may affect later calls. | view |
| 130 | assert "persisted_config_invalid" in issue_codes(view) and why in json.dumps(view["issues"]) | Assertion | Checks 'persisted_config_invalid' in issue_codes(view) and why in json.dumps(view['issues']). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 131 | assert a.field("dashboard.telemetry_hz")["effective_value"] == 5.0  # nothing partly applied | Assertion | Checks a.field('dashboard.telemetry_hz')['effective_value'] == 5.0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 132 | assert a.app.state.services.hub.rate_hz == 5.0 | Assertion | Checks a.app.state.services.hub.rate_hz == 5.0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 133 | assert a.field("protected.booster_t2.hardware_acceptance")["effective_value"] == "NOT_ACCEPTED" | Assertion | Checks a.field('protected.booster_t2.hardware_acceptance')['effective_value'] == 'NOT_ACCEPTED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 134 | assert path(tmp_path).read_bytes() == before  # kept as it was | Assertion | Checks path(tmp_path).read_bytes() == before. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | def test_a_supported_old_schema_is_migrated(tmp_path): | Function definition | Binds test_a_supported_old_schema_is_migrated with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_a_supported_old_schema_is_migrated |
| 138 | write(tmp_path, {"schema_version": 0, "values": {"booster_t2.stale.robot_state_ms": 1200}}) | Function or method call | Applies write to tmp_path, {'schema_version': 0, 'values': {'booster_t2.stale.robot_state_ms': 1200}}. | Runs when test_a_supported_old_schema_is_migrated reaches the expression. | write |
| 139 | with App(tmp_path) as a: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 140 | assert a.field(STALE)["effective_value"] == 1200 and "persisted_config_migrated" in issue_codes(a.view()) | Assertion | Checks a.field(STALE)['effective_value'] == 1200 and 'persisted_config_migrated' in issue_codes(a.view()). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 141 | assert a.patch({"dashboard.telemetry_hz": 6}).status_code == 200 | Assertion | Checks a.patch({'dashboard.telemetry_hz': 6}).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 142 | saved = json.loads(path(tmp_path).read_text()) | API call | Invokes path(tmp_path).read_text with the resolved arguments. | path(tmp_path).read_text. Runs in test_a_supported_old_schema_is_migrated. | path(tmp_path).read_text |
| 143 | assert saved["schema_version"] == 1 and saved["values"]["booster_t2"] == {"stale.robot_state_ms": 1200} | Assertion | Checks saved['schema_version'] == 1 and saved['values']['booster_t2'] == {'stale.robot_state_ms': 1200}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | def test_a_future_schema_is_refused_and_never_overwritten(tmp_path): | Function definition | Binds test_a_future_schema_is_refused_and_never_overwritten with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_a_future_schema_is_refused_and_never_overwritten |
| 147 | write(tmp_path, {"schema_version": 2, "revision": 9, "values": {"dashboard": {"telemetry_hz": 12.0}}}) | Function or method call | Applies write to tmp_path, {'schema_version': 2, 'revision': 9, 'values': {'dashboard': {'telemetry_hz': 12.0}}}. | Runs when test_a_future_schema_is_refused_and_never_overwritten reaches the expression. | write |
| 148 | before = path(tmp_path).read_bytes() | Assignment / annotation | Updates before from path(tmp_path).read_bytes(). | Evaluated in test_a_future_schema_is_refused_and_never_overwritten; state changes may affect later calls. | before |
| 149 | with App(tmp_path) as a: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 150 | view = a.view() | Assignment / annotation | Updates view from a.view(). | Evaluated in test_a_future_schema_is_refused_and_never_overwritten; state changes may affect later calls. | view |
| 151 | assert "persisted_config_invalid" in issue_codes(view) and "not overwritten" in json.dumps(view["issues"]) | Assertion | Checks 'persisted_config_invalid' in issue_codes(view) and 'not overwritten' in json.dumps(view['issues']). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 152 | assert a.field("dashboard.telemetry_hz")["effective_value"] == 5.0 and not view["persistence"]["enabled"] | Assertion | Checks a.field('dashboard.telemetry_hz')['effective_value'] == 5.0 and (not view['persistence']['enabled']). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 153 | r = a.patch({"dashboard.telemetry_hz": 6}) | Assignment / annotation | Updates r from a.patch({'dashboard.telemetry_hz': 6}). | Evaluated in test_a_future_schema_is_refused_and_never_overwritten; state changes may affect later calls. | r |
| 154 | assert (r.status_code, r.json()["detail"]["code"]) == (503, "CAPABILITY_UNAVAILABLE") | Assertion | Checks (r.status_code, r.json()['detail']['code']) == (503, 'CAPABILITY_UNAVAILABLE'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 155 | assert path(tmp_path).read_bytes() == before | Assertion | Checks path(tmp_path).read_bytes() == before. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | # ---- saving ----------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | def test_a_save_is_atomic_versioned_human_readable_and_keeps_a_backup(tmp_path): | Function definition | Binds test_a_save_is_atomic_versioned_human_readable_and_keeps_a_backup with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_a_save_is_atomic_versioned_human_readable_and_keeps_a_backup |
| 162 | with App(tmp_path) as a: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 163 | assert a.patch({"dashboard.telemetry_hz": 6}).json()["revision"] == 1 | Assertion | Checks a.patch({'dashboard.telemetry_hz': 6}).json()['revision'] == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 164 | first = path(tmp_path).read_text() | API call | Invokes path(tmp_path).read_text with the resolved arguments. | path(tmp_path).read_text. Runs in test_a_save_is_atomic_versioned_human_readable_and_keeps_a_backup. | path(tmp_path).read_text |
| 165 | assert a.patch({STALE: 1500}).json()["revision"] == 2 | Assertion | Checks a.patch({STALE: 1500}).json()['revision'] == 2. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 166 | assert a.patch({"booster_t2.teleop_defaults.vx": 0.1}).json()["revision"] == 3 | Assertion | Checks a.patch({'booster_t2.teleop_defaults.vx': 0.1}).json()['revision'] == 3. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 167 | doc = json.loads(path(tmp_path).read_text()) | API call | Invokes path(tmp_path).read_text with the resolved arguments. | path(tmp_path).read_text. Runs in test_a_save_is_atomic_versioned_human_readable_and_keeps_a_backup. | path(tmp_path).read_text |
| 168 | assert doc["schema_version"] == 1 and doc["revision"] == 3 and "saved_at" in doc | Assertion | Checks doc['schema_version'] == 1 and doc['revision'] == 3 and ('saved_at' in doc). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 169 | assert doc["values"] == {"booster_t2": {"stale.robot_state_ms": 1500, "teleop_defaults.vx": 0.1}, "dashboard": {"telemetry_hz": 6.0}} | Assertion | Checks doc['values'] == {'booster_t2': {'stale.robot_state_ms': 1500, 'teleop_defaults.vx': 0.1}, 'dashboard': {'telemetry_hz': 6.0}}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 170 | assert path(tmp_path).read_text().startswith("{\\n  ")  # indented, readable | API call | Invokes path(tmp_path).read_text with the resolved arguments. | path(tmp_path).read_text. Runs in test_a_save_is_atomic_versioned_human_readable_and_keeps_a_backup. | path(tmp_path).read_text |
| 171 | assert json.loads((tmp_path / "config" / BACKUP_FILE).read_text())["revision"] == 2 | API call | Invokes (tmp_path / 'config' / BACKUP_FILE).read_text with the resolved arguments. | (tmp_path / 'config' / BACKUP_FILE).read_text. Runs in test_a_save_is_atomic_versioned_human_readable_and_keeps_a_backup. | (tmp_path / 'config' / BACKUP_FILE).read_text |
| 172 | assert json.loads(first)["revision"] == 1 | Assertion | Checks json.loads(first)['revision'] == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 173 | assert sorted(p.name for p in (tmp_path / "config").iterdir()) == sorted([BACKUP_FILE, CONFIG_FILE])  # no temp file left | Assertion | Checks sorted((p.name for p in (tmp_path / 'config').iterdir())) == sorted([BACKUP_FILE, CONFIG_FILE]). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | @pytest.mark.parametrize("fail_on", ["replace", "fsync"]) | Function or method call | Applies pytest.mark.parametrize to 'fail_on', ['replace', 'fsync']. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 177 | def test_a_failed_write_keeps_the_previous_file_and_changes_nothing(tmp_path, fail_on): | Function definition | Binds test_a_failed_write_keeps_the_previous_file_and_changes_nothing with arguments tmp_path, fail_on . | Defines the callable during module or class initialization; body runs on invocation. | test_a_failed_write_keeps_the_previous_file_and_changes_nothing |
| 178 | with App(tmp_path) as a: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 179 | a.patch({"dashboard.telemetry_hz": 6}) | Function or method call | Applies a.patch to {'dashboard.telemetry_hz': 6}. | Runs when test_a_failed_write_keeps_the_previous_file_and_changes_nothing reaches the expression. | a.patch |
| 180 | before = path(tmp_path).read_bytes() | Assignment / annotation | Updates before from path(tmp_path).read_bytes(). | Evaluated in test_a_failed_write_keeps_the_previous_file_and_changes_nothing; state changes may affect later calls. | before |
| 181 | store = a.config._store  # noqa: SLF001 | Assignment / annotation | Updates store from a.config._store. | Evaluated in test_a_failed_write_keeps_the_previous_file_and_changes_nothing; state changes may affect later calls. | store |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 | def boom(*args): | Function definition | Binds boom with arguments *args . | Defines the callable during module or class initialization; body runs on invocation. | boom |
| 184 | raise OSError("disk full") | Exception | Raises OSError('disk full'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | setattr(store, fail_on, boom) | Function or method call | Applies setattr to store, fail_on, boom. | Runs when test_a_failed_write_keeps_the_previous_file_and_changes_nothing reaches the expression. | setattr |
| 187 | r = a.patch({"dashboard.telemetry_hz": 9}) | Assignment / annotation | Updates r from a.patch({'dashboard.telemetry_hz': 9}). | Evaluated in test_a_failed_write_keeps_the_previous_file_and_changes_nothing; state changes may affect later calls. | r |
| 188 | assert (r.status_code, r.json()["detail"]["code"]) == (503, "CAPABILITY_UNAVAILABLE") | Assertion | Checks (r.status_code, r.json()['detail']['code']) == (503, 'CAPABILITY_UNAVAILABLE'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 189 | assert a.view()["revision"] == 1 and a.app.state.services.hub.rate_hz == 6.0  # not applied | Assertion | Checks a.view()['revision'] == 1 and a.app.state.services.hub.rate_hz == 6.0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 190 | assert a.field("dashboard.telemetry_hz")["effective_value"] == 6.0 | Assertion | Checks a.field('dashboard.telemetry_hz')['effective_value'] == 6.0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 191 | assert path(tmp_path).read_bytes() == before | Assertion | Checks path(tmp_path).read_bytes() == before. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 192 | assert sorted(p.name for p in (tmp_path / "config").iterdir() if p.name.endswith(".tmp")) == [] | Assertion | Checks sorted((p.name for p in (tmp_path / 'config').iterdir() if p.name.endswith('.tmp'))) == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | def test_a_stale_revision_never_overwrites_a_newer_change(tmp_path): | Function definition | Binds test_a_stale_revision_never_overwrites_a_newer_change with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_a_stale_revision_never_overwrites_a_newer_change |
| 196 | with App(tmp_path) as a: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 197 | assert a.patch({"dashboard.telemetry_hz": 6}, revision=0).status_code == 200 | Assertion | Checks a.patch({'dashboard.telemetry_hz': 6}, revision=0).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 198 | r = a.patch({"dashboard.telemetry_hz": 7}, revision=0) | Assignment / annotation | Updates r from a.patch({'dashboard.telemetry_hz': 7}, revision=0). | Evaluated in test_a_stale_revision_never_overwrites_a_newer_change; state changes may affect later calls. | r |
| 199 | assert (r.status_code, r.json()["detail"]["code"]) == (409, "REVISION_CONFLICT") | Assertion | Checks (r.status_code, r.json()['detail']['code']) == (409, 'REVISION_CONFLICT'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 200 | assert json.loads(path(tmp_path).read_text())["values"]["dashboard"]["telemetry_hz"] == 6.0 | API call | Invokes path(tmp_path).read_text with the resolved arguments. | path(tmp_path).read_text. Runs in test_a_stale_revision_never_overwrites_a_newer_change. | path(tmp_path).read_text |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 | def test_concurrent_writers_from_one_revision_one_wins(tmp_path): | Function definition | Binds test_concurrent_writers_from_one_revision_one_wins with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_concurrent_writers_from_one_revision_one_wins |
| 204 | with App(tmp_path) as a: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 205 | results: list[int] = [] | Assignment / annotation | Updates results from []. | Evaluated in test_concurrent_writers_from_one_revision_one_wins; state changes may affect later calls. | results |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 | def write_from_zero(hz):  # type: ignore[no-untyped-def] | Function definition | Binds write_from_zero with arguments hz . | Defines the callable during module or class initialization; body runs on invocation. | write_from_zero |
| 208 | results.append(a.client.patch("/api/config/values", json={"expected_revision": 0, "values": {"dashboard.telemetry_hz": hz}}).status_code) | Function or method call | Applies results.append to a.client.patch('/api/config/values', json={'expected_revision': 0, 'values': {'dashboard.telemetry_hz': hz}}).status_code. | Runs when test_concurrent_writers_from_one_revision_one_wins.write_from_zero reaches the expression. | results.append |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | threads = [threading.Thread(target=write_from_zero, args=(hz,)) for hz in (6, 7, 8, 9)] | Assignment / annotation | Updates threads from [threading.Thread(target=write_from_zero, args=(hz,)) for hz in (6, 7, 8, 9)]. | Evaluated in test_concurrent_writers_from_one_revision_one_wins; state changes may affect later calls. | threads |
| 211 | for t in threads: | Iteration | Binds t for members of threads. | Repeats the enclosed operations in test_concurrent_writers_from_one_revision_one_wins. | Loop body |
| 212 | t.start() | Function or method call | Applies t.start to the configured arguments. | Runs when test_concurrent_writers_from_one_revision_one_wins reaches the expression. | t.start |
| 213 | for t in threads: | Iteration | Binds t for members of threads. | Repeats the enclosed operations in test_concurrent_writers_from_one_revision_one_wins. | Loop body |
| 214 | t.join() | Function or method call | Applies t.join to the configured arguments. | Runs when test_concurrent_writers_from_one_revision_one_wins reaches the expression. | t.join |
| 215 | assert sorted(results) == [200, 409, 409, 409] and a.view()["revision"] == 1 | Assertion | Checks sorted(results) == [200, 409, 409, 409] and a.view()['revision'] == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 | def test_a_pending_restart_value_persists_and_is_active_after_restart(tmp_path): | Function definition | Binds test_a_pending_restart_value_persists_and_is_active_after_restart with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_a_pending_restart_value_persists_and_is_active_after_restart |
| 219 | with App(tmp_path) as a: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 220 | assert a.patch({STALE: 1700}).json()["pending_restart"] == [STALE] | Assertion | Checks a.patch({STALE: 1700}).json()['pending_restart'] == [STALE]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 221 | f = a.field(STALE) | Assignment / annotation | Updates f from a.field(STALE). | Evaluated in test_a_pending_restart_value_persists_and_is_active_after_restart; state changes may affect later calls. | f |
| 222 | assert (f["effective_value"], f["configured_value"], f["pending_restart"]) == (1000, 1700, True)  # pending, not active | Assertion | Checks (f['effective_value'], f['configured_value'], f['pending_restart']) == (1000, 1700, True). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 223 | with App(tmp_path) as b:  # the restart | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 224 | f = b.field(STALE) | Assignment / annotation | Updates f from b.field(STALE). | Evaluated in test_a_pending_restart_value_persists_and_is_active_after_restart; state changes may affect later calls. | f |
| 225 | assert (f["effective_value"], f["configured_value"], f["pending_restart"], f["source"]) == (1700, None, False, "persisted") | Assertion | Checks (f['effective_value'], f['configured_value'], f['pending_restart'], f['source']) == (1700, None, False, 'persisted'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | def test_runtime_facts_and_secrets_are_never_written(tmp_path): | Function definition | Binds test_runtime_facts_and_secrets_are_never_written with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_runtime_facts_and_secrets_are_never_written |
| 229 | secret = FieldSpec("booster_t2.test_token", "booster_t2", "Test token", "str", lambda s: "", "", robot_id="booster_t2", | Assignment / annotation | Updates secret from FieldSpec('booster_t2.test_token', 'booster_t2', 'Test token', 'str', lambda s: '', '', robot_id='booster_t2', editable=True, sensitive=True). | Evaluated in test_runtime_facts_and_secrets_are_never_written; state changes may affect later calls. | secret |
| 230 | editable=True, sensitive=True) | Statement / continuation | Contributes editable=True, sensitive=True) to the surrounding expression, declaration or configuration. | Interpreted in test_runtime_facts_and_secrets_are_never_written; effects depend on adjacent lines. | Enclosing construct |
| 231 | with App(tmp_path, extra_specs=[secret]) as a: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 232 | assert a.patch({"booster_t2.test_token": "s3cr3t-value", "dashboard.telemetry_hz": 6}).status_code == 200 | Assertion | Checks a.patch({'booster_t2.test_token': 's3cr3t-value', 'dashboard.telemetry_hz': 6}).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 233 | assert a.field("booster_t2.test_token")["configured_value"] == "[REDACTED]" | Assertion | Checks a.field('booster_t2.test_token')['configured_value'] == '[REDACTED]'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 234 | exported = a.client.get("/api/config/export").json() | Assignment / annotation | Updates exported from a.client.get('/api/config/export').json(). | Evaluated in test_runtime_facts_and_secrets_are_never_written; state changes may affect later calls. | exported |
| 235 | text = path(tmp_path).read_text() + json.dumps(exported) | API call | Invokes path(tmp_path).read_text with the resolved arguments. | path(tmp_path).read_text. Runs in test_runtime_facts_and_secrets_are_never_written. | path(tmp_path).read_text |
| 236 | for forbidden in ("s3cr3t", "test_token", "protected", "hardware_acceptance", "physical", "armed", "initialized", "active_robot", | Iteration | Binds forbidden for members of ('s3cr3t', 'test_token', 'protected', 'hardware_acceptance', 'physical', 'armed', 'initialized', 'active_robot', 'runtime_state', 'connecti…. | Repeats the enclosed operations in test_runtime_facts_and_secrets_are_never_written. | Loop body |
| 237 | "runtime_state", "connection_state", "dds"): | Statement / continuation | Contributes "runtime_state", "connection_state", "dds"): to the surrounding expression, declaration or configuration. | Interpreted in test_runtime_facts_and_secrets_are_never_written; effects depend on adjacent lines. | Enclosing construct |
| 238 | assert forbidden not in text, forbidden | Assertion | Checks forbidden not in text. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 | # ---- export / import -------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 244 | def test_export_import_round_trip(tmp_path): | Function definition | Binds test_export_import_round_trip with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_export_import_round_trip |
| 245 | with App(tmp_path / "a") as a: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 246 | a.patch({"dashboard.telemetry_hz": 6, STALE: 1500, "booster_t2.ros_namespace": "/lab"}) | Function or method call | Applies a.patch to {'dashboard.telemetry_hz': 6, STALE: 1500, 'booster_t2.ros_namespace': '/lab'}. | Runs when test_export_import_round_trip reaches the expression. | a.patch |
| 247 | exported = a.client.get("/api/config/export").json() | Assignment / annotation | Updates exported from a.client.get('/api/config/export').json(). | Evaluated in test_export_import_round_trip; state changes may affect later calls. | exported |
| 248 | assert exported["values"] == {"booster_t2": {"ros_namespace": "/lab", "stale.robot_state_ms": 1500}, "dashboard": {"telemetry_hz": 6.0}} | Assertion | Checks exported['values'] == {'booster_t2': {'ros_namespace': '/lab', 'stale.robot_state_ms': 1500}, 'dashboard': {'telemetry_hz': 6.0}}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 249 | with App(tmp_path / "b") as b: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 250 | content = json.dumps(exported) | Assignment / annotation | Updates content from json.dumps(exported). | Evaluated in test_export_import_round_trip; state changes may affect later calls. | content |
| 251 | preview = b.client.post("/api/config/import/preview", json={"content": content}).json() | Assignment / annotation | Updates preview from b.client.post('/api/config/import/preview', json={'content': content}).json(). | Evaluated in test_export_import_round_trip; state changes may affect later calls. | preview |
| 252 | assert preview["can_apply"] and {c["key"] for c in preview["changes"]} == {"dashboard.telemetry_hz", STALE, "booster_t2.ros_namespace"} | Assertion | Checks preview['can_apply'] and {c['key'] for c in preview['changes']} == {'dashboard.telemetry_hz', STALE, 'booster_t2.ros_namespace'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 253 | assert {c["key"]: c["restart_required"] for c in preview["changes"]}[STALE] is True | Assertion | Checks {c['key']: c['restart_required'] for c in preview['changes']}[STALE] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 254 | assert b.view()["revision"] == 0 and not path(tmp_path / "b").exists()  # a preview changes nothing | Assertion | Checks b.view()['revision'] == 0 and (not path(tmp_path / 'b').exists()). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 255 | applied = b.client.post("/api/config/import/apply", json={"content": content, "expected_revision": 0}).json() | Assignment / annotation | Updates applied from b.client.post('/api/config/import/apply', json={'content': content, 'expected_revision': 0}).json(). | Evaluated in test_export_import_round_trip; state changes may affect later calls. | applied |
| 256 | assert applied["revision"] == 1 and b.client.get("/api/config/export").json()["values"] == exported["values"] | Assertion | Checks applied['revision'] == 1 and b.client.get('/api/config/export').json()['values'] == exported['values']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 257 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 258 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 259 | @pytest.mark.parametrize("values,reason", [ | Function or method call | Applies pytest.mark.parametrize to 'values,reason', [({'protected': {'booster_t2.hardware_acceptance': 'ACCEPTED'}}, 'protected'), ({'protected': {'physical_execution_policy': 'al…. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 260 | ({"protected": {"booster_t2.hardware_acceptance": "ACCEPTED"}}, "protected"), | Statement / continuation | Contributes ({"protected": {"booster_t2.hardware_acceptance": "ACCEPTED"}}, "protected"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 261 | ({"protected": {"physical_execution_policy": "allow"}}, "protected"), | Statement / continuation | Contributes ({"protected": {"physical_execution_policy": "allow"}}, "protected"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 | ({"protected": {"unitree_r1.prerequisite.armed": True}}, "protected"), | Statement / continuation | Contributes ({"protected": {"unitree_r1.prerequisite.armed": True}}, "protected"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 | ({"booster_t2": {"hardware_acceptance": "ACCEPTED"}}, "unknown"), | Statement / continuation | Contributes ({"booster_t2": {"hardware_acceptance": "ACCEPTED"}}, "unknown"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 264 | ({"common": {"physical_execution": True}}, "unknown"), | Statement / continuation | Contributes ({"common": {"physical_execution": True}}, "unknown"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 265 | ({"booster_t2": {"limits.vx_max": 9.0}}, "read_only"), | Statement / continuation | Contributes ({"booster_t2": {"limits.vx_max": 9.0}}, "read_only"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 | ({"unitree_r1": {"initialize_dds": True}}, "read_only"), | Statement / continuation | Contributes ({"unitree_r1": {"initialize_dds": True}}, "read_only"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 267 | ({"../../etc": {"passwd": "x"}}, "unknown"), | Statement / continuation | Contributes ({"../../etc": {"passwd": "x"}}, "unknown"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 268 | ({"dashboard": {"../telemetry_hz": 6}}, "unknown"), | Statement / continuation | Contributes ({"dashboard": {"../telemetry_hz": 6}}, "unknown"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 269 | ({"dashboard": {"telemetry_hz/../../x": 6}}, "unknown"), | Statement / continuation | Contributes ({"dashboard": {"telemetry_hz/../../x": 6}}, "unknown"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 270 | ({"dashboard": {"data_dir": "/home/member1/robot_project/unitree_r1"}}, "read_only"), | Statement / continuation | Contributes ({"dashboard": {"data_dir": "/home/member1/robot_project/unitree_r1"}}, "read_only"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 271 | ({"booster_t2": {"ros_namespace": "$(rm -rf ~)"}}, "invalid"), | Statement / continuation | Contributes ({"booster_t2": {"ros_namespace": "$(rm -rf ~)"}}, "invalid"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 272 | ({"dashboard": {"mock_scenario": "__import__('os')"}}, "invalid"), | Statement / continuation | Contributes ({"dashboard": {"mock_scenario": "__import__('os')"}}, "invalid"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 | ({"dashboard": {"telemetry_hz": {"$eval": "1+1"}}}, "invalid"), | Statement / continuation | Contributes ({"dashboard": {"telemetry_hz": {"$eval": "1+1"}}}, "invalid"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 274 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 275 | def test_imports_that_reach_beyond_configuration_are_refused_whole(tmp_path, values, reason): | Function definition | Binds test_imports_that_reach_beyond_configuration_are_refused_whole with arguments tmp_path, values, reason . | Defines the callable during module or class initialization; body runs on invocation. | test_imports_that_reach_beyond_configuration_are_refused_whole |
| 276 | content = json.dumps({"schema_version": 1, "values": {"dashboard": {"log_buffer_size": 500}, **values}}) | Assignment / annotation | Updates content from json.dumps({'schema_version': 1, 'values': {'dashboard': {'log_buffer_size': 500}, **values}}). | Evaluated in test_imports_that_reach_beyond_configuration_are_refused_whole; state changes may affect later calls. | content |
| 277 | with App(tmp_path) as a: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 278 | preview = a.client.post("/api/config/import/preview", json={"content": content}).json() | Assignment / annotation | Updates preview from a.client.post('/api/config/import/preview', json={'content': content}).json(). | Evaluated in test_imports_that_reach_beyond_configuration_are_refused_whole; state changes may affect later calls. | preview |
| 279 | assert not preview["can_apply"] and reason in {r["reason"] for r in preview["rejected"]} | Assertion | Checks not preview['can_apply'] and reason in {r['reason'] for r in preview['rejected']}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 280 | r = a.client.post("/api/config/import/apply", json={"content": content, "expected_revision": 0}) | Assignment / annotation | Updates r from a.client.post('/api/config/import/apply', json={'content': content, 'expected_revision': 0}). | Evaluated in test_imports_that_reach_beyond_configuration_are_refused_whole; state changes may affect later calls. | r |
| 281 | assert r.status_code == 422 and a.view()["revision"] == 0 | Assertion | Checks r.status_code == 422 and a.view()['revision'] == 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 282 | assert a.field("dashboard.log_buffer_size")["configured_value"] is None  # the valid neighbour was not applied either | Assertion | Checks a.field('dashboard.log_buffer_size')['configured_value'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 283 | assert not path(tmp_path).exists() | Assertion | Checks not path(tmp_path).exists(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 284 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | def test_import_documents_are_bounded_and_strict(tmp_path): | Function definition | Binds test_import_documents_are_bounded_and_strict with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_import_documents_are_bounded_and_strict |
| 287 | with App(tmp_path) as a: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 288 | post = lambda content: a.client.post("/api/config/import/preview", json={"content": content})  # noqa: E731 | Assignment / annotation | Updates post from lambda content: a.client.post('/api/config/import/preview', json={'content': content}). | Evaluated in test_import_documents_are_bounded_and_strict; state changes may affect later calls. | post |
| 289 | base = json.dumps({"schema_version": 1, "values": {}, "note": ""}) | Assignment / annotation | Updates base from json.dumps({'schema_version': 1, 'values': {}, 'note': ''}). | Evaluated in test_import_documents_are_bounded_and_strict; state changes may affect later calls. | base |
| 290 | exact = base.replace('"note": ""', '"note": "' + "x" * (MAX_IMPORT_BYTES - len(base)) + '"') | Assignment / annotation | Updates exact from base.replace('"note": ""', '"note": "' + 'x' * (MAX_IMPORT_BYTES - len(base)) + '"'). | Evaluated in test_import_documents_are_bounded_and_strict; state changes may affect later calls. | exact |
| 291 | assert len(exact.encode()) == MAX_IMPORT_BYTES and post(exact).status_code == 200  # the exact limit | Assertion | Checks len(exact.encode()) == MAX_IMPORT_BYTES and post(exact).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 292 | assert post(exact.replace('"note": "', '"note": "x', 1)).status_code == 422  # one byte over | Assertion | Checks post(exact.replace('"note": "', '"note": "x', 1)).status_code == 422. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 293 | for bad in ('{"schema_version": 3, "values": {}}', '{"values": {"dashboard": {"telemetry_hz": NaN}}}', "[]", "not json"): | Iteration | Binds bad for members of ('{"schema_version": 3, "values": {}}', '{"values": {"dashboard": {"telemetry_hz": NaN}}}', '[]', 'not json'). | Repeats the enclosed operations in test_import_documents_are_bounded_and_strict. | Loop body |
| 294 | assert post(bad).status_code == 422, bad | Assertion | Checks post(bad).status_code == 422. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 295 | assert a.client.post("/api/config/import/preview", json={"content": "{}", "path": "/etc/passwd"}).status_code == 422 | Assertion | Checks a.client.post('/api/config/import/preview', json={'content': '{}', 'path': '/etc/passwd'}).status_code == 422. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 296 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 297 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 298 | def test_import_apply_needs_the_current_revision(tmp_path): | Function definition | Binds test_import_apply_needs_the_current_revision with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_import_apply_needs_the_current_revision |
| 299 | content = json.dumps({"schema_version": 1, "values": {"dashboard": {"telemetry_hz": 6}}}) | Assignment / annotation | Updates content from json.dumps({'schema_version': 1, 'values': {'dashboard': {'telemetry_hz': 6}}}). | Evaluated in test_import_apply_needs_the_current_revision; state changes may affect later calls. | content |
| 300 | with App(tmp_path) as a: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 301 | a.patch({"dashboard.log_buffer_size": 500}) | Function or method call | Applies a.patch to {'dashboard.log_buffer_size': 500}. | Runs when test_import_apply_needs_the_current_revision reaches the expression. | a.patch |
| 302 | r = a.client.post("/api/config/import/apply", json={"content": content, "expected_revision": 0}) | Assignment / annotation | Updates r from a.client.post('/api/config/import/apply', json={'content': content, 'expected_revision': 0}). | Evaluated in test_import_apply_needs_the_current_revision; state changes may affect later calls. | r |
| 303 | assert (r.status_code, r.json()["detail"]["code"]) == (409, "REVISION_CONFLICT") | Assertion | Checks (r.status_code, r.json()['detail']['code']) == (409, 'REVISION_CONFLICT'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 304 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 305 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 306 | # ---- rollback ---------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 307 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 308 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 309 | def test_rollback_restores_the_previous_persisted_values(tmp_path): | Function definition | Binds test_rollback_restores_the_previous_persisted_values with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_rollback_restores_the_previous_persisted_values |
| 310 | with App(tmp_path) as a: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 311 | assert a.client.post("/api/config/rollback", json={"expected_revision": 0}).status_code == 404  # nothing to roll back to | Assertion | Checks a.client.post('/api/config/rollback', json={'expected_revision': 0}).status_code == 404. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 312 | a.patch({"dashboard.telemetry_hz": 6}) | Function or method call | Applies a.patch to {'dashboard.telemetry_hz': 6}. | Runs when test_rollback_restores_the_previous_persisted_values reaches the expression. | a.patch |
| 313 | a.patch({"dashboard.telemetry_hz": 9, STALE: 1500}) | Function or method call | Applies a.patch to {'dashboard.telemetry_hz': 9, STALE: 1500}. | Runs when test_rollback_restores_the_previous_persisted_values reaches the expression. | a.patch |
| 314 | assert a.app.state.services.hub.rate_hz == 9.0 | Assertion | Checks a.app.state.services.hub.rate_hz == 9.0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 315 | r = a.client.post("/api/config/rollback", json={"expected_revision": 2}).json() | Assignment / annotation | Updates r from a.client.post('/api/config/rollback', json={'expected_revision': 2}).json(). | Evaluated in test_rollback_restores_the_previous_persisted_values; state changes may affect later calls. | r |
| 316 | assert r["revision"] == 3 and a.app.state.services.hub.rate_hz == 6.0  # the live value is applied again | Assertion | Checks r['revision'] == 3 and a.app.state.services.hub.rate_hz == 6.0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 317 | assert a.field(STALE)["configured_value"] is None and a.field("dashboard.telemetry_hz")["effective_value"] == 6.0 | Assertion | Checks a.field(STALE)['configured_value'] is None and a.field('dashboard.telemetry_hz')['effective_value'] == 6.0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 318 | assert json.loads(path(tmp_path).read_text())["values"] == {"dashboard": {"telemetry_hz": 6.0}} | API call | Invokes path(tmp_path).read_text with the resolved arguments. | path(tmp_path).read_text. Runs in test_rollback_restores_the_previous_persisted_values. | path(tmp_path).read_text |
| 319 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 320 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 321 | # ---- where persistence may write --------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 324 | def _unitree_state():  # type: ignore[no-untyped-def] | Function definition | Binds _unitree_state with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | _unitree_state |
| 325 | if not UNITREE_REPO.exists(): | Conditional | Checks not UNITREE_REPO.exists(). | Only the matching branch executes in _unitree_state. | Branch body |
| 326 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 327 | return subprocess.run(["git", "-C", str(UNITREE_REPO), "status", "--short"], capture_output=True, text=True).stdout | API call | Invokes subprocess.run with the resolved arguments. | ['git', '-C', str(UNITREE_REPO), 'status', '--short'], capture_output=True, text=True. Runs in _unitree_state. | subprocess.run |
| 328 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 329 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 330 | def test_persistence_never_writes_into_the_unitree_project(tmp_path): | Function definition | Binds test_persistence_never_writes_into_the_unitree_project with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_persistence_never_writes_into_the_unitree_project |
| 331 | before = _unitree_state() | Assignment / annotation | Updates before from _unitree_state(). | Evaluated in test_persistence_never_writes_into_the_unitree_project; state changes may affect later calls. | before |
| 332 | target = UNITREE_REPO / "dashboard_data" | Assignment / annotation | Updates target from UNITREE_REPO / 'dashboard_data'. | Evaluated in test_persistence_never_writes_into_the_unitree_project; state changes may affect later calls. | target |
| 333 | with App(target) as a: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 334 | view = a.view() | Assignment / annotation | Updates view from a.view(). | Evaluated in test_persistence_never_writes_into_the_unitree_project; state changes may affect later calls. | view |
| 335 | assert not view["persistence"]["enabled"] and "persistence_refused" in issue_codes(view) | Assertion | Checks not view['persistence']['enabled'] and 'persistence_refused' in issue_codes(view). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 336 | r = a.patch({"dashboard.telemetry_hz": 6}) | Assignment / annotation | Updates r from a.patch({'dashboard.telemetry_hz': 6}). | Evaluated in test_persistence_never_writes_into_the_unitree_project; state changes may affect later calls. | r |
| 337 | assert r.status_code == 503 | Assertion | Checks r.status_code == 503. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 338 | content = json.dumps({"schema_version": 1, "values": {"dashboard": {"telemetry_hz": 6}}}) | Assignment / annotation | Updates content from json.dumps({'schema_version': 1, 'values': {'dashboard': {'telemetry_hz': 6}}}). | Evaluated in test_persistence_never_writes_into_the_unitree_project; state changes may affect later calls. | content |
| 339 | assert a.client.post("/api/config/import/apply", json={"content": content, "expected_revision": 0}).status_code == 503 | Assertion | Checks a.client.post('/api/config/import/apply', json={'content': content, 'expected_revision': 0}).status_code == 503. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 340 | replay = '{"type": "replay_session", "schema_version": 1, "session_id": "u", "robot_id": "unitree_r1"}\\n' \\ | Assignment / annotation | Updates replay from '{"type": "replay_session", "schema_version": 1, "session_id": "u", "robot_id": "unitree_r1"}\\n{"sequence": 1, "timestamp_ns": 1, "stream": "imu", "payload": {…. | Evaluated in test_persistence_never_writes_into_the_unitree_project; state changes may affect later calls. | replay |
| 341 | '{"sequence": 1, "timestamp_ns": 1, "stream": "imu", "payload": {}}' | Statement / continuation | Contributes '{"sequence": 1, "timestamp_ns": 1, "stream": "imu", "payload": {}}' to the surrounding expression, declaration or configuration. | Interpreted in test_persistence_never_writes_into_the_unitree_project; effects depend on adjacent lines. | Enclosing construct |
| 342 | assert a.client.post("/api/replay/import", json={"file_name": "u", "content": replay}).status_code == 503 | Assertion | Checks a.client.post('/api/replay/import', json={'file_name': 'u', 'content': replay}).status_code == 503. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 343 | assert not target.exists() and _unitree_state() == before | Assertion | Checks not target.exists() and _unitree_state() == before. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 344 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 345 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 346 | def test_persistence_never_writes_into_the_booster_project(tmp_path): | Function definition | Binds test_persistence_never_writes_into_the_booster_project with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_persistence_never_writes_into_the_booster_project |
| 347 | target = Path(BoosterT2Adapter().descriptor.workspace) / "dashboard_data_test" | Assignment / annotation | Updates target from Path(BoosterT2Adapter().descriptor.workspace) / 'dashboard_data_test'. | Evaluated in test_persistence_never_writes_into_the_booster_project; state changes may affect later calls. | target |
| 348 | with App(target) as a: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 349 | assert a.patch({"dashboard.telemetry_hz": 6}).status_code == 503 | Assertion | Checks a.patch({'dashboard.telemetry_hz': 6}).status_code == 503. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 350 | assert not target.exists() | Assertion | Checks not target.exists(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 351 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 352 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 353 | def test_the_default_data_directory_is_outside_every_robot_project(monkeypatch): | Function definition | Binds test_the_default_data_directory_is_outside_every_robot_project with arguments monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_the_default_data_directory_is_outside_every_robot_project |
| 354 | from app.config.settings import load_settings | Python import | from app.config.settings import load_settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 355 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 356 | monkeypatch.delenv("DASHBOARD_DATA_DIR", raising=False) | Function or method call | Applies monkeypatch.delenv to 'DASHBOARD_DATA_DIR'. | Runs when test_the_default_data_directory_is_outside_every_robot_project reaches the expression. | monkeypatch.delenv |
| 357 | data = Path(load_settings().data_dir).resolve() | Assignment / annotation | Updates data from Path(load_settings().data_dir).resolve(). | Evaluated in test_the_default_data_directory_is_outside_every_robot_project; state changes may affect later calls. | data |
| 358 | for root in (UNITREE_REPO, Path(BoosterT2Adapter().descriptor.workspace)): | Iteration | Binds root for members of (UNITREE_REPO, Path(BoosterT2Adapter().descriptor.workspace)). | Repeats the enclosed operations in test_the_default_data_directory_is_outside_every_robot_project. | Loop body |
| 359 | assert root.resolve() not in data.parents and data != root.resolve() | Assertion | Checks root.resolve() not in data.parents and data != root.resolve(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 360 | assert str(data).startswith(os.path.expanduser("~")) | Assertion | Checks str(data).startswith(os.path.expanduser('~')). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 361 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 362 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 363 | def test_persistence_never_writes_into_a_registered_robot_workspace(tmp_path): | Function definition | Binds test_persistence_never_writes_into_a_registered_robot_workspace with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_persistence_never_writes_into_a_registered_robot_workspace |
| 364 | """Same rule with a stand-in R1 workspace, so a regression can never touch the real Unitree project.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 365 | from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory | Python import | from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 366 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 367 | fake_r1 = tmp_path / "fake_unitree_r1" | Assignment / annotation | Updates fake_r1 from tmp_path / 'fake_unitree_r1'. | Evaluated in test_persistence_never_writes_into_a_registered_robot_workspace; state changes may affect later calls. | fake_r1 |
| 368 | fake_r1.mkdir() | Function or method call | Applies fake_r1.mkdir to the configured arguments. | Runs when test_persistence_never_writes_into_a_registered_robot_workspace reaches the expression. | fake_r1.mkdir |
| 369 | unitree = UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=UnitreeR1RuntimeConfig(workspace=fake_r1))) | Assignment / annotation | Updates unitree from UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=UnitreeR1RuntimeConfig(workspace=fake_r1))). | Evaluated in test_persistence_never_writes_into_a_registered_robot_workspace; state changes may affect later calls. | unitree |
| 370 | registry = RobotRegistry([BoosterT2Adapter(replay_root=Path("/nonexistent/rec")), unitree]) | Assignment / annotation | Updates registry from RobotRegistry([BoosterT2Adapter(replay_root=Path('/nonexistent/rec')), unitree]). | Evaluated in test_persistence_never_writes_into_a_registered_robot_workspace; state changes may affect later calls. | registry |
| 371 | app = create_app(Settings(mock_mode=False, data_dir=str(fake_r1 / "dashboard_data")), feed=FakeRosFeed().robot_live(), | Assignment / annotation | Updates app from create_app(Settings(mock_mode=False, data_dir=str(fake_r1 / 'dashboard_data')), feed=FakeRosFeed().robot_live(), run_background=False, registry=registry). | Evaluated in test_persistence_never_writes_into_a_registered_robot_workspace; state changes may affect later calls. | app |
| 372 | run_background=False, registry=registry) | Statement / continuation | Contributes run_background=False, registry=registry) to the surrounding expression, declaration or configuration. | Interpreted in test_persistence_never_writes_into_a_registered_robot_workspace; effects depend on adjacent lines. | Enclosing construct |
| 373 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 374 | rev = client.get("/api/config/schema").json()["revision"] | Assignment / annotation | Updates rev from client.get('/api/config/schema').json()['revision']. | Evaluated in test_persistence_never_writes_into_a_registered_robot_workspace; state changes may affect later calls. | rev |
| 375 | r = client.patch("/api/config/values", json={"expected_revision": rev, "values": {"dashboard.telemetry_hz": 6}}) | Assignment / annotation | Updates r from client.patch('/api/config/values', json={'expected_revision': rev, 'values': {'dashboard.telemetry_hz': 6}}). | Evaluated in test_persistence_never_writes_into_a_registered_robot_workspace; state changes may affect later calls. | r |
| 376 | assert r.status_code == 503 | Assertion | Checks r.status_code == 503. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 377 | assert list(fake_r1.iterdir()) == [] | Assertion | Checks list(fake_r1.iterdir()) == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-2204ad9ee78e70"></a>

#### 10.406 Booster_T2/dashboard/backend/tests/test_dual_robot_mock.py

- Package and format — · python · test/development. 232 lines.
- Role Dual-robot mock mode: a simulated Unitree R1 beside the Booster mock feed..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/models/runtime.py](part_037.md#f-4448b6ac67adf6), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](part_040.md#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/robots/unitree_r1/mock_runtime.py](part_040.md#f-6bb586a2303358), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](part_040.md#f-283b9e3d572616), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90).
- Referenced by No incoming static filename match.
- Definitions dual L38, _streamed L44, test_mock_mode_hosts_both_robots_and_both_run L58, test_the_live_stream_follows_the_selected_robot L69, test_r1_snapshot_is_labelled_mock_and_claims_no_teleop_or_bridge L79, test_r1_joint_names_come_from_the_r1_project_mapping L89, test_r1_sensors_are_live_mock_data_and_unreported_groups_stay_unreported L99, test_r1_teleop_stays_integration_pending_and_physical_stays_denied L109, test_health_reports_the_r1_as_connected_mock L120, test_transitions_are_logged_per_robot_and_the_r1_has_no_bridge_topic L127, test_mock_mode_imports_no_vendor_stack L134, test_switch_off_keeps_the_single_robot_backend L153, test_ros_mode_never_builds_the_r1_simulation L158, test_a_real_r1_runtime_is_never_co_hosted_beside_the_mock_owner L164, test_the_simulation_needs_a_mock_owner L182, test_the_r1_simulation_can_be_released L190, test_joint_mapping_falls_back_to_26_generic_joints L202, test_simulated_reader_waits_until_started_and_never_arms L212, test_r1_telemetry_path_serves_only_its_robot L227, loader L168.

**Original source with line numbers**

```python
    1  """Dual-robot mock mode: a simulated Unitree R1 beside the Booster mock feed.
    2  
    3  Selecting a robot makes the live stream that robot's data; every R1 value is
    4  simulated and labelled MOCK; nothing reaches DDS, the Unitree SDK or a robot;
    5  ROS mode and real runtimes keep the one-runtime-per-process policy.
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  import asyncio
   11  import json
   12  import subprocess
   13  import sys
   14  from pathlib import Path
   15  
   16  import pytest
   17  from fastapi.testclient import TestClient
   18  
   19  from app.config.settings import Settings
   20  from app.main import create_app
   21  from app.models.status import DataSource
   22  from app.robots.booster_t2 import BoosterT2Adapter
   23  from app.robots.registry import RobotRegistry
   24  from app.robots.unitree_r1.adapter import UnitreeR1Adapter
   25  from app.robots.unitree_r1.mock_runtime import SimulatedR1Robot, load_joint_mapping
   26  from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory
   27  from app.services.container import build_services
   28  from app.services.log_service import LogService
   29  from app.services.runtime_manager import RobotRuntimeManager, RuntimeOwnershipConflict
   30  from tests.conftest import LOCAL, FakeRosFeed
   31  
   32  BACKEND = Path(__file__).resolve().parents[1]
   33  DUAL = Settings(mock_mode=True, mock_scenario="idle", unitree_r1_mock=True)
   34  WS = "ws://127.0.0.1:8000/ws/telemetry"
   35  
   36  
   37  @pytest.fixture
   38  def dual():
   39      app = create_app(DUAL, run_background=False)
   40      with TestClient(app, **LOCAL) as client:
   41          yield client
   42  
   43  
   44  def _streamed(client: TestClient) -> dict:
   45      """The snapshot the live stream sends now (after one hub tick)."""
   46      client.app.state.services.hub.tick()
   47      with client.websocket_connect(WS) as ws:
   48          for _ in range(5):
   49              message = ws.receive_json()
   50              if message["type"] == "snapshot":
   51                  return message["data"]
   52      raise AssertionError("no snapshot streamed")
   53  
   54  
   55  # ---- hosting ---------------------------------------------------------------------------------
   56  
   57  
   58  def test_mock_mode_hosts_both_robots_and_both_run(dual):
   59      manager = dual.app.state.services.runtime_manager
   60      assert manager.hosted_robot_ids == ("booster_t2", "unitree_r1")
   61      assert manager.owner_robot_id == "booster_t2"
   62      unitree = dual.get("/api/robots/unitree_r1/runtime").json()
   63      assert unitree["runtime_state"] == "RUNNING" and unitree["runtime_owner"] is True
   64      assert unitree["data_source"] == "MOCK" and unitree["execution_mode"] == "MOCK"
   65      assert unitree["releasable"] is True
   66      assert [h["label"] for h in unitree["hops"]] == ["Mock feed"]
   67  
   68  
   69  def test_the_live_stream_follows_the_selected_robot(dual):
   70      assert _streamed(dual)["robot_id"] == "booster_t2"
   71      assert dual.post("/api/robots/active/unitree_r1").status_code == 200
   72      snap = _streamed(dual)
   73      assert snap["robot_id"] == "unitree_r1" and snap["source"] == "MOCK"
   74      assert len(snap["robot_state"]["joints"]) == 26
   75      assert dual.post("/api/robots/active/booster_t2").status_code == 200
   76      assert _streamed(dual)["robot_id"] == "booster_t2"
   77  
   78  
   79  def test_r1_snapshot_is_labelled_mock_and_claims_no_teleop_or_bridge(dual):
   80      snap = dual.get("/api/robots/unitree_r1/telemetry").json()
   81      assert snap["source"] == "MOCK" and snap["backend"]["mode"] == "MOCK"
   82      assert snap["robot"]["link"]["state"] == "MOCK" and snap["robot"]["sdk"] == "MOCK"
   83      assert snap["teleop"]["state"] == "UNAVAILABLE" and snap["teleop"]["freshness"]["received"] is False
   84      assert snap["bridge"]["freshness"]["received"] is False
   85      assert snap["limits"] == {"vx_max": 0.0, "vy_max": 0.0, "vyaw_max": 0.0}
   86      assert any("simulated" in a["message"] for a in snap["alerts"])
   87  
   88  
   89  def test_r1_joint_names_come_from_the_r1_project_mapping(dual):
   90      snap = dual.get("/api/robots/unitree_r1/telemetry").json()
   91      workspace = Path(dual.app.state.services.registry.adapter("unitree_r1").descriptor.workspace)
   92      mapping = workspace / "config" / "r1_joint_mapping.json"
   93      if not mapping.is_file():
   94          pytest.skip("Unitree R1 project not found")
   95      expected = [item["name"] for item in json.loads(mapping.read_text())]
   96      assert [j["name"] for j in snap["robot_state"]["joints"]] == expected
   97  
   98  
   99  def test_r1_sensors_are_live_mock_data_and_unreported_groups_stay_unreported(dual):
  100      snap = dual.get("/api/robots/unitree_r1/sensors").json()
  101      assert snap["origin"] == "MOCK" and "simulated" in snap["detail"]
  102      for key in ("joints", "imu", "temperatures"):
  103          assert snap[key]["state"] == "LIVE", key
  104      assert len(snap["joints"]["values"]["joints"]) == 26
  105      for key in ("battery", "odometry", "cameras", "lidar"):
  106          assert snap[key]["state"] == "NOT_REPORTED", key
  107  
  108  
  109  def test_r1_teleop_stays_integration_pending_and_physical_stays_denied(dual):
  110      dual.post("/api/robots/active/unitree_r1")
  111      refused = dual.post("/api/robots/unitree_r1/teleop/cmd-vel", json={"vx": 0.1, "vy": 0.0, "vyaw": 0.0})
  112      assert refused.status_code == 409 and refused.json()["detail"]["code"] == "ROBOT_INTEGRATION_PENDING"
  113      safety = dual.get("/api/robots/unitree_r1/safety").json()
  114      assert safety["summary"]["physical_execution"] == "DENIED"
  115      status = dual.app.state.services.registry.adapter("unitree_r1").get_runtime_status()
  116      assert status["command_execution_enabled"] is False
  117      assert status["system"]["command"]["armed"] is False and status["system"]["simulated"] is True
  118  
  119  
  120  def test_health_reports_the_r1_as_connected_mock(dual):
  121      robots = {r["robot_id"]: r for r in dual.get("/api/health").json()["robots"]}
  122      assert robots["unitree_r1"]["status"] == "CONNECTED"
  123      assert robots["unitree_r1"]["detail"] == "Mock feed: simulated R1 data"
  124      assert robots["booster_t2"]["status"] == "CONNECTED"
  125  
  126  
  127  def test_transitions_are_logged_per_robot_and_the_r1_has_no_bridge_topic(dual):
  128      dual.app.state.services.hub.tick()
  129      entries = dual.get("/api/logs", params={"robot_id": "unitree_r1", "limit": 200}).json()
  130      assert any(e["code"] == "state_transition" for e in entries)
  131      assert not any("bridge status" in e["message"] or "teleop status" in e["message"] for e in entries)
  132  
  133  
  134  def test_mock_mode_imports_no_vendor_stack():
  135      code = (
  136          "import sys; sys.path.insert(0, '.');"
  137          "from fastapi.testclient import TestClient;"
  138          "from app.config.settings import Settings; from app.main import create_app;"
  139          "app = create_app(Settings(mock_mode=True, mock_scenario='idle', unitree_r1_mock=True), run_background=False);"
  140          "c = TestClient(app, base_url='http://127.0.0.1:8000', client=('127.0.0.1', 50000)).__enter__();"
  141          "c.post('/api/robots/active/unitree_r1'); c.get('/api/robots/unitree_r1/sensors'); app.state.services.hub.tick();"
  142          "import json; print(json.dumps(sorted(m for m in sys.modules if m.split('.')[0] in "
  143          "('unitree_sdk2py', 'cyclonedds', 'rclpy', 'unitree_r1'))))"
  144      )
  145      out = subprocess.run([sys.executable, "-c", code], cwd=BACKEND, capture_output=True, text=True, timeout=120)
  146      assert out.returncode == 0, out.stderr[-2000:]
  147      assert json.loads(out.stdout.strip().splitlines()[-1]) == []
  148  
  149  
  150  # ---- policy: only simulations co-host, only beside a mock owner ------------------------------
  151  
  152  
  153  def test_switch_off_keeps_the_single_robot_backend():
  154      services = build_services(Settings(mock_mode=True, mock_scenario="idle", unitree_r1_mock=False))
  155      assert services.runtime_manager.hosted_robot_ids == ("booster_t2",)
  156  
  157  
  158  def test_ros_mode_never_builds_the_r1_simulation():
  159      services = build_services(Settings(mock_mode=False, unitree_r1_mock=True), feed=FakeRosFeed())
  160      assert services.runtime_manager.hosted_robot_ids == ("booster_t2",)
  161      assert services.registry.adapter("unitree_r1").mock_active is False
  162  
  163  
  164  def test_a_real_r1_runtime_is_never_co_hosted_beside_the_mock_owner():
  165      """An adapter around a runtime factory builds the real R1Robot: refused, nothing built."""
  166      built = []
  167  
  168      def loader(config):
  169          built.append(config)
  170          raise AssertionError("R1Robot must not be built")
  171  
  172      factory = UnitreeR1RuntimeFactory(config=UnitreeR1RuntimeConfig(network_interface="r1test0", initialize_dds=True),
  173                                        robot_class_loader=loader)
  174      registry = RobotRegistry([BoosterT2Adapter(), UnitreeR1Adapter(runtime_factory=factory)])
  175      manager = RobotRuntimeManager(registry, DUAL, LogService(100))
  176      manager.load("booster_t2")
  177      with pytest.raises(RuntimeOwnershipConflict):
  178          manager.load("unitree_r1")
  179      assert built == [] and manager.hosted_robot_ids == ("booster_t2",)
  180  
  181  
  182  def test_the_simulation_needs_a_mock_owner():
  183      registry = RobotRegistry([BoosterT2Adapter(), UnitreeR1Adapter()])
  184      manager = RobotRuntimeManager(registry, Settings(mock_mode=False, unitree_r1_mock=True), LogService(100))
  185      manager.load("booster_t2", feed=FakeRosFeed())
  186      with pytest.raises(RuntimeOwnershipConflict):
  187          manager.load("unitree_r1")
  188  
  189  
  190  def test_the_r1_simulation_can_be_released():
  191      services = build_services(DUAL)
  192      manager = services.runtime_manager
  193      asyncio.run(manager.start_all())
  194      asyncio.run(manager.release("unitree_r1"))
  195      assert manager.hosted_robot_ids == ("booster_t2",)
  196      assert services.registry.adapter("unitree_r1").mock_active is False
  197  
  198  
  199  # ---- the simulation itself -------------------------------------------------------------------
  200  
  201  
  202  def test_joint_mapping_falls_back_to_26_generic_joints(tmp_path):
  203      joints = load_joint_mapping(tmp_path)
  204      assert len(joints) == 26 and joints[0]["name"] == "joint_00"
  205      (tmp_path / "config").mkdir()
  206      (tmp_path / "config" / "r1_joint_mapping.json").write_text('[{"logical_index": 0, "idl_index": 3, "name": "Hip"}]')
  207      assert load_joint_mapping(tmp_path) == [{"logical_index": 0, "idl_index": 3, "name": "Hip"}]
  208      (tmp_path / "config" / "r1_joint_mapping.json").write_text("not json")
  209      assert len(load_joint_mapping(tmp_path)) == 26
  210  
  211  
  212  def test_simulated_reader_waits_until_started_and_never_arms():
  213      now = [100.0]
  214      robot = SimulatedR1Robot(load_joint_mapping(Path("/nonexistent")), clock=lambda: now[0])
  215      assert robot.get_stream_health()["lowstate"]["status"] == "WAITING"
  216      assert robot.get_joint_states() == [] and robot.get_imu_state()["available"] is False
  217      robot.start_state_reader()
  218      now[0] += 2.0
  219      health = robot.get_stream_health()
  220      assert health["lowstate"]["status"] == "OK" and health["lowstate"]["count"] == 1000
  221      assert all(j["available"] for j in robot.get_joint_states())
  222      status = robot.get_command_status()
  223      assert (status["enable_commands"], status["initialized"], status["armed"]) == (False, False, False)
  224      assert robot.initialize_dds is False
  225  
  226  
  227  def test_r1_telemetry_path_serves_only_its_robot(dual):
  228      adapter = dual.app.state.services.registry.adapter("unitree_r1")
  229      assert adapter.paths.telemetry.robot_id == "unitree_r1"
  230      assert adapter.paths.telemetry.source == DataSource.MOCK
  231      assert adapter.availability("telemetry").available is True
  232      assert adapter.availability("teleop").available is False
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Dual-robot mock mode: a simulated Unitree R1 beside the Booster mock feed. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Selecting a robot makes the live stream that robot's data; every R1 value is | Statement / continuation | Contributes Selecting a robot makes the live stream that robot's data; every R1 value is to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | simulated and labelled MOCK; nothing reaches DDS, the Unitree SDK or a robot; | Statement / continuation | Contributes simulated and labelled MOCK; nothing reaches DDS, the Unitree SDK or a robot; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | ROS mode and real runtimes keep the one-runtime-per-process policy. | Statement / continuation | Contributes ROS mode and real runtimes keep the one-runtime-per-process policy. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | import asyncio | Python import | import asyncio | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | import subprocess | Python import | import subprocess | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.models.status import DataSource | Python import | from app.models.status import DataSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from app.robots.unitree_r1.adapter import UnitreeR1Adapter | Python import | from app.robots.unitree_r1.adapter import UnitreeR1Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from app.robots.unitree_r1.mock_runtime import SimulatedR1Robot, load_joint_mapping | Python import | from app.robots.unitree_r1.mock_runtime import SimulatedR1Robot, load_joint_mapping | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory | Python import | from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.services.container import build_services | Python import | from app.services.container import build_services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from app.services.runtime_manager import RobotRuntimeManager, RuntimeOwnershipConflict | Python import | from app.services.runtime_manager import RobotRuntimeManager, RuntimeOwnershipConflict | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from tests.conftest import LOCAL, FakeRosFeed | Python import | from tests.conftest import LOCAL, FakeRosFeed | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | BACKEND = Path(__file__).resolve().parents[1] | Assignment / annotation | Updates BACKEND from Path(__file__).resolve().parents[1]. | Evaluated in module / file scope; state changes may affect later calls. | BACKEND |
| 33 | DUAL = Settings(mock_mode=True, mock_scenario="idle", unitree_r1_mock=True) | Assignment / annotation | Updates DUAL from Settings(mock_mode=True, mock_scenario='idle', unitree_r1_mock=True). | Evaluated in module / file scope; state changes may affect later calls. | DUAL |
| 34 | WS = "ws://127.0.0.1:8000/ws/telemetry" | Assignment / annotation | Updates WS from 'ws://127.0.0.1:8000/ws/telemetry'. | Evaluated in module / file scope; state changes may affect later calls. | WS |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | @pytest.fixture | Statement / continuation | Contributes @pytest.fixture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | def dual(): | Function definition | Binds dual with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | dual |
| 39 | app = create_app(DUAL, run_background=False) | Assignment / annotation | Updates app from create_app(DUAL, run_background=False). | Evaluated in dual; state changes may affect later calls. | app |
| 40 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 41 | yield client | Statement / continuation | Contributes yield client to the surrounding expression, declaration or configuration. | Interpreted in dual; effects depend on adjacent lines. | Enclosing construct |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | def _streamed(client: TestClient) -&gt; dict: | Function definition | Binds _streamed with arguments client: TestClient . | Defines the callable during module or class initialization; body runs on invocation. | _streamed |
| 45 | """The snapshot the live stream sends now (after one hub tick).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 46 | client.app.state.services.hub.tick() | Function or method call | Applies client.app.state.services.hub.tick to the configured arguments. | Runs when _streamed reaches the expression. | client.app.state.services.hub.tick |
| 47 | with client.websocket_connect(WS) as ws: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 48 | for _ in range(5): | Iteration | Binds _ for members of range(5). | Repeats the enclosed operations in _streamed. | Loop body |
| 49 | message = ws.receive_json() | Assignment / annotation | Updates message from ws.receive_json(). | Evaluated in _streamed; state changes may affect later calls. | message |
| 50 | if message["type"] == "snapshot": | Conditional | Checks message['type'] == 'snapshot'. | Only the matching branch executes in _streamed. | Branch body |
| 51 | return message["data"] | Return | Exits with message['data']. | Control and any result return to the caller. | Caller |
| 52 | raise AssertionError("no snapshot streamed") | Exception | Raises AssertionError('no snapshot streamed'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | # ---- hosting --------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | def test_mock_mode_hosts_both_robots_and_both_run(dual): | Function definition | Binds test_mock_mode_hosts_both_robots_and_both_run with arguments dual . | Defines the callable during module or class initialization; body runs on invocation. | test_mock_mode_hosts_both_robots_and_both_run |
| 59 | manager = dual.app.state.services.runtime_manager | Assignment / annotation | Updates manager from dual.app.state.services.runtime_manager. | Evaluated in test_mock_mode_hosts_both_robots_and_both_run; state changes may affect later calls. | manager |
| 60 | assert manager.hosted_robot_ids == ("booster_t2", "unitree_r1") | Assertion | Checks manager.hosted_robot_ids == ('booster_t2', 'unitree_r1'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 61 | assert manager.owner_robot_id == "booster_t2" | Assertion | Checks manager.owner_robot_id == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 62 | unitree = dual.get("/api/robots/unitree_r1/runtime").json() | Assignment / annotation | Updates unitree from dual.get('/api/robots/unitree_r1/runtime').json(). | Evaluated in test_mock_mode_hosts_both_robots_and_both_run; state changes may affect later calls. | unitree |
| 63 | assert unitree["runtime_state"] == "RUNNING" and unitree["runtime_owner"] is True | Assertion | Checks unitree['runtime_state'] == 'RUNNING' and unitree['runtime_owner'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 64 | assert unitree["data_source"] == "MOCK" and unitree["execution_mode"] == "MOCK" | Assertion | Checks unitree['data_source'] == 'MOCK' and unitree['execution_mode'] == 'MOCK'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 65 | assert unitree["releasable"] is True | Assertion | Checks unitree['releasable'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 66 | assert [h["label"] for h in unitree["hops"]] == ["Mock feed"] | Assertion | Checks [h['label'] for h in unitree['hops']] == ['Mock feed']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | def test_the_live_stream_follows_the_selected_robot(dual): | Function definition | Binds test_the_live_stream_follows_the_selected_robot with arguments dual . | Defines the callable during module or class initialization; body runs on invocation. | test_the_live_stream_follows_the_selected_robot |
| 70 | assert _streamed(dual)["robot_id"] == "booster_t2" | Assertion | Checks _streamed(dual)['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 71 | assert dual.post("/api/robots/active/unitree_r1").status_code == 200 | Assertion | Checks dual.post('/api/robots/active/unitree_r1').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 72 | snap = _streamed(dual) | Assignment / annotation | Updates snap from _streamed(dual). | Evaluated in test_the_live_stream_follows_the_selected_robot; state changes may affect later calls. | snap |
| 73 | assert snap["robot_id"] == "unitree_r1" and snap["source"] == "MOCK" | Assertion | Checks snap['robot_id'] == 'unitree_r1' and snap['source'] == 'MOCK'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 74 | assert len(snap["robot_state"]["joints"]) == 26 | Assertion | Checks len(snap['robot_state']['joints']) == 26. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 75 | assert dual.post("/api/robots/active/booster_t2").status_code == 200 | Assertion | Checks dual.post('/api/robots/active/booster_t2').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 76 | assert _streamed(dual)["robot_id"] == "booster_t2" | Assertion | Checks _streamed(dual)['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | def test_r1_snapshot_is_labelled_mock_and_claims_no_teleop_or_bridge(dual): | Function definition | Binds test_r1_snapshot_is_labelled_mock_and_claims_no_teleop_or_bridge with arguments dual . | Defines the callable during module or class initialization; body runs on invocation. | test_r1_snapshot_is_labelled_mock_and_claims_no_teleop_or_bridge |
| 80 | snap = dual.get("/api/robots/unitree_r1/telemetry").json() | Assignment / annotation | Updates snap from dual.get('/api/robots/unitree_r1/telemetry').json(). | Evaluated in test_r1_snapshot_is_labelled_mock_and_claims_no_teleop_or_bridge; state changes may affect later calls. | snap |
| 81 | assert snap["source"] == "MOCK" and snap["backend"]["mode"] == "MOCK" | Assertion | Checks snap['source'] == 'MOCK' and snap['backend']['mode'] == 'MOCK'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 82 | assert snap["robot"]["link"]["state"] == "MOCK" and snap["robot"]["sdk"] == "MOCK" | Assertion | Checks snap['robot']['link']['state'] == 'MOCK' and snap['robot']['sdk'] == 'MOCK'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 83 | assert snap["teleop"]["state"] == "UNAVAILABLE" and snap["teleop"]["freshness"]["received"] is False | Assertion | Checks snap['teleop']['state'] == 'UNAVAILABLE' and snap['teleop']['freshness']['received'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 84 | assert snap["bridge"]["freshness"]["received"] is False | Assertion | Checks snap['bridge']['freshness']['received'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 85 | assert snap["limits"] == {"vx_max": 0.0, "vy_max": 0.0, "vyaw_max": 0.0} | Assertion | Checks snap['limits'] == {'vx_max': 0.0, 'vy_max': 0.0, 'vyaw_max': 0.0}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 86 | assert any("simulated" in a["message"] for a in snap["alerts"]) | Assertion | Checks any(('simulated' in a['message'] for a in snap['alerts'])). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | def test_r1_joint_names_come_from_the_r1_project_mapping(dual): | Function definition | Binds test_r1_joint_names_come_from_the_r1_project_mapping with arguments dual . | Defines the callable during module or class initialization; body runs on invocation. | test_r1_joint_names_come_from_the_r1_project_mapping |
| 90 | snap = dual.get("/api/robots/unitree_r1/telemetry").json() | Assignment / annotation | Updates snap from dual.get('/api/robots/unitree_r1/telemetry').json(). | Evaluated in test_r1_joint_names_come_from_the_r1_project_mapping; state changes may affect later calls. | snap |
| 91 | workspace = Path(dual.app.state.services.registry.adapter("unitree_r1").descriptor.workspace) | Assignment / annotation | Updates workspace from Path(dual.app.state.services.registry.adapter('unitree_r1').descriptor.workspace). | Evaluated in test_r1_joint_names_come_from_the_r1_project_mapping; state changes may affect later calls. | workspace |
| 92 | mapping = workspace / "config" / "r1_joint_mapping.json" | Assignment / annotation | Updates mapping from workspace / 'config' / 'r1_joint_mapping.json'. | Evaluated in test_r1_joint_names_come_from_the_r1_project_mapping; state changes may affect later calls. | mapping |
| 93 | if not mapping.is_file(): | Conditional | Checks not mapping.is_file(). | Only the matching branch executes in test_r1_joint_names_come_from_the_r1_project_mapping. | Branch body |
| 94 | pytest.skip("Unitree R1 project not found") | Function or method call | Applies pytest.skip to 'Unitree R1 project not found'. | Runs when test_r1_joint_names_come_from_the_r1_project_mapping reaches the expression. | pytest.skip |
| 95 | expected = [item["name"] for item in json.loads(mapping.read_text())] | API call | Invokes mapping.read_text with the resolved arguments. | mapping.read_text. Runs in test_r1_joint_names_come_from_the_r1_project_mapping. | mapping.read_text |
| 96 | assert [j["name"] for j in snap["robot_state"]["joints"]] == expected | Assertion | Checks [j['name'] for j in snap['robot_state']['joints']] == expected. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | def test_r1_sensors_are_live_mock_data_and_unreported_groups_stay_unreported(dual): | Function definition | Binds test_r1_sensors_are_live_mock_data_and_unreported_groups_stay_unreported with arguments dual . | Defines the callable during module or class initialization; body runs on invocation. | test_r1_sensors_are_live_mock_data_and_unreported_groups_stay_unreported |
| 100 | snap = dual.get("/api/robots/unitree_r1/sensors").json() | Assignment / annotation | Updates snap from dual.get('/api/robots/unitree_r1/sensors').json(). | Evaluated in test_r1_sensors_are_live_mock_data_and_unreported_groups_stay_unreported; state changes may affect later calls. | snap |
| 101 | assert snap["origin"] == "MOCK" and "simulated" in snap["detail"] | Assertion | Checks snap['origin'] == 'MOCK' and 'simulated' in snap['detail']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 102 | for key in ("joints", "imu", "temperatures"): | Iteration | Binds key for members of ('joints', 'imu', 'temperatures'). | Repeats the enclosed operations in test_r1_sensors_are_live_mock_data_and_unreported_groups_stay_unreported. | Loop body |
| 103 | assert snap[key]["state"] == "LIVE", key | Assertion | Checks snap[key]['state'] == 'LIVE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 104 | assert len(snap["joints"]["values"]["joints"]) == 26 | Assertion | Checks len(snap['joints']['values']['joints']) == 26. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 105 | for key in ("battery", "odometry", "cameras", "lidar"): | Iteration | Binds key for members of ('battery', 'odometry', 'cameras', 'lidar'). | Repeats the enclosed operations in test_r1_sensors_are_live_mock_data_and_unreported_groups_stay_unreported. | Loop body |
| 106 | assert snap[key]["state"] == "NOT_REPORTED", key | Assertion | Checks snap[key]['state'] == 'NOT_REPORTED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | def test_r1_teleop_stays_integration_pending_and_physical_stays_denied(dual): | Function definition | Binds test_r1_teleop_stays_integration_pending_and_physical_stays_denied with arguments dual . | Defines the callable during module or class initialization; body runs on invocation. | test_r1_teleop_stays_integration_pending_and_physical_stays_denied |
| 110 | dual.post("/api/robots/active/unitree_r1") | Function or method call | Applies dual.post to '/api/robots/active/unitree_r1'. | Runs when test_r1_teleop_stays_integration_pending_and_physical_stays_denied reaches the expression. | dual.post |
| 111 | refused = dual.post("/api/robots/unitree_r1/teleop/cmd-vel", json={"vx": 0.1, "vy": 0.0, "vyaw": 0.0}) | Assignment / annotation | Updates refused from dual.post('/api/robots/unitree_r1/teleop/cmd-vel', json={'vx': 0.1, 'vy': 0.0, 'vyaw': 0.0}). | Evaluated in test_r1_teleop_stays_integration_pending_and_physical_stays_denied; state changes may affect later calls. | refused |
| 112 | assert refused.status_code == 409 and refused.json()["detail"]["code"] == "ROBOT_INTEGRATION_PENDING" | Assertion | Checks refused.status_code == 409 and refused.json()['detail']['code'] == 'ROBOT_INTEGRATION_PENDING'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 113 | safety = dual.get("/api/robots/unitree_r1/safety").json() | Assignment / annotation | Updates safety from dual.get('/api/robots/unitree_r1/safety').json(). | Evaluated in test_r1_teleop_stays_integration_pending_and_physical_stays_denied; state changes may affect later calls. | safety |
| 114 | assert safety["summary"]["physical_execution"] == "DENIED" | Assertion | Checks safety['summary']['physical_execution'] == 'DENIED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 115 | status = dual.app.state.services.registry.adapter("unitree_r1").get_runtime_status() | Assignment / annotation | Updates status from dual.app.state.services.registry.adapter('unitree_r1').get_runtime_status(). | Evaluated in test_r1_teleop_stays_integration_pending_and_physical_stays_denied; state changes may affect later calls. | status |
| 116 | assert status["command_execution_enabled"] is False | Assertion | Checks status['command_execution_enabled'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 117 | assert status["system"]["command"]["armed"] is False and status["system"]["simulated"] is True | Assertion | Checks status['system']['command']['armed'] is False and status['system']['simulated'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | def test_health_reports_the_r1_as_connected_mock(dual): | Function definition | Binds test_health_reports_the_r1_as_connected_mock with arguments dual . | Defines the callable during module or class initialization; body runs on invocation. | test_health_reports_the_r1_as_connected_mock |
| 121 | robots = {r["robot_id"]: r for r in dual.get("/api/health").json()["robots"]} | Assignment / annotation | Updates robots from {r['robot_id']: r for r in dual.get('/api/health').json()['robots']}. | Evaluated in test_health_reports_the_r1_as_connected_mock; state changes may affect later calls. | robots |
| 122 | assert robots["unitree_r1"]["status"] == "CONNECTED" | Assertion | Checks robots['unitree_r1']['status'] == 'CONNECTED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 123 | assert robots["unitree_r1"]["detail"] == "Mock feed: simulated R1 data" | Assertion | Checks robots['unitree_r1']['detail'] == 'Mock feed: simulated R1 data'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 124 | assert robots["booster_t2"]["status"] == "CONNECTED" | Assertion | Checks robots['booster_t2']['status'] == 'CONNECTED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | def test_transitions_are_logged_per_robot_and_the_r1_has_no_bridge_topic(dual): | Function definition | Binds test_transitions_are_logged_per_robot_and_the_r1_has_no_bridge_topic with arguments dual . | Defines the callable during module or class initialization; body runs on invocation. | test_transitions_are_logged_per_robot_and_the_r1_has_no_bridge_topic |
| 128 | dual.app.state.services.hub.tick() | Function or method call | Applies dual.app.state.services.hub.tick to the configured arguments. | Runs when test_transitions_are_logged_per_robot_and_the_r1_has_no_bridge_topic reaches the expression. | dual.app.state.services.hub.tick |
| 129 | entries = dual.get("/api/logs", params={"robot_id": "unitree_r1", "limit": 200}).json() | Assignment / annotation | Updates entries from dual.get('/api/logs', params={'robot_id': 'unitree_r1', 'limit': 200}).json(). | Evaluated in test_transitions_are_logged_per_robot_and_the_r1_has_no_bridge_topic; state changes may affect later calls. | entries |
| 130 | assert any(e["code"] == "state_transition" for e in entries) | Assertion | Checks any((e['code'] == 'state_transition' for e in entries)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 131 | assert not any("bridge status" in e["message"] or "teleop status" in e["message"] for e in entries) | Assertion | Checks not any(('bridge status' in e['message'] or 'teleop status' in e['message'] for e in entries)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | def test_mock_mode_imports_no_vendor_stack(): | Function definition | Binds test_mock_mode_imports_no_vendor_stack with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_mock_mode_imports_no_vendor_stack |
| 135 | code = ( | Assignment / annotation | Updates code from "import sys; sys.path.insert(0, '.');from fastapi.testclient import TestClient;from app.config.settings import Settings; from app.main import create_app;app = …. | Evaluated in test_mock_mode_imports_no_vendor_stack; state changes may affect later calls. | code |
| 136 | "import sys; sys.path.insert(0, '.');" | Statement / continuation | Contributes "import sys; sys.path.insert(0, '.');" to the surrounding expression, declaration or configuration. | Interpreted in test_mock_mode_imports_no_vendor_stack; effects depend on adjacent lines. | Enclosing construct |
| 137 | "from fastapi.testclient import TestClient;" | Statement / continuation | Contributes "from fastapi.testclient import TestClient;" to the surrounding expression, declaration or configuration. | Interpreted in test_mock_mode_imports_no_vendor_stack; effects depend on adjacent lines. | Enclosing construct |
| 138 | "from app.config.settings import Settings; from app.main import create_app;" | Statement / continuation | Contributes "from app.config.settings import Settings; from app.main import create_app;" to the surrounding expression, declaration or configuration. | Interpreted in test_mock_mode_imports_no_vendor_stack; effects depend on adjacent lines. | Enclosing construct |
| 139 | "app = create_app(Settings(mock_mode=True, mock_scenario='idle', unitree_r1_mock=True), run_background=False);" | Statement / continuation | Contributes "app = create_app(Settings(mock_mode=True, mock_scenario='idle', unitree_r1_mock=True), run_background=False);" to the surrounding expression, declaration or configuration. | Interpreted in test_mock_mode_imports_no_vendor_stack; effects depend on adjacent lines. | Enclosing construct |
| 140 | "c = TestClient(app, base_url='http://127.0.0.1:8000', client=('127.0.0.1', 50000)).__enter__();" | Statement / continuation | Contributes "c = TestClient(app, base_url='http://127.0.0.1:8000', client=('127.0.0.1', 50000)).__enter__();" to the surrounding expression, declaration or configuration. | Interpreted in test_mock_mode_imports_no_vendor_stack; effects depend on adjacent lines. | Enclosing construct |
| 141 | "c.post('/api/robots/active/unitree_r1'); c.get('/api/robots/unitree_r1/sensors'); app.state.services.hub.tick();" | Statement / continuation | Contributes "c.post('/api/robots/active/unitree_r1'); c.get('/api/robots/unitree_r1/sensors'); app.state.services.hub.tick();" to the surrounding expression, declaration or configuration. | Interpreted in test_mock_mode_imports_no_vendor_stack; effects depend on adjacent lines. | Enclosing construct |
| 142 | "import json; print(json.dumps(sorted(m for m in sys.modules if m.split('.')[0] in " | Statement / continuation | Contributes "import json; print(json.dumps(sorted(m for m in sys.modules if m.split('.')[0] in " to the surrounding expression, declaration or configuration. | Interpreted in test_mock_mode_imports_no_vendor_stack; effects depend on adjacent lines. | Enclosing construct |
| 143 | "('unitree_sdk2py', 'cyclonedds', 'rclpy', 'unitree_r1'))))" | Statement / continuation | Contributes "('unitree_sdk2py', 'cyclonedds', 'rclpy', 'unitree_r1'))))" to the surrounding expression, declaration or configuration. | Interpreted in test_mock_mode_imports_no_vendor_stack; effects depend on adjacent lines. | Enclosing construct |
| 144 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 145 | out = subprocess.run([sys.executable, "-c", code], cwd=BACKEND, capture_output=True, text=True, timeout=120) | API call | Invokes subprocess.run with the resolved arguments. | [sys.executable, '-c', code], cwd=BACKEND, capture_output=True, text=True, timeout=120. Runs in test_mock_mode_imports_no_vendor_stack. | subprocess.run |
| 146 | assert out.returncode == 0, out.stderr[-2000:] | Assertion | Checks out.returncode == 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 147 | assert json.loads(out.stdout.strip().splitlines()[-1]) == [] | Assertion | Checks json.loads(out.stdout.strip().splitlines()[-1]) == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | # ---- policy: only simulations co-host, only beside a mock owner ------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | def test_switch_off_keeps_the_single_robot_backend(): | Function definition | Binds test_switch_off_keeps_the_single_robot_backend with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_switch_off_keeps_the_single_robot_backend |
| 154 | services = build_services(Settings(mock_mode=True, mock_scenario="idle", unitree_r1_mock=False)) | Assignment / annotation | Updates services from build_services(Settings(mock_mode=True, mock_scenario='idle', unitree_r1_mock=False)). | Evaluated in test_switch_off_keeps_the_single_robot_backend; state changes may affect later calls. | services |
| 155 | assert services.runtime_manager.hosted_robot_ids == ("booster_t2",) | Assertion | Checks services.runtime_manager.hosted_robot_ids == ('booster_t2',). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | def test_ros_mode_never_builds_the_r1_simulation(): | Function definition | Binds test_ros_mode_never_builds_the_r1_simulation with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_ros_mode_never_builds_the_r1_simulation |
| 159 | services = build_services(Settings(mock_mode=False, unitree_r1_mock=True), feed=FakeRosFeed()) | Assignment / annotation | Updates services from build_services(Settings(mock_mode=False, unitree_r1_mock=True), feed=FakeRosFeed()). | Evaluated in test_ros_mode_never_builds_the_r1_simulation; state changes may affect later calls. | services |
| 160 | assert services.runtime_manager.hosted_robot_ids == ("booster_t2",) | Assertion | Checks services.runtime_manager.hosted_robot_ids == ('booster_t2',). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 161 | assert services.registry.adapter("unitree_r1").mock_active is False | Assertion | Checks services.registry.adapter('unitree_r1').mock_active is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | def test_a_real_r1_runtime_is_never_co_hosted_beside_the_mock_owner(): | Function definition | Binds test_a_real_r1_runtime_is_never_co_hosted_beside_the_mock_owner with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_real_r1_runtime_is_never_co_hosted_beside_the_mock_owner |
| 165 | """An adapter around a runtime factory builds the real R1Robot: refused, nothing built.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 166 | built = [] | Assignment / annotation | Updates built from []. | Evaluated in test_a_real_r1_runtime_is_never_co_hosted_beside_the_mock_owner; state changes may affect later calls. | built |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | def loader(config): | Function definition | Binds loader with arguments config . | Defines the callable during module or class initialization; body runs on invocation. | loader |
| 169 | built.append(config) | Function or method call | Applies built.append to config. | Runs when test_a_real_r1_runtime_is_never_co_hosted_beside_the_mock_owner.loader reaches the expression. | built.append |
| 170 | raise AssertionError("R1Robot must not be built") | Exception | Raises AssertionError('R1Robot must not be built'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | factory = UnitreeR1RuntimeFactory(config=UnitreeR1RuntimeConfig(network_interface="r1test0", initialize_dds=True), | Assignment / annotation | Updates factory from UnitreeR1RuntimeFactory(config=UnitreeR1RuntimeConfig(network_interface='r1test0', initialize_dds=True), robot_class_loader=loader). | Evaluated in test_a_real_r1_runtime_is_never_co_hosted_beside_the_mock_owner; state changes may affect later calls. | factory |
| 173 | robot_class_loader=loader) | Statement / continuation | Contributes robot_class_loader=loader) to the surrounding expression, declaration or configuration. | Interpreted in test_a_real_r1_runtime_is_never_co_hosted_beside_the_mock_owner; effects depend on adjacent lines. | Enclosing construct |
| 174 | registry = RobotRegistry([BoosterT2Adapter(), UnitreeR1Adapter(runtime_factory=factory)]) | Assignment / annotation | Updates registry from RobotRegistry([BoosterT2Adapter(), UnitreeR1Adapter(runtime_factory=factory)]). | Evaluated in test_a_real_r1_runtime_is_never_co_hosted_beside_the_mock_owner; state changes may affect later calls. | registry |
| 175 | manager = RobotRuntimeManager(registry, DUAL, LogService(100)) | Assignment / annotation | Updates manager from RobotRuntimeManager(registry, DUAL, LogService(100)). | Evaluated in test_a_real_r1_runtime_is_never_co_hosted_beside_the_mock_owner; state changes may affect later calls. | manager |
| 176 | manager.load("booster_t2") | Function or method call | Applies manager.load to 'booster_t2'. | Runs when test_a_real_r1_runtime_is_never_co_hosted_beside_the_mock_owner reaches the expression. | manager.load |
| 177 | with pytest.raises(RuntimeOwnershipConflict): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 178 | manager.load("unitree_r1") | Function or method call | Applies manager.load to 'unitree_r1'. | Runs when test_a_real_r1_runtime_is_never_co_hosted_beside_the_mock_owner reaches the expression. | manager.load |
| 179 | assert built == [] and manager.hosted_robot_ids == ("booster_t2",) | Assertion | Checks built == [] and manager.hosted_robot_ids == ('booster_t2',). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | def test_the_simulation_needs_a_mock_owner(): | Function definition | Binds test_the_simulation_needs_a_mock_owner with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_simulation_needs_a_mock_owner |
| 183 | registry = RobotRegistry([BoosterT2Adapter(), UnitreeR1Adapter()]) | Assignment / annotation | Updates registry from RobotRegistry([BoosterT2Adapter(), UnitreeR1Adapter()]). | Evaluated in test_the_simulation_needs_a_mock_owner; state changes may affect later calls. | registry |
| 184 | manager = RobotRuntimeManager(registry, Settings(mock_mode=False, unitree_r1_mock=True), LogService(100)) | Assignment / annotation | Updates manager from RobotRuntimeManager(registry, Settings(mock_mode=False, unitree_r1_mock=True), LogService(100)). | Evaluated in test_the_simulation_needs_a_mock_owner; state changes may affect later calls. | manager |
| 185 | manager.load("booster_t2", feed=FakeRosFeed()) | Function or method call | Applies manager.load to 'booster_t2'. | Runs when test_the_simulation_needs_a_mock_owner reaches the expression. | manager.load |
| 186 | with pytest.raises(RuntimeOwnershipConflict): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 187 | manager.load("unitree_r1") | Function or method call | Applies manager.load to 'unitree_r1'. | Runs when test_the_simulation_needs_a_mock_owner reaches the expression. | manager.load |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | def test_the_r1_simulation_can_be_released(): | Function definition | Binds test_the_r1_simulation_can_be_released with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_r1_simulation_can_be_released |
| 191 | services = build_services(DUAL) | Assignment / annotation | Updates services from build_services(DUAL). | Evaluated in test_the_r1_simulation_can_be_released; state changes may affect later calls. | services |
| 192 | manager = services.runtime_manager | Assignment / annotation | Updates manager from services.runtime_manager. | Evaluated in test_the_r1_simulation_can_be_released; state changes may affect later calls. | manager |
| 193 | asyncio.run(manager.start_all()) | API call | Invokes asyncio.run with the resolved arguments. | manager.start_all(). Runs in test_the_r1_simulation_can_be_released. | asyncio.run |
| 194 | asyncio.run(manager.release("unitree_r1")) | API call | Invokes asyncio.run with the resolved arguments. | manager.release('unitree_r1'). Runs in test_the_r1_simulation_can_be_released. | asyncio.run |
| 195 | assert manager.hosted_robot_ids == ("booster_t2",) | Assertion | Checks manager.hosted_robot_ids == ('booster_t2',). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 196 | assert services.registry.adapter("unitree_r1").mock_active is False | Assertion | Checks services.registry.adapter('unitree_r1').mock_active is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 | # ---- the simulation itself ------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | def test_joint_mapping_falls_back_to_26_generic_joints(tmp_path): | Function definition | Binds test_joint_mapping_falls_back_to_26_generic_joints with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_joint_mapping_falls_back_to_26_generic_joints |
| 203 | joints = load_joint_mapping(tmp_path) | Assignment / annotation | Updates joints from load_joint_mapping(tmp_path). | Evaluated in test_joint_mapping_falls_back_to_26_generic_joints; state changes may affect later calls. | joints |
| 204 | assert len(joints) == 26 and joints[0]["name"] == "joint_00" | Assertion | Checks len(joints) == 26 and joints[0]['name'] == 'joint_00'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 205 | (tmp_path / "config").mkdir() | Function or method call | Applies (tmp_path / 'config').mkdir to the configured arguments. | Runs when test_joint_mapping_falls_back_to_26_generic_joints reaches the expression. | (tmp_path / 'config').mkdir |
| 206 | (tmp_path / "config" / "r1_joint_mapping.json").write_text('[{"logical_index": 0, "idl_index": 3, "name": "Hip"}]') | Function or method call | Applies (tmp_path / 'config' / 'r1_joint_mapping.json').write_text to '[{"logical_index": 0, "idl_index": 3, "name": "Hip"}]'. | Runs when test_joint_mapping_falls_back_to_26_generic_joints reaches the expression. | (tmp_path / 'config' / 'r1_joint_mapping.json').write_text |
| 207 | assert load_joint_mapping(tmp_path) == [{"logical_index": 0, "idl_index": 3, "name": "Hip"}] | Assertion | Checks load_joint_mapping(tmp_path) == [{'logical_index': 0, 'idl_index': 3, 'name': 'Hip'}]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 208 | (tmp_path / "config" / "r1_joint_mapping.json").write_text("not json") | Function or method call | Applies (tmp_path / 'config' / 'r1_joint_mapping.json').write_text to 'not json'. | Runs when test_joint_mapping_falls_back_to_26_generic_joints reaches the expression. | (tmp_path / 'config' / 'r1_joint_mapping.json').write_text |
| 209 | assert len(load_joint_mapping(tmp_path)) == 26 | Assertion | Checks len(load_joint_mapping(tmp_path)) == 26. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 | def test_simulated_reader_waits_until_started_and_never_arms(): | Function definition | Binds test_simulated_reader_waits_until_started_and_never_arms with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_simulated_reader_waits_until_started_and_never_arms |
| 213 | now = [100.0] | Assignment / annotation | Updates now from [100.0]. | Evaluated in test_simulated_reader_waits_until_started_and_never_arms; state changes may affect later calls. | now |
| 214 | robot = SimulatedR1Robot(load_joint_mapping(Path("/nonexistent")), clock=lambda: now[0]) | Assignment / annotation | Updates robot from SimulatedR1Robot(load_joint_mapping(Path('/nonexistent')), clock=lambda: now[0]). | Evaluated in test_simulated_reader_waits_until_started_and_never_arms; state changes may affect later calls. | robot |
| 215 | assert robot.get_stream_health()["lowstate"]["status"] == "WAITING" | Assertion | Checks robot.get_stream_health()['lowstate']['status'] == 'WAITING'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 216 | assert robot.get_joint_states() == [] and robot.get_imu_state()["available"] is False | Assertion | Checks robot.get_joint_states() == [] and robot.get_imu_state()['available'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 217 | robot.start_state_reader() | Function or method call | Applies robot.start_state_reader to the configured arguments. | Runs when test_simulated_reader_waits_until_started_and_never_arms reaches the expression. | robot.start_state_reader |
| 218 | now[0] += 2.0 | Assignment / annotation | Updates now[0] from 2.0. | Evaluated in test_simulated_reader_waits_until_started_and_never_arms; state changes may affect later calls. | now[0] |
| 219 | health = robot.get_stream_health() | Assignment / annotation | Updates health from robot.get_stream_health(). | Evaluated in test_simulated_reader_waits_until_started_and_never_arms; state changes may affect later calls. | health |
| 220 | assert health["lowstate"]["status"] == "OK" and health["lowstate"]["count"] == 1000 | Assertion | Checks health['lowstate']['status'] == 'OK' and health['lowstate']['count'] == 1000. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 221 | assert all(j["available"] for j in robot.get_joint_states()) | Assertion | Checks all((j['available'] for j in robot.get_joint_states())). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 222 | status = robot.get_command_status() | Assignment / annotation | Updates status from robot.get_command_status(). | Evaluated in test_simulated_reader_waits_until_started_and_never_arms; state changes may affect later calls. | status |
| 223 | assert (status["enable_commands"], status["initialized"], status["armed"]) == (False, False, False) | Assertion | Checks (status['enable_commands'], status['initialized'], status['armed']) == (False, False, False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 224 | assert robot.initialize_dds is False | Assertion | Checks robot.initialize_dds is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 | def test_r1_telemetry_path_serves_only_its_robot(dual): | Function definition | Binds test_r1_telemetry_path_serves_only_its_robot with arguments dual . | Defines the callable during module or class initialization; body runs on invocation. | test_r1_telemetry_path_serves_only_its_robot |
| 228 | adapter = dual.app.state.services.registry.adapter("unitree_r1") | Assignment / annotation | Updates adapter from dual.app.state.services.registry.adapter('unitree_r1'). | Evaluated in test_r1_telemetry_path_serves_only_its_robot; state changes may affect later calls. | adapter |
| 229 | assert adapter.paths.telemetry.robot_id == "unitree_r1" | Assertion | Checks adapter.paths.telemetry.robot_id == 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 230 | assert adapter.paths.telemetry.source == DataSource.MOCK | Assertion | Checks adapter.paths.telemetry.source == DataSource.MOCK. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 231 | assert adapter.availability("telemetry").available is True | Assertion | Checks adapter.availability('telemetry').available is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 232 | assert adapter.availability("teleop").available is False | Assertion | Checks adapter.availability('teleop').available is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-ca7c0f7e2297ba"></a>

#### 10.407 Booster_T2/dashboard/backend/tests/test_faces.py

- Package and format — · python · test/development. 205 lines.
- Role Face recognition's known people: the database, enrollment of unknown faces, the /api/faces routes..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/services/faces_service.py](part_041.md#f-b0fda48646630d), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/dashboard/backend/perception_worker/face_db.py](part_044.md#f-c5b25afecdaaf7), [Booster_T2/dashboard/backend/perception_worker/functions.py](part_044.md#f-6a2e0f490b1551).
- Referenced by No incoming static filename match.
- Definitions db L15, test_unknown_people_are_numbered_and_numbers_are_not_reused L22, test_a_numbered_name_taken_by_hand_is_skipped L31, test_rename L36, test_merge_moves_samples_and_seen_counts L53, test_deleting_the_last_sample_deletes_the_person L64, test_version_changes_with_names_and_samples_only L73, test_photo_imports_are_remembered L87, test_an_unknown_face_is_saved_only_after_it_was_seen_clearly_three_times L96, api L123, test_routes L129, test_the_database_is_opened_on_first_use_only L160, test_a_doubtful_match_is_unknown_and_never_becomes_a_sample L168, unit L103, at L182.

**Original source with line numbers**

```python
    1  """Face recognition's known people: the database, enrollment of unknown faces, the /api/faces routes."""
    2  
    3  from __future__ import annotations
    4  
    5  import pytest
    6  
    7  from app.services.faces_service import FacesService
    8  from perception_worker.face_db import FaceDb, FaceDbError
    9  
   10  EMB = b"\x00" * 512
   11  JPEG = b"\xff\xd8\xff\xe0face"
   12  
   13  
   14  @pytest.fixture
   15  def db(tmp_path):
   16      return FaceDb(tmp_path / "faces.db")
   17  
   18  
   19  # ---- database ----------------------------------------------------------------------------------
   20  
   21  
   22  def test_unknown_people_are_numbered_and_numbers_are_not_reused(db):
   23      assert db.add_auto_person([(EMB, JPEG)])[1] == "Person 1"
   24      pid2, name2 = db.add_auto_person([(EMB, JPEG), (EMB, None)])
   25      assert name2 == "Person 2" and db.sample_count(pid2) == 2
   26      db.delete_person(pid2)
   27      assert db.add_auto_person([(EMB, JPEG)])[1] == "Person 3"
   28      assert [p["auto"] for p in db.people()] == [True, True]
   29  
   30  
   31  def test_a_numbered_name_taken_by_hand_is_skipped(db):
   32      db.person_named("Person 1")
   33      assert db.add_auto_person([(EMB, None)])[1] == "Person 2"
   34  
   35  
   36  def test_rename(db):
   37      pid, _ = db.add_auto_person([(EMB, JPEG)])
   38      person = db.rename(pid, "  Alice   Kim ")
   39      assert person["name"] == "Alice Kim" and person["auto"] is False
   40      other, _ = db.add_auto_person([(EMB, JPEG)])
   41      with pytest.raises(FaceDbError) as err:
   42          db.rename(other, "alice kim")
   43      assert err.value.code == "duplicate" and "merge" in str(err.value)
   44      for bad in ("", "   ", "a/b", "x" * 41, "bell\x07"):
   45          with pytest.raises(FaceDbError) as err:
   46              db.rename(other, bad)
   47          assert err.value.code == "invalid"
   48      with pytest.raises(FaceDbError) as err:
   49          db.rename(999, "Bob")
   50      assert err.value.code == "not_found"
   51  
   52  
   53  def test_merge_moves_samples_and_seen_counts(db):
   54      a, _ = db.add_auto_person([(EMB, JPEG)])
   55      b, _ = db.add_auto_person([(EMB, JPEG), (EMB, JPEG)])
   56      db.seen(a, 1000.0)
   57      merged = db.merge(b, a)
   58      assert len(merged["samples"]) == 3 and merged["seen_count"] == 3 and merged["last_seen"] >= 1000.0
   59      assert [p["id"] for p in db.people()] == [a]
   60      with pytest.raises(FaceDbError):
   61          db.merge(a, a)
   62  
   63  
   64  def test_deleting_the_last_sample_deletes_the_person(db):
   65      pid, _ = db.add_auto_person([(EMB, JPEG), (EMB, JPEG)])
   66      first, second = (s["id"] for s in db.person(pid)["samples"])
   67      assert db.delete_sample(first) == pid
   68      assert db.delete_sample(second) is None and db.count() == 0
   69      with pytest.raises(FaceDbError):
   70          db.delete_sample(second)
   71  
   72  
   73  def test_version_changes_with_names_and_samples_only(db):
   74      v = db.version()
   75      pid, _ = db.add_auto_person([(EMB, JPEG)])
   76      assert db.version() > v
   77      v = db.version()
   78      db.seen(pid)
   79      assert db.version() == v
   80      db.add_sample(pid, EMB, JPEG)
   81      db.rename(pid, "Bob")
   82      db.set_auto_save(False)
   83      assert db.version() == v + 3 and db.auto_save() is False
   84      assert [(p, n) for p, n, _ in db.gallery()] == [(pid, "Bob"), (pid, "Bob")]
   85  
   86  
   87  def test_photo_imports_are_remembered(db):
   88      assert not db.imported("John/a.jpg:1")
   89      db.mark_imported("John/a.jpg:1")
   90      assert db.imported("John/a.jpg:1")
   91  
   92  
   93  # ---- enrollment (worker) -----------------------------------------------------------------------
   94  
   95  
   96  def test_an_unknown_face_is_saved_only_after_it_was_seen_clearly_three_times():
   97      np = pytest.importorskip("numpy")
   98      pytest.importorskip("cv2")
   99      from perception_worker.functions import Enroller
  100  
  101      rng = np.random.default_rng(0)
  102  
  103      def unit(v):
  104          return (v / np.linalg.norm(v)).astype(np.float32)
  105  
  106      alice, bob = unit(rng.normal(size=128)), unit(rng.normal(size=128))
  107      e = Enroller()
  108      assert e.observe(alice, b"1", 0.0) is None
  109      assert e.observe(bob, b"x", 0.1) is None  # someone else: a separate candidate
  110      assert e.observe(unit(alice + 0.1 * rng.normal(size=128)), b"2", 0.2) is None
  111      confirmed = e.observe(alice, b"3", 0.3)
  112      assert confirmed is not None and [t for _, t in confirmed] == [b"1", b"2", b"3"]
  113      assert [len(c["samples"]) for c in e.candidates] == [1]  # bob still pending
  114      # Seen too rarely: the candidate expires before it is confirmed.
  115      assert e.observe(bob, b"y", 10.0) is None and e.observe(bob, b"z", 20.0) is None
  116      assert len(e.candidates) == 1 and len(e.candidates[0]["samples"]) == 1
  117  
  118  
  119  # ---- API ---------------------------------------------------------------------------------------
  120  
  121  
  122  @pytest.fixture
  123  def api(mock_client, tmp_path):
  124      services = mock_client.app.state.services
  125      services.faces = FacesService(str(tmp_path / "faces.db"), str(tmp_path / "faces"), services.logs)
  126      return mock_client, services.faces.db, services.logs
  127  
  128  
  129  def test_routes(api):
  130      client, db, logs = api
  131      body = client.get("/api/faces").json()
  132      assert body["people"] == [] and body["auto_save"] is True and body["database"].endswith("faces.db")
  133      p1, _ = db.add_auto_person([(EMB, JPEG)])
  134      p2, _ = db.add_auto_person([(EMB, JPEG), (EMB, JPEG)])
  135      people = client.get("/api/faces").json()["people"]
  136      assert {p["name"] for p in people} == {"Person 1", "Person 2"} and all(p["auto"] for p in people)
  137      sample = people[0]["samples"][0]
  138      image = client.get(sample["url"])
  139      assert image.status_code == 200 and image.content == JPEG and image.headers["content-type"] == "image/jpeg"
  140  
  141      r = client.patch(f"/api/faces/people/{p1}", json={"name": "Alice"})
  142      assert r.status_code == 200 and r.json()["name"] == "Alice" and r.json()["auto"] is False
  143      r = client.patch(f"/api/faces/people/{p2}", json={"name": "ALICE"})
  144      assert r.status_code == 422 and "merge" in r.json()["detail"]["message"]
  145      assert client.patch("/api/faces/people/999", json={"name": "Bob"}).status_code == 404
  146  
  147      merged = client.post(f"/api/faces/people/{p2}/merge", json={"into": p1}).json()
  148      assert merged["name"] == "Alice" and len(merged["samples"]) == 3
  149      body = client.delete(f"/api/faces/samples/{merged['samples'][0]['id']}").json()
  150      assert body["total_samples"] == 2
  151      assert client.put("/api/faces/settings", json={"auto_save": False}).json()["auto_save"] is False
  152      assert client.delete(f"/api/faces/people/{p1}").json()["people"] == []
  153      assert client.get(sample["url"]).status_code == 404
  154      messages = [e.message for e in logs.query(category="perception")]
  155      assert "Face recognition: Person 1 renamed to Alice" in messages
  156      assert "Face recognition: Person 2 merged into Alice" in messages
  157      assert "Face recognition: Alice deleted" in messages
  158  
  159  
  160  def test_the_database_is_opened_on_first_use_only(tmp_path):
  161      from app.services.log_service import LogService
  162  
  163      service = FacesService(str(tmp_path / "sub" / "faces.db"), str(tmp_path), LogService(10))
  164      assert not (tmp_path / "sub").exists()
  165      assert service.count() == 0 and (tmp_path / "sub" / "faces.db").exists()
  166  
  167  
  168  def test_a_doubtful_match_is_unknown_and_never_becomes_a_sample(tmp_path):
  169      """Regression (2026-10-07): different people scored 0.39-0.48 and were saved into Person 1."""
  170      np = pytest.importorskip("numpy")
  171      pytest.importorskip("cv2")
  172      from perception_worker import functions
  173      from perception_worker.functions import FACE_MATCH, Enroller, Faces
  174  
  175      rng = np.random.default_rng(1)
  176      base = rng.normal(size=128).astype(np.float32)
  177      base /= np.linalg.norm(base)
  178      noise = rng.normal(size=128).astype(np.float32)
  179      noise -= noise.dot(base) * base
  180      noise /= np.linalg.norm(noise)
  181  
  182      def at(similarity):  # a unit vector with this cosine similarity to `base`
  183          return (similarity * base + np.sqrt(1 - similarity**2) * noise).astype(np.float32)
  184  
  185      db = FaceDb(tmp_path / "faces.db")
  186      pid, _ = db.add_auto_person([(base.tobytes(), JPEG)])
  187      faces = object.__new__(Faces)
  188      faces.db, faces.match, faces.enroller = db, FACE_MATCH, Enroller(same=FACE_MATCH)
  189      faces.version, faces.checked, faces.last_seen, faces.last_added = -1, 0.0, {}, {}
  190      faces._reload(force=True)
  191      face = np.array([10, 10, 100, 100] + [0] * 10 + [0.95], np.float32)
  192      faces._detect = lambda bgr: np.array([face])
  193      embedding = {"value": base}
  194      faces._embed = lambda bgr, f: (embedding["value"], JPEG)
  195      frame = np.zeros((200, 200, 3), np.uint8)
  196  
  197      embedding["value"] = at(0.48)  # someone else who looks alike
  198      out = faces.run(frame)
  199      assert out[0]["name"] is None and out[0]["person_id"] is None and db.sample_count(pid) == 1
  200      embedding["value"] = at(0.75)  # the same person, another angle: recognized, and learned
  201      assert faces.run(frame)[0]["name"] == "Person 1" and db.sample_count(pid) == 2
  202      faces.last_added.clear()
  203      embedding["value"] = at(0.58)  # recognized, but too doubtful to learn from
  204      assert faces.run(frame)[0]["name"] == "Person 1" and db.sample_count(pid) == 2
  205      assert functions.AUGMENT_MIN > FACE_MATCH >= 0.5
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Face recognition's known people: the database, enrollment of unknown faces, the /api/faces routes.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | from app.services.faces_service import FacesService | Python import | from app.services.faces_service import FacesService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from perception_worker.face_db import FaceDb, FaceDbError | Python import | from perception_worker.face_db import FaceDb, FaceDbError | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | EMB = b"\\x00" * 512 | Assignment / annotation | Updates EMB from b'\\x00' * 512. | Evaluated in module / file scope; state changes may affect later calls. | EMB |
| 11 | JPEG = b"\\xff\\xd8\\xff\\xe0face" | Assignment / annotation | Updates JPEG from b'\\xff\\xd8\\xff\\xe0face'. | Evaluated in module / file scope; state changes may affect later calls. | JPEG |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | @pytest.fixture | Statement / continuation | Contributes @pytest.fixture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | def db(tmp_path): | Function definition | Binds db with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | db |
| 16 | return FaceDb(tmp_path / "faces.db") | Return | Exits with FaceDb(tmp_path / 'faces.db'). | Control and any result return to the caller. | Caller |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | # ---- database ---------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | def test_unknown_people_are_numbered_and_numbers_are_not_reused(db): | Function definition | Binds test_unknown_people_are_numbered_and_numbers_are_not_reused with arguments db . | Defines the callable during module or class initialization; body runs on invocation. | test_unknown_people_are_numbered_and_numbers_are_not_reused |
| 23 | assert db.add_auto_person([(EMB, JPEG)])[1] == "Person 1" | Assertion | Checks db.add_auto_person([(EMB, JPEG)])[1] == 'Person 1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 24 | pid2, name2 = db.add_auto_person([(EMB, JPEG), (EMB, None)]) | Assignment / annotation | Updates (pid2, name2) from db.add_auto_person([(EMB, JPEG), (EMB, None)]). | Evaluated in test_unknown_people_are_numbered_and_numbers_are_not_reused; state changes may affect later calls. | (pid2, name2) |
| 25 | assert name2 == "Person 2" and db.sample_count(pid2) == 2 | Assertion | Checks name2 == 'Person 2' and db.sample_count(pid2) == 2. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 26 | db.delete_person(pid2) | Function or method call | Applies db.delete_person to pid2. | Runs when test_unknown_people_are_numbered_and_numbers_are_not_reused reaches the expression. | db.delete_person |
| 27 | assert db.add_auto_person([(EMB, JPEG)])[1] == "Person 3" | Assertion | Checks db.add_auto_person([(EMB, JPEG)])[1] == 'Person 3'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 28 | assert [p["auto"] for p in db.people()] == [True, True] | Assertion | Checks [p['auto'] for p in db.people()] == [True, True]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | def test_a_numbered_name_taken_by_hand_is_skipped(db): | Function definition | Binds test_a_numbered_name_taken_by_hand_is_skipped with arguments db . | Defines the callable during module or class initialization; body runs on invocation. | test_a_numbered_name_taken_by_hand_is_skipped |
| 32 | db.person_named("Person 1") | Function or method call | Applies db.person_named to 'Person 1'. | Runs when test_a_numbered_name_taken_by_hand_is_skipped reaches the expression. | db.person_named |
| 33 | assert db.add_auto_person([(EMB, None)])[1] == "Person 2" | Assertion | Checks db.add_auto_person([(EMB, None)])[1] == 'Person 2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | def test_rename(db): | Function definition | Binds test_rename with arguments db . | Defines the callable during module or class initialization; body runs on invocation. | test_rename |
| 37 | pid, _ = db.add_auto_person([(EMB, JPEG)]) | Assignment / annotation | Updates (pid, _) from db.add_auto_person([(EMB, JPEG)]). | Evaluated in test_rename; state changes may affect later calls. | (pid, _) |
| 38 | person = db.rename(pid, "  Alice   Kim ") | Assignment / annotation | Updates person from db.rename(pid, ' Alice Kim '). | Evaluated in test_rename; state changes may affect later calls. | person |
| 39 | assert person["name"] == "Alice Kim" and person["auto"] is False | Assertion | Checks person['name'] == 'Alice Kim' and person['auto'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 40 | other, _ = db.add_auto_person([(EMB, JPEG)]) | Assignment / annotation | Updates (other, _) from db.add_auto_person([(EMB, JPEG)]). | Evaluated in test_rename; state changes may affect later calls. | (other, _) |
| 41 | with pytest.raises(FaceDbError) as err: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 42 | db.rename(other, "alice kim") | Function or method call | Applies db.rename to other, 'alice kim'. | Runs when test_rename reaches the expression. | db.rename |
| 43 | assert err.value.code == "duplicate" and "merge" in str(err.value) | Assertion | Checks err.value.code == 'duplicate' and 'merge' in str(err.value). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 44 | for bad in ("", "   ", "a/b", "x" * 41, "bell\\x07"): | Iteration | Binds bad for members of ('', ' ', 'a/b', 'x' * 41, 'bell\\x07'). | Repeats the enclosed operations in test_rename. | Loop body |
| 45 | with pytest.raises(FaceDbError) as err: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 46 | db.rename(other, bad) | Function or method call | Applies db.rename to other, bad. | Runs when test_rename reaches the expression. | db.rename |
| 47 | assert err.value.code == "invalid" | Assertion | Checks err.value.code == 'invalid'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 48 | with pytest.raises(FaceDbError) as err: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 49 | db.rename(999, "Bob") | Function or method call | Applies db.rename to 999, 'Bob'. | Runs when test_rename reaches the expression. | db.rename |
| 50 | assert err.value.code == "not_found" | Assertion | Checks err.value.code == 'not_found'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | def test_merge_moves_samples_and_seen_counts(db): | Function definition | Binds test_merge_moves_samples_and_seen_counts with arguments db . | Defines the callable during module or class initialization; body runs on invocation. | test_merge_moves_samples_and_seen_counts |
| 54 | a, _ = db.add_auto_person([(EMB, JPEG)]) | Assignment / annotation | Updates (a, _) from db.add_auto_person([(EMB, JPEG)]). | Evaluated in test_merge_moves_samples_and_seen_counts; state changes may affect later calls. | (a, _) |
| 55 | b, _ = db.add_auto_person([(EMB, JPEG), (EMB, JPEG)]) | Assignment / annotation | Updates (b, _) from db.add_auto_person([(EMB, JPEG), (EMB, JPEG)]). | Evaluated in test_merge_moves_samples_and_seen_counts; state changes may affect later calls. | (b, _) |
| 56 | db.seen(a, 1000.0) | Function or method call | Applies db.seen to a, 1000.0. | Runs when test_merge_moves_samples_and_seen_counts reaches the expression. | db.seen |
| 57 | merged = db.merge(b, a) | Assignment / annotation | Updates merged from db.merge(b, a). | Evaluated in test_merge_moves_samples_and_seen_counts; state changes may affect later calls. | merged |
| 58 | assert len(merged["samples"]) == 3 and merged["seen_count"] == 3 and merged["last_seen"] &gt;= 1000.0 | Assertion | Checks len(merged['samples']) == 3 and merged['seen_count'] == 3 and (merged['last_seen'] &gt;= 1000.0). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 59 | assert [p["id"] for p in db.people()] == [a] | Assertion | Checks [p['id'] for p in db.people()] == [a]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 60 | with pytest.raises(FaceDbError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 61 | db.merge(a, a) | Function or method call | Applies db.merge to a, a. | Runs when test_merge_moves_samples_and_seen_counts reaches the expression. | db.merge |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def test_deleting_the_last_sample_deletes_the_person(db): | Function definition | Binds test_deleting_the_last_sample_deletes_the_person with arguments db . | Defines the callable during module or class initialization; body runs on invocation. | test_deleting_the_last_sample_deletes_the_person |
| 65 | pid, _ = db.add_auto_person([(EMB, JPEG), (EMB, JPEG)]) | Assignment / annotation | Updates (pid, _) from db.add_auto_person([(EMB, JPEG), (EMB, JPEG)]). | Evaluated in test_deleting_the_last_sample_deletes_the_person; state changes may affect later calls. | (pid, _) |
| 66 | first, second = (s["id"] for s in db.person(pid)["samples"]) | Assignment / annotation | Updates (first, second) from (s['id'] for s in db.person(pid)['samples']). | Evaluated in test_deleting_the_last_sample_deletes_the_person; state changes may affect later calls. | (first, second) |
| 67 | assert db.delete_sample(first) == pid | Assertion | Checks db.delete_sample(first) == pid. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 68 | assert db.delete_sample(second) is None and db.count() == 0 | Assertion | Checks db.delete_sample(second) is None and db.count() == 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 69 | with pytest.raises(FaceDbError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 70 | db.delete_sample(second) | Function or method call | Applies db.delete_sample to second. | Runs when test_deleting_the_last_sample_deletes_the_person reaches the expression. | db.delete_sample |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | def test_version_changes_with_names_and_samples_only(db): | Function definition | Binds test_version_changes_with_names_and_samples_only with arguments db . | Defines the callable during module or class initialization; body runs on invocation. | test_version_changes_with_names_and_samples_only |
| 74 | v = db.version() | Assignment / annotation | Updates v from db.version(). | Evaluated in test_version_changes_with_names_and_samples_only; state changes may affect later calls. | v |
| 75 | pid, _ = db.add_auto_person([(EMB, JPEG)]) | Assignment / annotation | Updates (pid, _) from db.add_auto_person([(EMB, JPEG)]). | Evaluated in test_version_changes_with_names_and_samples_only; state changes may affect later calls. | (pid, _) |
| 76 | assert db.version() &gt; v | Assertion | Checks db.version() &gt; v. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 77 | v = db.version() | Assignment / annotation | Updates v from db.version(). | Evaluated in test_version_changes_with_names_and_samples_only; state changes may affect later calls. | v |
| 78 | db.seen(pid) | Function or method call | Applies db.seen to pid. | Runs when test_version_changes_with_names_and_samples_only reaches the expression. | db.seen |
| 79 | assert db.version() == v | Assertion | Checks db.version() == v. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 80 | db.add_sample(pid, EMB, JPEG) | Function or method call | Applies db.add_sample to pid, EMB, JPEG. | Runs when test_version_changes_with_names_and_samples_only reaches the expression. | db.add_sample |
| 81 | db.rename(pid, "Bob") | Function or method call | Applies db.rename to pid, 'Bob'. | Runs when test_version_changes_with_names_and_samples_only reaches the expression. | db.rename |
| 82 | db.set_auto_save(False) | Function or method call | Applies db.set_auto_save to False. | Runs when test_version_changes_with_names_and_samples_only reaches the expression. | db.set_auto_save |
| 83 | assert db.version() == v + 3 and db.auto_save() is False | Assertion | Checks db.version() == v + 3 and db.auto_save() is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 84 | assert [(p, n) for p, n, _ in db.gallery()] == [(pid, "Bob"), (pid, "Bob")] | Assertion | Checks [(p, n) for p, n, _ in db.gallery()] == [(pid, 'Bob'), (pid, 'Bob')]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | def test_photo_imports_are_remembered(db): | Function definition | Binds test_photo_imports_are_remembered with arguments db . | Defines the callable during module or class initialization; body runs on invocation. | test_photo_imports_are_remembered |
| 88 | assert not db.imported("John/a.jpg:1") | Assertion | Checks not db.imported('John/a.jpg:1'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 89 | db.mark_imported("John/a.jpg:1") | Function or method call | Applies db.mark_imported to 'John/a.jpg:1'. | Runs when test_photo_imports_are_remembered reaches the expression. | db.mark_imported |
| 90 | assert db.imported("John/a.jpg:1") | Assertion | Checks db.imported('John/a.jpg:1'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | # ---- enrollment (worker) ----------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | def test_an_unknown_face_is_saved_only_after_it_was_seen_clearly_three_times(): | Function definition | Binds test_an_unknown_face_is_saved_only_after_it_was_seen_clearly_three_times with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_an_unknown_face_is_saved_only_after_it_was_seen_clearly_three_times |
| 97 | np = pytest.importorskip("numpy") | Assignment / annotation | Updates np from pytest.importorskip('numpy'). | Evaluated in test_an_unknown_face_is_saved_only_after_it_was_seen_clearly_three_times; state changes may affect later calls. | np |
| 98 | pytest.importorskip("cv2") | Function or method call | Applies pytest.importorskip to 'cv2'. | Runs when test_an_unknown_face_is_saved_only_after_it_was_seen_clearly_three_times reaches the expression. | pytest.importorskip |
| 99 | from perception_worker.functions import Enroller | Python import | from perception_worker.functions import Enroller | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | rng = np.random.default_rng(0) | Assignment / annotation | Updates rng from np.random.default_rng(0). | Evaluated in test_an_unknown_face_is_saved_only_after_it_was_seen_clearly_three_times; state changes may affect later calls. | rng |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | def unit(v): | Function definition | Binds unit with arguments v . | Defines the callable during module or class initialization; body runs on invocation. | unit |
| 104 | return (v / np.linalg.norm(v)).astype(np.float32) | Return | Exits with (v / np.linalg.norm(v)).astype(np.float32). | Control and any result return to the caller. | Caller |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | alice, bob = unit(rng.normal(size=128)), unit(rng.normal(size=128)) | Assignment / annotation | Updates (alice, bob) from (unit(rng.normal(size=128)), unit(rng.normal(size=128))). | Evaluated in test_an_unknown_face_is_saved_only_after_it_was_seen_clearly_three_times; state changes may affect later calls. | (alice, bob) |
| 107 | e = Enroller() | Assignment / annotation | Updates e from Enroller(). | Evaluated in test_an_unknown_face_is_saved_only_after_it_was_seen_clearly_three_times; state changes may affect later calls. | e |
| 108 | assert e.observe(alice, b"1", 0.0) is None | Assertion | Checks e.observe(alice, b'1', 0.0) is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 109 | assert e.observe(bob, b"x", 0.1) is None  # someone else: a separate candidate | Assertion | Checks e.observe(bob, b'x', 0.1) is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 110 | assert e.observe(unit(alice + 0.1 * rng.normal(size=128)), b"2", 0.2) is None | Assertion | Checks e.observe(unit(alice + 0.1 * rng.normal(size=128)), b'2', 0.2) is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 111 | confirmed = e.observe(alice, b"3", 0.3) | Assignment / annotation | Updates confirmed from e.observe(alice, b'3', 0.3). | Evaluated in test_an_unknown_face_is_saved_only_after_it_was_seen_clearly_three_times; state changes may affect later calls. | confirmed |
| 112 | assert confirmed is not None and [t for _, t in confirmed] == [b"1", b"2", b"3"] | Assertion | Checks confirmed is not None and [t for _, t in confirmed] == [b'1', b'2', b'3']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 113 | assert [len(c["samples"]) for c in e.candidates] == [1]  # bob still pending | Assertion | Checks [len(c['samples']) for c in e.candidates] == [1]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 114 | # Seen too rarely: the candidate expires before it is confirmed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 115 | assert e.observe(bob, b"y", 10.0) is None and e.observe(bob, b"z", 20.0) is None | Assertion | Checks e.observe(bob, b'y', 10.0) is None and e.observe(bob, b'z', 20.0) is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 116 | assert len(e.candidates) == 1 and len(e.candidates[0]["samples"]) == 1 | Assertion | Checks len(e.candidates) == 1 and len(e.candidates[0]['samples']) == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | # ---- API --------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | @pytest.fixture | Statement / continuation | Contributes @pytest.fixture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | def api(mock_client, tmp_path): | Function definition | Binds api with arguments mock_client, tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | api |
| 124 | services = mock_client.app.state.services | Assignment / annotation | Updates services from mock_client.app.state.services. | Evaluated in api; state changes may affect later calls. | services |
| 125 | services.faces = FacesService(str(tmp_path / "faces.db"), str(tmp_path / "faces"), services.logs) | Assignment / annotation | Updates services.faces from FacesService(str(tmp_path / 'faces.db'), str(tmp_path / 'faces'), services.logs). | Evaluated in api; state changes may affect later calls. | services.faces |
| 126 | return mock_client, services.faces.db, services.logs | Return | Exits with (mock_client, services.faces.db, services.logs). | Control and any result return to the caller. | Caller |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | def test_routes(api): | Function definition | Binds test_routes with arguments api . | Defines the callable during module or class initialization; body runs on invocation. | test_routes |
| 130 | client, db, logs = api | Assignment / annotation | Updates (client, db, logs) from api. | Evaluated in test_routes; state changes may affect later calls. | (client, db, logs) |
| 131 | body = client.get("/api/faces").json() | Assignment / annotation | Updates body from client.get('/api/faces').json(). | Evaluated in test_routes; state changes may affect later calls. | body |
| 132 | assert body["people"] == [] and body["auto_save"] is True and body["database"].endswith("faces.db") | Assertion | Checks body['people'] == [] and body['auto_save'] is True and body['database'].endswith('faces.db'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 133 | p1, _ = db.add_auto_person([(EMB, JPEG)]) | Assignment / annotation | Updates (p1, _) from db.add_auto_person([(EMB, JPEG)]). | Evaluated in test_routes; state changes may affect later calls. | (p1, _) |
| 134 | p2, _ = db.add_auto_person([(EMB, JPEG), (EMB, JPEG)]) | Assignment / annotation | Updates (p2, _) from db.add_auto_person([(EMB, JPEG), (EMB, JPEG)]). | Evaluated in test_routes; state changes may affect later calls. | (p2, _) |
| 135 | people = client.get("/api/faces").json()["people"] | Assignment / annotation | Updates people from client.get('/api/faces').json()['people']. | Evaluated in test_routes; state changes may affect later calls. | people |
| 136 | assert {p["name"] for p in people} == {"Person 1", "Person 2"} and all(p["auto"] for p in people) | Assertion | Checks {p['name'] for p in people} == {'Person 1', 'Person 2'} and all((p['auto'] for p in people)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 137 | sample = people[0]["samples"][0] | Assignment / annotation | Updates sample from people[0]['samples'][0]. | Evaluated in test_routes; state changes may affect later calls. | sample |
| 138 | image = client.get(sample["url"]) | Assignment / annotation | Updates image from client.get(sample['url']). | Evaluated in test_routes; state changes may affect later calls. | image |
| 139 | assert image.status_code == 200 and image.content == JPEG and image.headers["content-type"] == "image/jpeg" | Assertion | Checks image.status_code == 200 and image.content == JPEG and (image.headers['content-type'] == 'image/jpeg'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | r = client.patch(f"/api/faces/people/{p1}", json={"name": "Alice"}) | Assignment / annotation | Updates r from client.patch(f'/api/faces/people/{p1}', json={'name': 'Alice'}). | Evaluated in test_routes; state changes may affect later calls. | r |
| 142 | assert r.status_code == 200 and r.json()["name"] == "Alice" and r.json()["auto"] is False | Assertion | Checks r.status_code == 200 and r.json()['name'] == 'Alice' and (r.json()['auto'] is False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 143 | r = client.patch(f"/api/faces/people/{p2}", json={"name": "ALICE"}) | Assignment / annotation | Updates r from client.patch(f'/api/faces/people/{p2}', json={'name': 'ALICE'}). | Evaluated in test_routes; state changes may affect later calls. | r |
| 144 | assert r.status_code == 422 and "merge" in r.json()["detail"]["message"] | Assertion | Checks r.status_code == 422 and 'merge' in r.json()['detail']['message']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 145 | assert client.patch("/api/faces/people/999", json={"name": "Bob"}).status_code == 404 | Assertion | Checks client.patch('/api/faces/people/999', json={'name': 'Bob'}).status_code == 404. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | merged = client.post(f"/api/faces/people/{p2}/merge", json={"into": p1}).json() | Assignment / annotation | Updates merged from client.post(f'/api/faces/people/{p2}/merge', json={'into': p1}).json(). | Evaluated in test_routes; state changes may affect later calls. | merged |
| 148 | assert merged["name"] == "Alice" and len(merged["samples"]) == 3 | Assertion | Checks merged['name'] == 'Alice' and len(merged['samples']) == 3. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 149 | body = client.delete(f"/api/faces/samples/{merged['samples'][0]['id']}").json() | Assignment / annotation | Updates body from client.delete(f'/api/faces/samples/{merged['samples'][0]['id']}').json(). | Evaluated in test_routes; state changes may affect later calls. | body |
| 150 | assert body["total_samples"] == 2 | Assertion | Checks body['total_samples'] == 2. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 151 | assert client.put("/api/faces/settings", json={"auto_save": False}).json()["auto_save"] is False | Assertion | Checks client.put('/api/faces/settings', json={'auto_save': False}).json()['auto_save'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 152 | assert client.delete(f"/api/faces/people/{p1}").json()["people"] == [] | Assertion | Checks client.delete(f'/api/faces/people/{p1}').json()['people'] == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 153 | assert client.get(sample["url"]).status_code == 404 | Assertion | Checks client.get(sample['url']).status_code == 404. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 154 | messages = [e.message for e in logs.query(category="perception")] | Assignment / annotation | Updates messages from [e.message for e in logs.query(category='perception')]. | Evaluated in test_routes; state changes may affect later calls. | messages |
| 155 | assert "Face recognition: Person 1 renamed to Alice" in messages | Assertion | Checks 'Face recognition: Person 1 renamed to Alice' in messages. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 156 | assert "Face recognition: Person 2 merged into Alice" in messages | Assertion | Checks 'Face recognition: Person 2 merged into Alice' in messages. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 157 | assert "Face recognition: Alice deleted" in messages | Assertion | Checks 'Face recognition: Alice deleted' in messages. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | def test_the_database_is_opened_on_first_use_only(tmp_path): | Function definition | Binds test_the_database_is_opened_on_first_use_only with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_the_database_is_opened_on_first_use_only |
| 161 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | service = FacesService(str(tmp_path / "sub" / "faces.db"), str(tmp_path), LogService(10)) | Assignment / annotation | Updates service from FacesService(str(tmp_path / 'sub' / 'faces.db'), str(tmp_path), LogService(10)). | Evaluated in test_the_database_is_opened_on_first_use_only; state changes may affect later calls. | service |
| 164 | assert not (tmp_path / "sub").exists() | Assertion | Checks not (tmp_path / 'sub').exists(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 165 | assert service.count() == 0 and (tmp_path / "sub" / "faces.db").exists() | Assertion | Checks service.count() == 0 and (tmp_path / 'sub' / 'faces.db').exists(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | def test_a_doubtful_match_is_unknown_and_never_becomes_a_sample(tmp_path): | Function definition | Binds test_a_doubtful_match_is_unknown_and_never_becomes_a_sample with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_a_doubtful_match_is_unknown_and_never_becomes_a_sample |
| 169 | """Regression (2026-10-07): different people scored 0.39-0.48 and were saved into Person 1.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 170 | np = pytest.importorskip("numpy") | Assignment / annotation | Updates np from pytest.importorskip('numpy'). | Evaluated in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample; state changes may affect later calls. | np |
| 171 | pytest.importorskip("cv2") | Function or method call | Applies pytest.importorskip to 'cv2'. | Runs when test_a_doubtful_match_is_unknown_and_never_becomes_a_sample reaches the expression. | pytest.importorskip |
| 172 | from perception_worker import functions | Python import | from perception_worker import functions | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 173 | from perception_worker.functions import FACE_MATCH, Enroller, Faces | Python import | from perception_worker.functions import FACE_MATCH, Enroller, Faces | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | rng = np.random.default_rng(1) | Assignment / annotation | Updates rng from np.random.default_rng(1). | Evaluated in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample; state changes may affect later calls. | rng |
| 176 | base = rng.normal(size=128).astype(np.float32) | Assignment / annotation | Updates base from rng.normal(size=128).astype(np.float32). | Evaluated in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample; state changes may affect later calls. | base |
| 177 | base /= np.linalg.norm(base) | Assignment / annotation | Updates base from np.linalg.norm(base). | Evaluated in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample; state changes may affect later calls. | base |
| 178 | noise = rng.normal(size=128).astype(np.float32) | Assignment / annotation | Updates noise from rng.normal(size=128).astype(np.float32). | Evaluated in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample; state changes may affect later calls. | noise |
| 179 | noise -= noise.dot(base) * base | Assignment / annotation | Updates noise from noise.dot(base) * base. | Evaluated in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample; state changes may affect later calls. | noise |
| 180 | noise /= np.linalg.norm(noise) | Assignment / annotation | Updates noise from np.linalg.norm(noise). | Evaluated in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample; state changes may affect later calls. | noise |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | def at(similarity):  # a unit vector with this cosine similarity to `base` | Function definition | Binds at with arguments similarity . | Defines the callable during module or class initialization; body runs on invocation. | at |
| 183 | return (similarity * base + np.sqrt(1 - similarity**2) * noise).astype(np.float32) | Return | Exits with (similarity * base + np.sqrt(1 - similarity ** 2) * noise).astype(np.float32). | Control and any result return to the caller. | Caller |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | db = FaceDb(tmp_path / "faces.db") | Assignment / annotation | Updates db from FaceDb(tmp_path / 'faces.db'). | Evaluated in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample; state changes may affect later calls. | db |
| 186 | pid, _ = db.add_auto_person([(base.tobytes(), JPEG)]) | Assignment / annotation | Updates (pid, _) from db.add_auto_person([(base.tobytes(), JPEG)]). | Evaluated in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample; state changes may affect later calls. | (pid, _) |
| 187 | faces = object.__new__(Faces) | Assignment / annotation | Updates faces from object.__new__(Faces). | Evaluated in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample; state changes may affect later calls. | faces |
| 188 | faces.db, faces.match, faces.enroller = db, FACE_MATCH, Enroller(same=FACE_MATCH) | Assignment / annotation | Updates (faces.db, faces.match, faces.enroller) from (db, FACE_MATCH, Enroller(same=FACE_MATCH)). | Evaluated in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample; state changes may affect later calls. | (faces.db, faces.match, faces.enroller) |
| 189 | faces.version, faces.checked, faces.last_seen, faces.last_added = -1, 0.0, {}, {} | Assignment / annotation | Updates (faces.version, faces.checked, faces.last_seen, faces.last_added) from (-1, 0.0, {}, {}). | Evaluated in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample; state changes may affect later calls. | (faces.version, faces.checked, faces.last_seen, faces.last_added) |
| 190 | faces._reload(force=True) | Function or method call | Applies faces._reload to the configured arguments. | Runs when test_a_doubtful_match_is_unknown_and_never_becomes_a_sample reaches the expression. | faces._reload |
| 191 | face = np.array([10, 10, 100, 100] + [0] * 10 + [0.95], np.float32) | Assignment / annotation | Updates face from np.array([10, 10, 100, 100] + [0] * 10 + [0.95], np.float32). | Evaluated in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample; state changes may affect later calls. | face |
| 192 | faces._detect = lambda bgr: np.array([face]) | Assignment / annotation | Updates faces._detect from lambda bgr: np.array([face]). | Evaluated in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample; state changes may affect later calls. | faces._detect |
| 193 | embedding = {"value": base} | Assignment / annotation | Updates embedding from {'value': base}. | Evaluated in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample; state changes may affect later calls. | embedding |
| 194 | faces._embed = lambda bgr, f: (embedding["value"], JPEG) | Assignment / annotation | Updates faces._embed from lambda bgr, f: (embedding['value'], JPEG). | Evaluated in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample; state changes may affect later calls. | faces._embed |
| 195 | frame = np.zeros((200, 200, 3), np.uint8) | Assignment / annotation | Updates frame from np.zeros((200, 200, 3), np.uint8). | Evaluated in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample; state changes may affect later calls. | frame |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | embedding["value"] = at(0.48)  # someone else who looks alike | Assignment / annotation | Updates embedding['value'] from at(0.48). | Evaluated in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample; state changes may affect later calls. | embedding['value'] |
| 198 | out = faces.run(frame) | API call | Invokes faces.run with the resolved arguments. | frame. Runs in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample. | faces.run |
| 199 | assert out[0]["name"] is None and out[0]["person_id"] is None and db.sample_count(pid) == 1 | Assertion | Checks out[0]['name'] is None and out[0]['person_id'] is None and (db.sample_count(pid) == 1). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 200 | embedding["value"] = at(0.75)  # the same person, another angle: recognized, and learned | Assignment / annotation | Updates embedding['value'] from at(0.75). | Evaluated in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample; state changes may affect later calls. | embedding['value'] |
| 201 | assert faces.run(frame)[0]["name"] == "Person 1" and db.sample_count(pid) == 2 | API call | Invokes faces.run with the resolved arguments. | frame. Runs in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample. | faces.run |
| 202 | faces.last_added.clear() | Function or method call | Applies faces.last_added.clear to the configured arguments. | Runs when test_a_doubtful_match_is_unknown_and_never_becomes_a_sample reaches the expression. | faces.last_added.clear |
| 203 | embedding["value"] = at(0.58)  # recognized, but too doubtful to learn from | Assignment / annotation | Updates embedding['value'] from at(0.58). | Evaluated in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample; state changes may affect later calls. | embedding['value'] |
| 204 | assert faces.run(frame)[0]["name"] == "Person 1" and db.sample_count(pid) == 2 | API call | Invokes faces.run with the resolved arguments. | frame. Runs in test_a_doubtful_match_is_unknown_and_never_becomes_a_sample. | faces.run |
| 205 | assert functions.AUGMENT_MIN &gt; FACE_MATCH &gt;= 0.5 | Assertion | Checks functions.AUGMENT_MIN &gt; FACE_MATCH &gt;= 0.5. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-90f1d07026abeb"></a>

#### 10.408 Booster_T2/dashboard/backend/tests/test_health_status.py

- Package and format — · python · test/development. 207 lines.
- Role Stage 11: robot-neutral health and status (/api/health, /api/robots/{id}/health)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/test_robot_state.py](part_048.md#f-a81d82669c311d), [Booster_T2/dashboard/backend/tests/test_translator.py](part_049.md#f-668bb12cd965f8), [Booster_T2/dashboard/backend/tests/unitree_contract.py](part_049.md#f-b0fbb1447a4450).
- Referenced by No incoming static filename match.
- Definitions _robot_topics L27, _bridge_topics L33, health L39, codes L43, test_booster_mock_is_connected_healthy_and_says_simulated L50, test_booster_ros_connected_and_fresh_is_healthy L61, test_stale_robot_telemetry_is_stale_not_error L70, test_partial_ros_graph_is_degraded L80, test_offline_is_not_error L88, test_a_link_error_is_error_and_unhealthy L95, test_a_failed_runtime_is_unhealthy_with_a_structured_issue L101, test_unsupported_capabilities_do_not_make_a_robot_unhealthy L115, test_unitree_offline_with_missing_interface L129, test_unitree_health_never_builds_the_runtime L140, test_global_health_keeps_the_legacy_fields L157, test_global_level_is_the_active_robot_not_an_aggregate L165, test_shell_status_follows_the_active_robot L172, test_selector_states_match_the_robot_scoped_health L179, test_no_cross_robot_health_leakage L186, test_active_alias_reads_the_selected_robot L195, test_commands_unavailable_is_reported_for_the_active_robot_only L200, BrokenFeed L102, start L103.

**Original source with line numbers**

```python
    1  """Stage 11: robot-neutral health and status (/api/health, /api/robots/{id}/health).
    2  
    3  Booster states come from real translator output (FakeRosFeed + topic cache,
    4  the same path as ROS mode); nothing here fakes the health derivation itself.
    5  """
    6  
    7  from __future__ import annotations
    8  
    9  import json
   10  
   11  from fastapi.testclient import TestClient
   12  
   13  from app.config.settings import Settings
   14  from app.main import create_app
   15  from app.models.status import Link, LinkState
   16  from app.robots.booster_t2 import BoosterT2Adapter
   17  from app.robots.registry import RobotRegistry
   18  from app.robots.unitree_r1 import UnitreeR1Adapter, UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory
   19  from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry
   20  from tests.test_robot_state import SETTINGS, conv, low_state, put
   21  from tests.test_translator import REAL_BRIDGE, REAL_TELEOP
   22  from tests.unitree_contract import RecordingLoader
   23  
   24  LEGACY_HEALTH_FIELDS = {"status", "version", "mode", "uptime_s", "ros_link"}
   25  
   26  
   27  def _robot_topics(feed, age_s=0.0):
   28      put(feed.cache, SETTINGS.robot_topics.low_state, {**conv.low_state_to_dict(low_state()), "rx_rate_hz": 480.0}, age_s)
   29      put(feed.cache, SETTINGS.robot_topics.robot_states,
   30          {"current_mode": 1, "current_body_control": 2, "current_actions": []}, age_s)
   31  
   32  
   33  def _bridge_topics(feed, age_s=0.0):
   34      """The real bridge and teleop status payloads (test_translator samples)."""
   35      put(feed.cache, SETTINGS.topics.bridge_status, json.loads(REAL_BRIDGE), age_s)
   36      put(feed.cache, SETTINGS.topics.teleop_status, json.loads(REAL_TELEOP), age_s)
   37  
   38  
   39  def health(client, robot_id="booster_t2"):
   40      return client.get(f"/api/robots/{robot_id}/health").json()
   41  
   42  
   43  def codes(snapshot):
   44      return {i["code"] for i in snapshot["issues"]}
   45  
   46  
   47  # ---- Booster --------------------------------------------------------------------------------------
   48  
   49  
   50  def test_booster_mock_is_connected_healthy_and_says_simulated(mock_client):
   51      h = health(mock_client)
   52      assert (h["status"], h["level"]) == ("CONNECTED", "HEALTHY")
   53      assert h["runtime"]["data_source"] == "MOCK" and h["runtime"]["execution_mode"] == "MOCK"
   54      assert h["runtime"]["physical_commands_enabled"] is False
   55      assert "DATA_SIMULATED" in codes(h)
   56      assert [hop["label"] for hop in h["runtime"]["hops"]] == ["Mock feed"]
   57      # Existing Booster subsystem health preserved under extensions.
   58      assert {s["key"] for s in h["extensions"]["subsystems"]} >= {"robot", "ros", "backend", "network", "sensors"}
   59  
   60  
   61  def test_booster_ros_connected_and_fresh_is_healthy(ros_client, ros_feed):
   62      _robot_topics(ros_feed)
   63      _bridge_topics(ros_feed)
   64      h = health(ros_client)
   65      assert (h["status"], h["level"]) == ("CONNECTED", "HEALTHY"), h["issues"]
   66      assert [(x["label"], x["state"]) for x in h["runtime"]["hops"]] == [("ROS 2", "CONNECTED"), ("Robot", "CONNECTED")]
   67      assert h["runtime"]["telemetry"]["stale"] is False and h["runtime"]["transport_initialized"] is True
   68  
   69  
   70  def test_stale_robot_telemetry_is_stale_not_error(ros_client, ros_feed):
   71      _bridge_topics(ros_feed)
   72      _robot_topics(ros_feed, age_s=10.0)
   73      h = health(ros_client)
   74      assert (h["status"], h["level"]) == ("STALE", "DEGRADED")
   75      assert h["runtime"]["telemetry"]["received"] and h["runtime"]["telemetry"]["stale"]
   76      assert h["runtime"]["telemetry"]["age_ms"] >= 10_000  # _ms age from the existing Freshness
   77      assert "TELEMETRY_STALE" in codes(h)
   78  
   79  
   80  def test_partial_ros_graph_is_degraded(ros_client, ros_feed):
   81      _robot_topics(ros_feed)
   82      _bridge_topics(ros_feed)
   83      ros_feed.link = Link(state=LinkState.DEGRADED, detail="teleop node not publishing")
   84      h = health(ros_client)
   85      assert (h["status"], h["level"]) == ("DEGRADED", "DEGRADED")
   86  
   87  
   88  def test_offline_is_not_error(ros_client, ros_feed):
   89      ros_feed.link = Link(state=LinkState.DISCONNECTED, detail="No booster_t2_ros_bridge publishers found")
   90      h = health(ros_client)
   91      assert (h["status"], h["level"]) == ("OFFLINE", "UNKNOWN")
   92      assert not any(i["severity"] in ("ERROR", "CRITICAL") for i in h["issues"])
   93  
   94  
   95  def test_a_link_error_is_error_and_unhealthy(ros_client, ros_feed):
   96      ros_feed.link = Link(state=LinkState.ERROR, detail="rclpy unavailable")
   97      h = health(ros_client)
   98      assert (h["status"], h["level"]) == ("ERROR", "UNHEALTHY")
   99  
  100  
  101  def test_a_failed_runtime_is_unhealthy_with_a_structured_issue():
  102      class BrokenFeed(FakeRosFeed):
  103          async def start(self):
  104              raise OSError("boom at 0x7f")
  105  
  106      app = create_app(Settings(mock_mode=False), feed=BrokenFeed(), run_background=False)
  107      with TestClient(app, **LOCAL) as client:
  108          h = health(client)
  109      assert (h["status"], h["level"]) == ("ERROR", "UNHEALTHY")
  110      issue = next(i for i in h["issues"] if i["code"] == "RUNTIME_FAILED")
  111      assert issue["severity"] == "ERROR" and "0x7f" not in issue["message"] and "Traceback" not in issue["message"]
  112      assert set(issue) == {"code", "severity", "message", "subsystem", "retryable", "timestamp"}
  113  
  114  
  115  def test_unsupported_capabilities_do_not_make_a_robot_unhealthy(mock_client):
  116      h = health(mock_client)
  117      unsupported = {c["key"] for c in h["capabilities"] if c["support"] == "unsupported"}
  118      assert {"perception", "navigation", "audio", "ai"} <= unsupported
  119      assert h["level"] == "HEALTHY"
  120      assert not any(key in i["message"] for i in h["issues"] for key in unsupported)
  121      assert [c["key"] for c in h["capabilities"]] == [
  122          "telemetry", "teleop", "motions", "sensors", "perception", "navigation", "manipulation", "audio", "ai",
  123      ]
  124  
  125  
  126  # ---- Unitree -----------------------------------------------------------------------------------------
  127  
  128  
  129  def test_unitree_offline_with_missing_interface(mock_client):
  130      """Stage 19: Unitree is available (motions); its runtime is not loaded here, so it is offline."""
  131      h = health(mock_client, "unitree_r1")
  132      assert (h["status"], h["level"]) == ("OFFLINE", "UNKNOWN")
  133      assert h["runtime"]["runtime_state"] == "UNAVAILABLE" and h["runtime"]["connection_state"] == "OFFLINE"
  134      assert {"CAPABILITY_INTEGRATION_PENDING", "CAPABILITY_TEST_LATER", "INTERFACE_NOT_CONFIGURED"} <= codes(h)
  135      assert all(i["severity"] == "INFO" for i in h["issues"])  # pending is not a fault
  136      assert h["runtime"]["telemetry"] is None  # no fake telemetry
  137      assert h["extensions"]["physical_state_reception"] == "test_later"
  138  
  139  
  140  def test_unitree_health_never_builds_the_runtime():
  141      loader = RecordingLoader()
  142      config = UnitreeR1RuntimeConfig(network_interface="r1test0", initialize_dds=True)
  143      unitree = UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=config, robot_class_loader=loader))
  144      app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False,
  145                       registry=RobotRegistry([BoosterT2Adapter(), unitree]))
  146      with TestClient(app, **LOCAL) as client:
  147          h = health(client, "unitree_r1")
  148          client.get("/api/health")
  149      assert loader.calls == [] and not unitree.runtime_loaded
  150      assert h["runtime"]["runtime_state"] == "UNLOADED"
  151      assert "INTERFACE_NOT_CONFIGURED" not in codes(h) and {"CAPABILITY_INTEGRATION_PENDING", "RUNTIME_NOT_LOADED"} <= codes(h)
  152  
  153  
  154  # ---- global / shell rule -------------------------------------------------------------------------------
  155  
  156  
  157  def test_global_health_keeps_the_legacy_fields(mock_client):
  158      body = mock_client.get("/api/health").json()
  159      assert LEGACY_HEALTH_FIELDS <= set(body)
  160      assert (body["status"], body["mode"], body["ros_link"]) == ("ok", "MOCK", "MOCK")
  161      assert "robot_id" not in body  # still a global payload
  162      assert body["backend"]["level"] == "HEALTHY"
  163  
  164  
  165  def test_global_level_is_the_active_robot_not_an_aggregate(mock_client):
  166      body = mock_client.get("/api/health").json()
  167      assert body["active_robot_id"] == "booster_t2" and body["runtime_owner_robot_id"] == "booster_t2"
  168      assert body["level"] == "HEALTHY"  # Unitree's UNKNOWN does not drag it down
  169      assert {r["robot_id"]: r["level"] for r in body["robots"]} == {"booster_t2": "HEALTHY", "unitree_r1": "UNKNOWN"}
  170  
  171  
  172  def test_shell_status_follows_the_active_robot(mismatch_client):
  173      body = mismatch_client.get("/api/health").json()
  174      assert body["active_robot_id"] == "unitree_r1" and body["level"] == "UNKNOWN"
  175      active = next(r for r in body["robots"] if r["selected"])
  176      assert active["robot_id"] == "unitree_r1" and active["status"] == "OFFLINE"
  177  
  178  
  179  def test_selector_states_match_the_robot_scoped_health(mock_client):
  180      body = mock_client.get("/api/health").json()
  181      for robot in body["robots"]:
  182          scoped = health(mock_client, robot["robot_id"])
  183          assert (robot["status"], robot["level"], robot["selectable"]) == (scoped["status"], scoped["level"], scoped["selectable"])
  184  
  185  
  186  def test_no_cross_robot_health_leakage(mock_client):
  187      booster, unitree = health(mock_client), health(mock_client, "unitree_r1")
  188      assert booster["robot_id"] == booster["runtime"]["robot_id"] == "booster_t2"
  189      assert unitree["robot_id"] == unitree["runtime"]["robot_id"] == "unitree_r1"
  190      assert "DATA_SIMULATED" not in codes(unitree) and "subsystems" not in unitree["extensions"]
  191      assert not codes(booster) & {"INTEGRATION_PENDING", "INTERFACE_NOT_CONFIGURED", "RUNTIME_NOT_LOADED"}
  192      assert unitree["runtime"]["data_source"] is None and unitree["runtime"]["telemetry"] is None
  193  
  194  
  195  def test_active_alias_reads_the_selected_robot(mismatch_client):
  196      assert health(mismatch_client, "active")["robot_id"] == "unitree_r1"
  197      assert mismatch_client.get("/api/robots/active/runtime").json()["robot_id"] == "unitree_r1"
  198  
  199  
  200  def test_commands_unavailable_is_reported_for_the_active_robot_only():
  201      feed = FakeRosFeed()
  202      app = create_app(Settings(mock_mode=False), feed=feed, run_background=False,
  203                       registry=FixedActiveRegistry("booster_t2"))
  204      client = TestClient(app, **LOCAL)  # lifespan not run: the runtime is LOADED
  205      h = health(client)
  206      assert h["runtime"]["commands_enabled"] is False and "COMMANDS_UNAVAILABLE" in codes(h)
  207      assert json.dumps(h)  # serializable as sent
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 11: robot-neutral health and status (/api/health, /api/robots/{id}/health). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Booster states come from real translator output (FakeRosFeed + topic cache, | Statement / continuation | Contributes Booster states come from real translator output (FakeRosFeed + topic cache, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | the same path as ROS mode); nothing here fakes the health derivation itself. | Statement / continuation | Contributes the same path as ROS mode); nothing here fakes the health derivation itself. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from app.models.status import Link, LinkState | Python import | from app.models.status import Link, LinkState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.robots.unitree_r1 import UnitreeR1Adapter, UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory | Python import | from app.robots.unitree_r1 import UnitreeR1Adapter, UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry | Python import | from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from tests.test_robot_state import SETTINGS, conv, low_state, put | Python import | from tests.test_robot_state import SETTINGS, conv, low_state, put | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from tests.test_translator import REAL_BRIDGE, REAL_TELEOP | Python import | from tests.test_translator import REAL_BRIDGE, REAL_TELEOP | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from tests.unitree_contract import RecordingLoader | Python import | from tests.unitree_contract import RecordingLoader | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | LEGACY_HEALTH_FIELDS = {"status", "version", "mode", "uptime_s", "ros_link"} | Assignment / annotation | Updates LEGACY_HEALTH_FIELDS from {'status', 'version', 'mode', 'uptime_s', 'ros_link'}. | Evaluated in module / file scope; state changes may affect later calls. | LEGACY_HEALTH_FIELDS |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | def _robot_topics(feed, age_s=0.0): | Function definition | Binds _robot_topics with arguments feed, age_s=0.0 . | Defines the callable during module or class initialization; body runs on invocation. | _robot_topics |
| 28 | put(feed.cache, SETTINGS.robot_topics.low_state, {**conv.low_state_to_dict(low_state()), "rx_rate_hz": 480.0}, age_s) | Function or method call | Applies put to feed.cache, SETTINGS.robot_topics.low_state, {**conv.low_state_to_dict(low_state()), 'rx_rate_hz': 480.0}, age_s. | Runs when _robot_topics reaches the expression. | put |
| 29 | put(feed.cache, SETTINGS.robot_topics.robot_states, | Function or method call | Applies put to feed.cache, SETTINGS.robot_topics.robot_states, {'current_mode': 1, 'current_body_control': 2, 'current_actions': []}, age_s. | Runs when _robot_topics reaches the expression. | put |
| 30 | {"current_mode": 1, "current_body_control": 2, "current_actions": []}, age_s) | Statement / continuation | Contributes {"current_mode": 1, "current_body_control": 2, "current_actions": []}, age_s) to the surrounding expression, declaration or configuration. | Interpreted in _robot_topics; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | def _bridge_topics(feed, age_s=0.0): | Function definition | Binds _bridge_topics with arguments feed, age_s=0.0 . | Defines the callable during module or class initialization; body runs on invocation. | _bridge_topics |
| 34 | """The real bridge and teleop status payloads (test_translator samples).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 35 | put(feed.cache, SETTINGS.topics.bridge_status, json.loads(REAL_BRIDGE), age_s) | Function or method call | Applies put to feed.cache, SETTINGS.topics.bridge_status, json.loads(REAL_BRIDGE), age_s. | Runs when _bridge_topics reaches the expression. | put |
| 36 | put(feed.cache, SETTINGS.topics.teleop_status, json.loads(REAL_TELEOP), age_s) | Function or method call | Applies put to feed.cache, SETTINGS.topics.teleop_status, json.loads(REAL_TELEOP), age_s. | Runs when _bridge_topics reaches the expression. | put |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | def health(client, robot_id="booster_t2"): | Function definition | Binds health with arguments client, robot_id='booster_t2' . | Defines the callable during module or class initialization; body runs on invocation. | health |
| 40 | return client.get(f"/api/robots/{robot_id}/health").json() | Return | Exits with client.get(f'/api/robots/{robot_id}/health').json(). | Control and any result return to the caller. | Caller |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | def codes(snapshot): | Function definition | Binds codes with arguments snapshot . | Defines the callable during module or class initialization; body runs on invocation. | codes |
| 44 | return {i["code"] for i in snapshot["issues"]} | Return | Exits with {i['code'] for i in snapshot['issues']}. | Control and any result return to the caller. | Caller |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | # ---- Booster -------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | def test_booster_mock_is_connected_healthy_and_says_simulated(mock_client): | Function definition | Binds test_booster_mock_is_connected_healthy_and_says_simulated with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_mock_is_connected_healthy_and_says_simulated |
| 51 | h = health(mock_client) | Assignment / annotation | Updates h from health(mock_client). | Evaluated in test_booster_mock_is_connected_healthy_and_says_simulated; state changes may affect later calls. | h |
| 52 | assert (h["status"], h["level"]) == ("CONNECTED", "HEALTHY") | Assertion | Checks (h['status'], h['level']) == ('CONNECTED', 'HEALTHY'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 53 | assert h["runtime"]["data_source"] == "MOCK" and h["runtime"]["execution_mode"] == "MOCK" | Assertion | Checks h['runtime']['data_source'] == 'MOCK' and h['runtime']['execution_mode'] == 'MOCK'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 54 | assert h["runtime"]["physical_commands_enabled"] is False | Assertion | Checks h['runtime']['physical_commands_enabled'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 55 | assert "DATA_SIMULATED" in codes(h) | Assertion | Checks 'DATA_SIMULATED' in codes(h). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 56 | assert [hop["label"] for hop in h["runtime"]["hops"]] == ["Mock feed"] | Assertion | Checks [hop['label'] for hop in h['runtime']['hops']] == ['Mock feed']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 57 | # Existing Booster subsystem health preserved under extensions. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | assert {s["key"] for s in h["extensions"]["subsystems"]} &gt;= {"robot", "ros", "backend", "network", "sensors"} | Assertion | Checks {s['key'] for s in h['extensions']['subsystems']} &gt;= {'robot', 'ros', 'backend', 'network', 'sensors'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | def test_booster_ros_connected_and_fresh_is_healthy(ros_client, ros_feed): | Function definition | Binds test_booster_ros_connected_and_fresh_is_healthy with arguments ros_client, ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_ros_connected_and_fresh_is_healthy |
| 62 | _robot_topics(ros_feed) | Function or method call | Applies _robot_topics to ros_feed. | Runs when test_booster_ros_connected_and_fresh_is_healthy reaches the expression. | _robot_topics |
| 63 | _bridge_topics(ros_feed) | Function or method call | Applies _bridge_topics to ros_feed. | Runs when test_booster_ros_connected_and_fresh_is_healthy reaches the expression. | _bridge_topics |
| 64 | h = health(ros_client) | Assignment / annotation | Updates h from health(ros_client). | Evaluated in test_booster_ros_connected_and_fresh_is_healthy; state changes may affect later calls. | h |
| 65 | assert (h["status"], h["level"]) == ("CONNECTED", "HEALTHY"), h["issues"] | Assertion | Checks (h['status'], h['level']) == ('CONNECTED', 'HEALTHY'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 66 | assert [(x["label"], x["state"]) for x in h["runtime"]["hops"]] == [("ROS 2", "CONNECTED"), ("Robot", "CONNECTED")] | Assertion | Checks [(x['label'], x['state']) for x in h['runtime']['hops']] == [('ROS 2', 'CONNECTED'), ('Robot', 'CONNECTED')]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 67 | assert h["runtime"]["telemetry"]["stale"] is False and h["runtime"]["transport_initialized"] is True | Assertion | Checks h['runtime']['telemetry']['stale'] is False and h['runtime']['transport_initialized'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | def test_stale_robot_telemetry_is_stale_not_error(ros_client, ros_feed): | Function definition | Binds test_stale_robot_telemetry_is_stale_not_error with arguments ros_client, ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_stale_robot_telemetry_is_stale_not_error |
| 71 | _bridge_topics(ros_feed) | Function or method call | Applies _bridge_topics to ros_feed. | Runs when test_stale_robot_telemetry_is_stale_not_error reaches the expression. | _bridge_topics |
| 72 | _robot_topics(ros_feed, age_s=10.0) | Function or method call | Applies _robot_topics to ros_feed. | Runs when test_stale_robot_telemetry_is_stale_not_error reaches the expression. | _robot_topics |
| 73 | h = health(ros_client) | Assignment / annotation | Updates h from health(ros_client). | Evaluated in test_stale_robot_telemetry_is_stale_not_error; state changes may affect later calls. | h |
| 74 | assert (h["status"], h["level"]) == ("STALE", "DEGRADED") | Assertion | Checks (h['status'], h['level']) == ('STALE', 'DEGRADED'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 75 | assert h["runtime"]["telemetry"]["received"] and h["runtime"]["telemetry"]["stale"] | Assertion | Checks h['runtime']['telemetry']['received'] and h['runtime']['telemetry']['stale']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 76 | assert h["runtime"]["telemetry"]["age_ms"] &gt;= 10_000  # _ms age from the existing Freshness | Assertion | Checks h['runtime']['telemetry']['age_ms'] &gt;= 10000. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 77 | assert "TELEMETRY_STALE" in codes(h) | Assertion | Checks 'TELEMETRY_STALE' in codes(h). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | def test_partial_ros_graph_is_degraded(ros_client, ros_feed): | Function definition | Binds test_partial_ros_graph_is_degraded with arguments ros_client, ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_partial_ros_graph_is_degraded |
| 81 | _robot_topics(ros_feed) | Function or method call | Applies _robot_topics to ros_feed. | Runs when test_partial_ros_graph_is_degraded reaches the expression. | _robot_topics |
| 82 | _bridge_topics(ros_feed) | Function or method call | Applies _bridge_topics to ros_feed. | Runs when test_partial_ros_graph_is_degraded reaches the expression. | _bridge_topics |
| 83 | ros_feed.link = Link(state=LinkState.DEGRADED, detail="teleop node not publishing") | Assignment / annotation | Updates ros_feed.link from Link(state=LinkState.DEGRADED, detail='teleop node not publishing'). | Evaluated in test_partial_ros_graph_is_degraded; state changes may affect later calls. | ros_feed.link |
| 84 | h = health(ros_client) | Assignment / annotation | Updates h from health(ros_client). | Evaluated in test_partial_ros_graph_is_degraded; state changes may affect later calls. | h |
| 85 | assert (h["status"], h["level"]) == ("DEGRADED", "DEGRADED") | Assertion | Checks (h['status'], h['level']) == ('DEGRADED', 'DEGRADED'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | def test_offline_is_not_error(ros_client, ros_feed): | Function definition | Binds test_offline_is_not_error with arguments ros_client, ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_offline_is_not_error |
| 89 | ros_feed.link = Link(state=LinkState.DISCONNECTED, detail="No booster_t2_ros_bridge publishers found") | Assignment / annotation | Updates ros_feed.link from Link(state=LinkState.DISCONNECTED, detail='No booster_t2_ros_bridge publishers found'). | Evaluated in test_offline_is_not_error; state changes may affect later calls. | ros_feed.link |
| 90 | h = health(ros_client) | Assignment / annotation | Updates h from health(ros_client). | Evaluated in test_offline_is_not_error; state changes may affect later calls. | h |
| 91 | assert (h["status"], h["level"]) == ("OFFLINE", "UNKNOWN") | Assertion | Checks (h['status'], h['level']) == ('OFFLINE', 'UNKNOWN'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 92 | assert not any(i["severity"] in ("ERROR", "CRITICAL") for i in h["issues"]) | Assertion | Checks not any((i['severity'] in ('ERROR', 'CRITICAL') for i in h['issues'])). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | def test_a_link_error_is_error_and_unhealthy(ros_client, ros_feed): | Function definition | Binds test_a_link_error_is_error_and_unhealthy with arguments ros_client, ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_a_link_error_is_error_and_unhealthy |
| 96 | ros_feed.link = Link(state=LinkState.ERROR, detail="rclpy unavailable") | Assignment / annotation | Updates ros_feed.link from Link(state=LinkState.ERROR, detail='rclpy unavailable'). | Evaluated in test_a_link_error_is_error_and_unhealthy; state changes may affect later calls. | ros_feed.link |
| 97 | h = health(ros_client) | Assignment / annotation | Updates h from health(ros_client). | Evaluated in test_a_link_error_is_error_and_unhealthy; state changes may affect later calls. | h |
| 98 | assert (h["status"], h["level"]) == ("ERROR", "UNHEALTHY") | Assertion | Checks (h['status'], h['level']) == ('ERROR', 'UNHEALTHY'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | def test_a_failed_runtime_is_unhealthy_with_a_structured_issue(): | Function definition | Binds test_a_failed_runtime_is_unhealthy_with_a_structured_issue with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_failed_runtime_is_unhealthy_with_a_structured_issue |
| 102 | class BrokenFeed(FakeRosFeed): | Class definition | Binds BrokenFeed with bases FakeRosFeed. | Class body is evaluated when the definition is reached. | BrokenFeed |
| 103 | async def start(self): | Asynchronous function | Binds start with arguments self . | Body runs when called; await points may yield to the event loop. | start |
| 104 | raise OSError("boom at 0x7f") | Exception | Raises OSError('boom at 0x7f'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | app = create_app(Settings(mock_mode=False), feed=BrokenFeed(), run_background=False) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=False), feed=BrokenFeed(), run_background=False). | Evaluated in test_a_failed_runtime_is_unhealthy_with_a_structured_issue; state changes may affect later calls. | app |
| 107 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 108 | h = health(client) | Assignment / annotation | Updates h from health(client). | Evaluated in test_a_failed_runtime_is_unhealthy_with_a_structured_issue; state changes may affect later calls. | h |
| 109 | assert (h["status"], h["level"]) == ("ERROR", "UNHEALTHY") | Assertion | Checks (h['status'], h['level']) == ('ERROR', 'UNHEALTHY'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 110 | issue = next(i for i in h["issues"] if i["code"] == "RUNTIME_FAILED") | Assignment / annotation | Updates issue from next((i for i in h['issues'] if i['code'] == 'RUNTIME_FAILED')). | Evaluated in test_a_failed_runtime_is_unhealthy_with_a_structured_issue; state changes may affect later calls. | issue |
| 111 | assert issue["severity"] == "ERROR" and "0x7f" not in issue["message"] and "Traceback" not in issue["message"] | Assertion | Checks issue['severity'] == 'ERROR' and '0x7f' not in issue['message'] and ('Traceback' not in issue['message']). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 112 | assert set(issue) == {"code", "severity", "message", "subsystem", "retryable", "timestamp"} | Assertion | Checks set(issue) == {'code', 'severity', 'message', 'subsystem', 'retryable', 'timestamp'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | def test_unsupported_capabilities_do_not_make_a_robot_unhealthy(mock_client): | Function definition | Binds test_unsupported_capabilities_do_not_make_a_robot_unhealthy with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_unsupported_capabilities_do_not_make_a_robot_unhealthy |
| 116 | h = health(mock_client) | Assignment / annotation | Updates h from health(mock_client). | Evaluated in test_unsupported_capabilities_do_not_make_a_robot_unhealthy; state changes may affect later calls. | h |
| 117 | unsupported = {c["key"] for c in h["capabilities"] if c["support"] == "unsupported"} | Assignment / annotation | Updates unsupported from {c['key'] for c in h['capabilities'] if c['support'] == 'unsupported'}. | Evaluated in test_unsupported_capabilities_do_not_make_a_robot_unhealthy; state changes may affect later calls. | unsupported |
| 118 | assert {"perception", "navigation", "audio", "ai"} &lt;= unsupported | Assertion | Checks {'perception', 'navigation', 'audio', 'ai'} &lt;= unsupported. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 119 | assert h["level"] == "HEALTHY" | Assertion | Checks h['level'] == 'HEALTHY'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 120 | assert not any(key in i["message"] for i in h["issues"] for key in unsupported) | Assertion | Checks not any((key in i['message'] for i in h['issues'] for key in unsupported)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 121 | assert [c["key"] for c in h["capabilities"]] == [ | Assertion | Checks [c['key'] for c in h['capabilities']] == ['telemetry', 'teleop', 'motions', 'sensors', 'perception', 'navigation', 'manipulation', 'audio', 'ai']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 122 | "telemetry", "teleop", "motions", "sensors", "perception", "navigation", "manipulation", "audio", "ai", | Statement / continuation | Contributes "telemetry", "teleop", "motions", "sensors", "perception", "navigation", "manipulation", "audio", "ai", to the surrounding expression, declaration or configuration. | Interpreted in test_unsupported_capabilities_do_not_make_a_robot_unhealthy; effects depend on adjacent lines. | Enclosing construct |
| 123 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | # ---- Unitree ----------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | def test_unitree_offline_with_missing_interface(mock_client): | Function definition | Binds test_unitree_offline_with_missing_interface with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_offline_with_missing_interface |
| 130 | """Stage 19: Unitree is available (motions); its runtime is not loaded here, so it is offline.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 131 | h = health(mock_client, "unitree_r1") | Assignment / annotation | Updates h from health(mock_client, 'unitree_r1'). | Evaluated in test_unitree_offline_with_missing_interface; state changes may affect later calls. | h |
| 132 | assert (h["status"], h["level"]) == ("OFFLINE", "UNKNOWN") | Assertion | Checks (h['status'], h['level']) == ('OFFLINE', 'UNKNOWN'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 133 | assert h["runtime"]["runtime_state"] == "UNAVAILABLE" and h["runtime"]["connection_state"] == "OFFLINE" | Assertion | Checks h['runtime']['runtime_state'] == 'UNAVAILABLE' and h['runtime']['connection_state'] == 'OFFLINE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 134 | assert {"CAPABILITY_INTEGRATION_PENDING", "CAPABILITY_TEST_LATER", "INTERFACE_NOT_CONFIGURED"} &lt;= codes(h) | Assertion | Checks {'CAPABILITY_INTEGRATION_PENDING', 'CAPABILITY_TEST_LATER', 'INTERFACE_NOT_CONFIGURED'} &lt;= codes(h). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 135 | assert all(i["severity"] == "INFO" for i in h["issues"])  # pending is not a fault | Assertion | Checks all((i['severity'] == 'INFO' for i in h['issues'])). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 136 | assert h["runtime"]["telemetry"] is None  # no fake telemetry | Assertion | Checks h['runtime']['telemetry'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 137 | assert h["extensions"]["physical_state_reception"] == "test_later" | Assertion | Checks h['extensions']['physical_state_reception'] == 'test_later'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | def test_unitree_health_never_builds_the_runtime(): | Function definition | Binds test_unitree_health_never_builds_the_runtime with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_health_never_builds_the_runtime |
| 141 | loader = RecordingLoader() | Assignment / annotation | Updates loader from RecordingLoader(). | Evaluated in test_unitree_health_never_builds_the_runtime; state changes may affect later calls. | loader |
| 142 | config = UnitreeR1RuntimeConfig(network_interface="r1test0", initialize_dds=True) | Assignment / annotation | Updates config from UnitreeR1RuntimeConfig(network_interface='r1test0', initialize_dds=True). | Evaluated in test_unitree_health_never_builds_the_runtime; state changes may affect later calls. | config |
| 143 | unitree = UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=config, robot_class_loader=loader)) | Assignment / annotation | Updates unitree from UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=config, robot_class_loader=loader)). | Evaluated in test_unitree_health_never_builds_the_runtime; state changes may affect later calls. | unitree |
| 144 | app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False, | Assignment / annotation | Updates app from create_app(Settings(mock_mode=True, mock_scenario='idle'), run_background=False, registry=RobotRegistry([BoosterT2Adapter(), unitree])). | Evaluated in test_unitree_health_never_builds_the_runtime; state changes may affect later calls. | app |
| 145 | registry=RobotRegistry([BoosterT2Adapter(), unitree])) | Function or method call | Applies RobotRegistry to [BoosterT2Adapter(), unitree]. | Runs when test_unitree_health_never_builds_the_runtime reaches the expression. | RobotRegistry |
| 146 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 147 | h = health(client, "unitree_r1") | Assignment / annotation | Updates h from health(client, 'unitree_r1'). | Evaluated in test_unitree_health_never_builds_the_runtime; state changes may affect later calls. | h |
| 148 | client.get("/api/health") | Function or method call | Applies client.get to '/api/health'. | Runs when test_unitree_health_never_builds_the_runtime reaches the expression. | client.get |
| 149 | assert loader.calls == [] and not unitree.runtime_loaded | Assertion | Checks loader.calls == [] and (not unitree.runtime_loaded). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 150 | assert h["runtime"]["runtime_state"] == "UNLOADED" | Assertion | Checks h['runtime']['runtime_state'] == 'UNLOADED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 151 | assert "INTERFACE_NOT_CONFIGURED" not in codes(h) and {"CAPABILITY_INTEGRATION_PENDING", "RUNTIME_NOT_LOADED"} &lt;= codes(h) | Assertion | Checks 'INTERFACE_NOT_CONFIGURED' not in codes(h) and {'CAPABILITY_INTEGRATION_PENDING', 'RUNTIME_NOT_LOADED'} &lt;= codes(h). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | # ---- global / shell rule ------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | def test_global_health_keeps_the_legacy_fields(mock_client): | Function definition | Binds test_global_health_keeps_the_legacy_fields with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_global_health_keeps_the_legacy_fields |
| 158 | body = mock_client.get("/api/health").json() | Assignment / annotation | Updates body from mock_client.get('/api/health').json(). | Evaluated in test_global_health_keeps_the_legacy_fields; state changes may affect later calls. | body |
| 159 | assert LEGACY_HEALTH_FIELDS &lt;= set(body) | Assertion | Checks LEGACY_HEALTH_FIELDS &lt;= set(body). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 160 | assert (body["status"], body["mode"], body["ros_link"]) == ("ok", "MOCK", "MOCK") | Assertion | Checks (body['status'], body['mode'], body['ros_link']) == ('ok', 'MOCK', 'MOCK'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 161 | assert "robot_id" not in body  # still a global payload | Assertion | Checks 'robot_id' not in body. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 162 | assert body["backend"]["level"] == "HEALTHY" | Assertion | Checks body['backend']['level'] == 'HEALTHY'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | def test_global_level_is_the_active_robot_not_an_aggregate(mock_client): | Function definition | Binds test_global_level_is_the_active_robot_not_an_aggregate with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_global_level_is_the_active_robot_not_an_aggregate |
| 166 | body = mock_client.get("/api/health").json() | Assignment / annotation | Updates body from mock_client.get('/api/health').json(). | Evaluated in test_global_level_is_the_active_robot_not_an_aggregate; state changes may affect later calls. | body |
| 167 | assert body["active_robot_id"] == "booster_t2" and body["runtime_owner_robot_id"] == "booster_t2" | Assertion | Checks body['active_robot_id'] == 'booster_t2' and body['runtime_owner_robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 168 | assert body["level"] == "HEALTHY"  # Unitree's UNKNOWN does not drag it down | Assertion | Checks body['level'] == 'HEALTHY'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 169 | assert {r["robot_id"]: r["level"] for r in body["robots"]} == {"booster_t2": "HEALTHY", "unitree_r1": "UNKNOWN"} | Assertion | Checks {r['robot_id']: r['level'] for r in body['robots']} == {'booster_t2': 'HEALTHY', 'unitree_r1': 'UNKNOWN'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | def test_shell_status_follows_the_active_robot(mismatch_client): | Function definition | Binds test_shell_status_follows_the_active_robot with arguments mismatch_client . | Defines the callable during module or class initialization; body runs on invocation. | test_shell_status_follows_the_active_robot |
| 173 | body = mismatch_client.get("/api/health").json() | Assignment / annotation | Updates body from mismatch_client.get('/api/health').json(). | Evaluated in test_shell_status_follows_the_active_robot; state changes may affect later calls. | body |
| 174 | assert body["active_robot_id"] == "unitree_r1" and body["level"] == "UNKNOWN" | Assertion | Checks body['active_robot_id'] == 'unitree_r1' and body['level'] == 'UNKNOWN'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 175 | active = next(r for r in body["robots"] if r["selected"]) | Assignment / annotation | Updates active from next((r for r in body['robots'] if r['selected'])). | Evaluated in test_shell_status_follows_the_active_robot; state changes may affect later calls. | active |
| 176 | assert active["robot_id"] == "unitree_r1" and active["status"] == "OFFLINE" | Assertion | Checks active['robot_id'] == 'unitree_r1' and active['status'] == 'OFFLINE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | def test_selector_states_match_the_robot_scoped_health(mock_client): | Function definition | Binds test_selector_states_match_the_robot_scoped_health with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_selector_states_match_the_robot_scoped_health |
| 180 | body = mock_client.get("/api/health").json() | Assignment / annotation | Updates body from mock_client.get('/api/health').json(). | Evaluated in test_selector_states_match_the_robot_scoped_health; state changes may affect later calls. | body |
| 181 | for robot in body["robots"]: | Iteration | Binds robot for members of body['robots']. | Repeats the enclosed operations in test_selector_states_match_the_robot_scoped_health. | Loop body |
| 182 | scoped = health(mock_client, robot["robot_id"]) | Assignment / annotation | Updates scoped from health(mock_client, robot['robot_id']). | Evaluated in test_selector_states_match_the_robot_scoped_health; state changes may affect later calls. | scoped |
| 183 | assert (robot["status"], robot["level"], robot["selectable"]) == (scoped["status"], scoped["level"], scoped["selectable"]) | Assertion | Checks (robot['status'], robot['level'], robot['selectable']) == (scoped['status'], scoped['level'], scoped['selectable']). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | def test_no_cross_robot_health_leakage(mock_client): | Function definition | Binds test_no_cross_robot_health_leakage with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_no_cross_robot_health_leakage |
| 187 | booster, unitree = health(mock_client), health(mock_client, "unitree_r1") | Assignment / annotation | Updates (booster, unitree) from (health(mock_client), health(mock_client, 'unitree_r1')). | Evaluated in test_no_cross_robot_health_leakage; state changes may affect later calls. | (booster, unitree) |
| 188 | assert booster["robot_id"] == booster["runtime"]["robot_id"] == "booster_t2" | Assertion | Checks booster['robot_id'] == booster['runtime']['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 189 | assert unitree["robot_id"] == unitree["runtime"]["robot_id"] == "unitree_r1" | Assertion | Checks unitree['robot_id'] == unitree['runtime']['robot_id'] == 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 190 | assert "DATA_SIMULATED" not in codes(unitree) and "subsystems" not in unitree["extensions"] | Assertion | Checks 'DATA_SIMULATED' not in codes(unitree) and 'subsystems' not in unitree['extensions']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 191 | assert not codes(booster) & {"INTEGRATION_PENDING", "INTERFACE_NOT_CONFIGURED", "RUNTIME_NOT_LOADED"} | Assertion | Checks not codes(booster) & {'INTEGRATION_PENDING', 'INTERFACE_NOT_CONFIGURED', 'RUNTIME_NOT_LOADED'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 192 | assert unitree["runtime"]["data_source"] is None and unitree["runtime"]["telemetry"] is None | Assertion | Checks unitree['runtime']['data_source'] is None and unitree['runtime']['telemetry'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | def test_active_alias_reads_the_selected_robot(mismatch_client): | Function definition | Binds test_active_alias_reads_the_selected_robot with arguments mismatch_client . | Defines the callable during module or class initialization; body runs on invocation. | test_active_alias_reads_the_selected_robot |
| 196 | assert health(mismatch_client, "active")["robot_id"] == "unitree_r1" | Assertion | Checks health(mismatch_client, 'active')['robot_id'] == 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 197 | assert mismatch_client.get("/api/robots/active/runtime").json()["robot_id"] == "unitree_r1" | Assertion | Checks mismatch_client.get('/api/robots/active/runtime').json()['robot_id'] == 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | def test_commands_unavailable_is_reported_for_the_active_robot_only(): | Function definition | Binds test_commands_unavailable_is_reported_for_the_active_robot_only with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_commands_unavailable_is_reported_for_the_active_robot_only |
| 201 | feed = FakeRosFeed() | Assignment / annotation | Updates feed from FakeRosFeed(). | Evaluated in test_commands_unavailable_is_reported_for_the_active_robot_only; state changes may affect later calls. | feed |
| 202 | app = create_app(Settings(mock_mode=False), feed=feed, run_background=False, | Assignment / annotation | Updates app from create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=FixedActiveRegistry('booster_t2')). | Evaluated in test_commands_unavailable_is_reported_for_the_active_robot_only; state changes may affect later calls. | app |
| 203 | registry=FixedActiveRegistry("booster_t2")) | Function or method call | Applies FixedActiveRegistry to 'booster_t2'. | Runs when test_commands_unavailable_is_reported_for_the_active_robot_only reaches the expression. | FixedActiveRegistry |
| 204 | client = TestClient(app, **LOCAL)  # lifespan not run: the runtime is LOADED | Assignment / annotation | Updates client from TestClient(app, **LOCAL). | Evaluated in test_commands_unavailable_is_reported_for_the_active_robot_only; state changes may affect later calls. | client |
| 205 | h = health(client) | Assignment / annotation | Updates h from health(client). | Evaluated in test_commands_unavailable_is_reported_for_the_active_robot_only; state changes may affect later calls. | h |
| 206 | assert h["runtime"]["commands_enabled"] is False and "COMMANDS_UNAVAILABLE" in codes(h) | Assertion | Checks h['runtime']['commands_enabled'] is False and 'COMMANDS_UNAVAILABLE' in codes(h). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 207 | assert json.dumps(h)  # serializable as sent | Assertion | Checks json.dumps(h). | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-3b52bfb50b4310"></a>

#### 10.409 Booster_T2/dashboard/backend/tests/test_identity_contract.py

- Package and format — · python · test/development. 165 lines.
- Role Stage 05.07 contract guards: robot identity and command target isolation..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/services/command_guard.py](part_041.md#f-54565e7aca8f78).
- Referenced by No incoming static filename match.
- Definitions _api_routes L93, test_route_inventory_is_complete L110, test_every_api_route_has_a_declared_robot_scope L118, test_every_robot_command_route_is_guarded L128, _mentions_active L148, test_source_identity_is_never_taken_from_the_active_robot L152.

**Original source with line numbers**

```python
    1  """Stage 05.07 contract guards: robot identity and command target isolation.
    2  
    3  These fail when a new route or payload is added without deciding its robot
    4  scope, so G6 / G23 cannot silently reopen. Stage 06 adds the canonical
    5  ``/api/robots/{robot_id}/...`` routes to the same inventory.
    6  """
    7  
    8  import ast
    9  from pathlib import Path
   10  
   11  from app.config.settings import Settings
   12  from app.main import create_app
   13  from app.services.command_guard import MISMATCH_CODE
   14  
   15  APP_DIR = Path(__file__).resolve().parents[1] / "app"
   16  
   17  # Global routes: about the backend or the registry, not one robot's data.
   18  GLOBAL_ROUTES = {
   19      ("GET", "/api/health"),
   20      ("GET", "/api/logs"),
   21      ("GET", "/api/robots"),
   22      ("GET", "/api/robots/active"),
   23      ("POST", "/api/robots/active/{robot_id}"),  # selection, not a robot command
   24      # Stage 29: replay sessions of every robot (each names its recording robot); import stores data, commands nothing.
   25      ("GET", "/api/replay/sessions"),
   26      ("POST", "/api/replay/import"),
   27      # Stage 31: the configuration schema covers every domain (each robot section names its robot_id).
   28      ("GET", "/api/config/schema"),
   29      ("PATCH", "/api/config/values"),
   30      # Stage 32: configuration persistence (data, never a robot command).
   31      ("GET", "/api/config/export"),
   32      ("POST", "/api/config/import/preview"),
   33      ("POST", "/api/config/import/apply"),
   34      ("POST", "/api/config/rollback"),
   35      # Known people of face recognition: dashboard data, never a robot command.
   36      ("GET", "/api/faces"),
   37      ("PATCH", "/api/faces/people/{person_id}"),
   38      ("POST", "/api/faces/people/{person_id}/merge"),
   39      ("DELETE", "/api/faces/people/{person_id}"),
   40      ("DELETE", "/api/faces/samples/{sample_id}"),
   41      ("PUT", "/api/faces/settings"),
   42      ("GET", "/api/faces/samples/{sample_id}/image"),
   43  }
   44  # Routes whose identity field is not `robot_id`.
   45  IDENTITY_FIELDS = {
   46      # Mixed payload: identity is scoped by `feed_robot_id` (Stage 05.03 decision).
   47      ("GET", "/api/config"): "feed_robot_id",
   48      # A registry descriptor: the robot it describes.
   49      ("GET", "/api/robots/{robot_id}"): "id",
   50  }
   51  # Binary image routes (Teleop cameras): no JSON body, so the robot they are about is named by
   52  # the ``X-Robot-Id`` response header instead (asserted in tests/test_cameras.py).
   53  BINARY_ROUTES = {
   54      ("GET", "/api/robots/{robot_id}/cameras/{key}/frame"),
   55      ("GET", "/api/robots/{robot_id}/cameras/{key}/stream.mjpg"),
   56      ("GET", "/api/robots/{robot_id}/perception/runtime/frames/{which}"),
   57      # Microphone WAV stream (asserted in tests/test_audio.py).
   58      ("GET", "/api/robots/{robot_id}/audio/stream.wav"),
   59      # Occupancy grids of RTAB-Map mapping (asserted in tests/test_mapping_runtime.py).
   60      ("GET", "/api/robots/{robot_id}/navigation/mapping/grid"),
   61      ("GET", "/api/robots/{robot_id}/navigation/maps/{name}/grid"),
   62  }
   63  # Robot commands and the body that passes validation (so the guard is reached).
   64  _TELEOP_BODIES = {
   65      "teleop/cmd-vel": {"vx": 0.0},
   66      "teleop/deadman": {"held": False},
   67      "teleop/execute-request": {"requested": False},
   68      "teleop/stop": None,
   69      "motions/{action_id}/request": {"mode": "dry_run"},
   70  }
   71  COMMAND_BODIES = {
   72      **{f"/api/{suffix}": body for suffix, body in _TELEOP_BODIES.items()},  # legacy aliases
   73      **{f"/api/robots/{{robot_id}}/{suffix}": body for suffix, body in _TELEOP_BODIES.items()},  # canonical
   74  }
   75  # Stage 26: no robot has a navigation path, so these stop at the capability check (501) before the
   76  # guard; with a navigation path they reach the same guard (tests/test_navigation.py).
   77  NAVIGATION_BODIES = {
   78      "/api/robots/{robot_id}/navigation/goal": {"pose": {"frame": "map", "x": 1.0, "y": 0.0}, "mode": "dry_run"},
   79      "/api/robots/{robot_id}/navigation/cancel": None,
   80  }
   81  # Stage 28: proposing / cancelling an AI task dispatches nothing; running it reaches the same guard per step.
   82  AI_TASK_ROUTES = {
   83      "/api/robots/{robot_id}/ai/tasks",
   84      "/api/robots/{robot_id}/ai/tasks/{task_id}/run",
   85      "/api/robots/{robot_id}/ai/tasks/{task_id}/cancel",
   86  }
   87  # Stage 27: a manipulation request goes through the robot's motion path, so it reaches the same guard.
   88  MANIPULATION_BODIES = {
   89      "/api/robots/{robot_id}/manipulation/request": {"action_id": "hand_open_left", "mode": "dry_run"},
   90  }
   91  
   92  
   93  def _api_routes():
   94      """(method, path, response schema) for every /api operation, from OpenAPI."""
   95      app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False)
   96      spec = app.openapi()
   97      components = spec["components"]["schemas"]
   98      for path, ops in spec["paths"].items():
   99          if not path.startswith("/api"):
  100              continue
  101          for method, op in ops.items():
  102              schema = op["responses"].get("200", {}).get("content", {}).get("application/json", {}).get("schema", {})
  103              if schema.get("type") == "array":
  104                  schema = schema["items"]
  105              if "$ref" in schema:
  106                  schema = components[schema["$ref"].split("/")[-1]]
  107              yield method.upper(), path, schema
  108  
  109  
  110  def test_route_inventory_is_complete():
  111      routes = {(m, p) for m, p, _ in _api_routes()}
  112      assert len(routes) >= 29
  113      assert ("GET", "/api/robots/{robot_id}/telemetry") in routes
  114      assert ("POST", "/api/robots/{robot_id}/teleop/stop") in routes
  115      assert ("GET", "/api/status") in routes and ("POST", "/api/teleop/cmd-vel") in routes
  116  
  117  
  118  def test_every_api_route_has_a_declared_robot_scope():
  119      for method, path, schema in _api_routes():
  120          key = (method, path)
  121          if key in GLOBAL_ROUTES or key in BINARY_ROUTES:
  122              continue
  123          field = IDENTITY_FIELDS.get(key, "robot_id")
  124          assert field in schema.get("properties", {}), f"{method} {path}: response lacks {field}"
  125          assert field in schema.get("required", []), f"{method} {path}: {field} must be required"
  126  
  127  
  128  def test_every_robot_command_route_is_guarded(mismatch_client):
  129      action = mismatch_client.get("/api/motions/catalog").json()["actions"][0]["id"]
  130      posts = [p for m, p, _ in _api_routes() if m == "POST" and (m, p) not in GLOBAL_ROUTES]
  131      assert set(posts) == set(COMMAND_BODIES) | set(NAVIGATION_BODIES) | set(MANIPULATION_BODIES) | AI_TASK_ROUTES, "new POST route: classify it and add it here"
  132      for path, body in NAVIGATION_BODIES.items():
  133          url = path.replace("{robot_id}", "booster_t2")
  134          response = mismatch_client.post(url, json=body) if body is not None else mismatch_client.post(url)
  135          assert response.status_code == 501 and response.json()["detail"]["code"] == "CAPABILITY_UNSUPPORTED", path
  136      task = mismatch_client.post("/api/robots/booster_t2/ai/tasks", json={"intent": "wave", "mode": "dry_run"}).json()
  137      assert task["status"] == "VALIDATED"  # not the active robot: proposed, not runnable here
  138      ran = mismatch_client.post(f"/api/robots/booster_t2/ai/tasks/{task['task_id']}/run").json()
  139      assert (ran["status"], ran["reason"]) == ("WAITING", "robot_switched")  # the guard refused the motion step
  140      assert [s["request_id"] for s in ran["steps"]] == [None, None, None]
  141      for path, body in {**COMMAND_BODIES, **MANIPULATION_BODIES}.items():
  142          url = path.replace("{action_id}", action).replace("{robot_id}", "booster_t2")
  143          response = mismatch_client.post(url, json=body) if body is not None else mismatch_client.post(url)
  144          assert response.status_code == 409, path
  145          assert response.json()["detail"]["code"] == MISMATCH_CODE, path
  146  
  147  
  148  def _mentions_active(node: ast.AST) -> bool:
  149      return any(isinstance(n, ast.Attribute) and n.attr in {"active", "active_robot_id"} for n in ast.walk(node))
  150  
  151  
  152  def test_source_identity_is_never_taken_from_the_active_robot():
  153      """No `robot_id=...active...` keyword or `robot_id = ...active...` in app/."""
  154      offenders = []
  155      for path in sorted(APP_DIR.rglob("*.py")):
  156          tree = ast.parse(path.read_text(encoding="utf-8"))
  157          for node in ast.walk(tree):
  158              if isinstance(node, ast.keyword) and node.arg == "robot_id" and _mentions_active(node.value):
  159                  offenders.append(f"{path.name}:{node.value.lineno}")
  160              if isinstance(node, (ast.Assign, ast.AnnAssign)):
  161                  targets = node.targets if isinstance(node, ast.Assign) else [node.target]
  162                  names = {t.attr if isinstance(t, ast.Attribute) else getattr(t, "id", "") for t in targets}
  163                  if names & {"robot_id", "_robot_id"} and node.value is not None and _mentions_active(node.value):
  164                      offenders.append(f"{path.name}:{node.lineno}")
  165      assert offenders == []
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 05.07 contract guards: robot identity and command target isolation. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | These fail when a new route or payload is added without deciding its robot | Statement / continuation | Contributes These fail when a new route or payload is added without deciding its robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | scope, so G6 / G23 cannot silently reopen. Stage 06 adds the canonical | Statement / continuation | Contributes scope, so G6 / G23 cannot silently reopen. Stage 06 adds the canonical to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | ``/api/robots/{robot_id}/...`` routes to the same inventory. | Statement / continuation | Contributes ``/api/robots/{robot_id}/...`` routes to the same inventory. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from app.services.command_guard import MISMATCH_CODE | Python import | from app.services.command_guard import MISMATCH_CODE | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | APP_DIR = Path(__file__).resolve().parents[1] / "app" | Assignment / annotation | Updates APP_DIR from Path(__file__).resolve().parents[1] / 'app'. | Evaluated in module / file scope; state changes may affect later calls. | APP_DIR |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | # Global routes: about the backend or the registry, not one robot's data. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | GLOBAL_ROUTES = { | Assignment / annotation | Updates GLOBAL_ROUTES from {('GET', '/api/health'), ('GET', '/api/logs'), ('GET', '/api/robots'), ('GET', '/api/robots/active'), ('POST', '/api/robots/active/{robot_id}'), ('GET', '/api/…. | Evaluated in module / file scope; state changes may affect later calls. | GLOBAL_ROUTES |
| 19 | ("GET", "/api/health"), | Statement / continuation | Contributes ("GET", "/api/health"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | ("GET", "/api/logs"), | Statement / continuation | Contributes ("GET", "/api/logs"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | ("GET", "/api/robots"), | Statement / continuation | Contributes ("GET", "/api/robots"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | ("GET", "/api/robots/active"), | Statement / continuation | Contributes ("GET", "/api/robots/active"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | ("POST", "/api/robots/active/{robot_id}"),  # selection, not a robot command | Statement / continuation | Contributes ("POST", "/api/robots/active/{robot_id}"), # selection, not a robot command to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | # Stage 29: replay sessions of every robot (each names its recording robot); import stores data, commands nothing. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | ("GET", "/api/replay/sessions"), | Statement / continuation | Contributes ("GET", "/api/replay/sessions"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | ("POST", "/api/replay/import"), | Statement / continuation | Contributes ("POST", "/api/replay/import"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | # Stage 31: the configuration schema covers every domain (each robot section names its robot_id). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 28 | ("GET", "/api/config/schema"), | Statement / continuation | Contributes ("GET", "/api/config/schema"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | ("PATCH", "/api/config/values"), | Statement / continuation | Contributes ("PATCH", "/api/config/values"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | # Stage 32: configuration persistence (data, never a robot command). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | ("GET", "/api/config/export"), | Statement / continuation | Contributes ("GET", "/api/config/export"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | ("POST", "/api/config/import/preview"), | Statement / continuation | Contributes ("POST", "/api/config/import/preview"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | ("POST", "/api/config/import/apply"), | Statement / continuation | Contributes ("POST", "/api/config/import/apply"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | ("POST", "/api/config/rollback"), | Statement / continuation | Contributes ("POST", "/api/config/rollback"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | # Known people of face recognition: dashboard data, never a robot command. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | ("GET", "/api/faces"), | Statement / continuation | Contributes ("GET", "/api/faces"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | ("PATCH", "/api/faces/people/{person_id}"), | Statement / continuation | Contributes ("PATCH", "/api/faces/people/{person_id}"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | ("POST", "/api/faces/people/{person_id}/merge"), | Statement / continuation | Contributes ("POST", "/api/faces/people/{person_id}/merge"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | ("DELETE", "/api/faces/people/{person_id}"), | Statement / continuation | Contributes ("DELETE", "/api/faces/people/{person_id}"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | ("DELETE", "/api/faces/samples/{sample_id}"), | Statement / continuation | Contributes ("DELETE", "/api/faces/samples/{sample_id}"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | ("PUT", "/api/faces/settings"), | Statement / continuation | Contributes ("PUT", "/api/faces/settings"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | ("GET", "/api/faces/samples/{sample_id}/image"), | Statement / continuation | Contributes ("GET", "/api/faces/samples/{sample_id}/image"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | # Routes whose identity field is not `robot_id`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | IDENTITY_FIELDS = { | Assignment / annotation | Updates IDENTITY_FIELDS from {('GET', '/api/config'): 'feed_robot_id', ('GET', '/api/robots/{robot_id}'): 'id'}. | Evaluated in module / file scope; state changes may affect later calls. | IDENTITY_FIELDS |
| 46 | # Mixed payload: identity is scoped by `feed_robot_id` (Stage 05.03 decision). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 47 | ("GET", "/api/config"): "feed_robot_id", | Statement / continuation | Contributes ("GET", "/api/config"): "feed_robot_id", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | # A registry descriptor: the robot it describes. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 49 | ("GET", "/api/robots/{robot_id}"): "id", | Statement / continuation | Contributes ("GET", "/api/robots/{robot_id}"): "id", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | # Binary image routes (Teleop cameras): no JSON body, so the robot they are about is named by | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 52 | # the ``X-Robot-Id`` response header instead (asserted in tests/test_cameras.py). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 53 | BINARY_ROUTES = { | Assignment / annotation | Updates BINARY_ROUTES from {('GET', '/api/robots/{robot_id}/cameras/{key}/frame'), ('GET', '/api/robots/{robot_id}/cameras/{key}/stream.mjpg'), ('GET', '/api/robots/{robot_id}/perception…. | Evaluated in module / file scope; state changes may affect later calls. | BINARY_ROUTES |
| 54 | ("GET", "/api/robots/{robot_id}/cameras/{key}/frame"), | Statement / continuation | Contributes ("GET", "/api/robots/{robot_id}/cameras/{key}/frame"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | ("GET", "/api/robots/{robot_id}/cameras/{key}/stream.mjpg"), | Statement / continuation | Contributes ("GET", "/api/robots/{robot_id}/cameras/{key}/stream.mjpg"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | ("GET", "/api/robots/{robot_id}/perception/runtime/frames/{which}"), | Statement / continuation | Contributes ("GET", "/api/robots/{robot_id}/perception/runtime/frames/{which}"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | # Microphone WAV stream (asserted in tests/test_audio.py). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | ("GET", "/api/robots/{robot_id}/audio/stream.wav"), | Statement / continuation | Contributes ("GET", "/api/robots/{robot_id}/audio/stream.wav"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | # Occupancy grids of RTAB-Map mapping (asserted in tests/test_mapping_runtime.py). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | ("GET", "/api/robots/{robot_id}/navigation/mapping/grid"), | Statement / continuation | Contributes ("GET", "/api/robots/{robot_id}/navigation/mapping/grid"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | ("GET", "/api/robots/{robot_id}/navigation/maps/{name}/grid"), | Statement / continuation | Contributes ("GET", "/api/robots/{robot_id}/navigation/maps/{name}/grid"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | # Robot commands and the body that passes validation (so the guard is reached). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 64 | _TELEOP_BODIES = { | Assignment / annotation | Updates _TELEOP_BODIES from {'teleop/cmd-vel': {'vx': 0.0}, 'teleop/deadman': {'held': False}, 'teleop/execute-request': {'requested': False}, 'teleop/stop': None, 'motions/{action_id}/re…. | Evaluated in module / file scope; state changes may affect later calls. | _TELEOP_BODIES |
| 65 | "teleop/cmd-vel": {"vx": 0.0}, | Statement / continuation | Contributes "teleop/cmd-vel": {"vx": 0.0}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | "teleop/deadman": {"held": False}, | Statement / continuation | Contributes "teleop/deadman": {"held": False}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | "teleop/execute-request": {"requested": False}, | Statement / continuation | Contributes "teleop/execute-request": {"requested": False}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | "teleop/stop": None, | Statement / continuation | Contributes "teleop/stop": None, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | "motions/{action_id}/request": {"mode": "dry_run"}, | Statement / continuation | Contributes "motions/{action_id}/request": {"mode": "dry_run"}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 | COMMAND_BODIES = { | Assignment / annotation | Updates COMMAND_BODIES from {**{f'/api/{suffix}': body for suffix, body in _TELEOP_BODIES.items()}, **{f'/api/robots/{{robot_id}}/{suffix}': body for suffix, body in _TELEOP_BODIES.items(…. | Evaluated in module / file scope; state changes may affect later calls. | COMMAND_BODIES |
| 72 | **{f"/api/{suffix}": body for suffix, body in _TELEOP_BODIES.items()},  # legacy aliases | Function or method call | Applies _TELEOP_BODIES.items to the configured arguments. | Runs when module / file scope reaches the expression. | _TELEOP_BODIES.items |
| 73 | **{f"/api/robots/{{robot_id}}/{suffix}": body for suffix, body in _TELEOP_BODIES.items()},  # canonical | Function or method call | Applies _TELEOP_BODIES.items to the configured arguments. | Runs when module / file scope reaches the expression. | _TELEOP_BODIES.items |
| 74 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | # Stage 26: no robot has a navigation path, so these stop at the capability check (501) before the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | # guard; with a navigation path they reach the same guard (tests/test_navigation.py). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 | NAVIGATION_BODIES = { | Assignment / annotation | Updates NAVIGATION_BODIES from {'/api/robots/{robot_id}/navigation/goal': {'pose': {'frame': 'map', 'x': 1.0, 'y': 0.0}, 'mode': 'dry_run'}, '/api/robots/{robot_id}/navigation/cancel': None}. | Evaluated in module / file scope; state changes may affect later calls. | NAVIGATION_BODIES |
| 78 | "/api/robots/{robot_id}/navigation/goal": {"pose": {"frame": "map", "x": 1.0, "y": 0.0}, "mode": "dry_run"}, | Statement / continuation | Contributes "/api/robots/{robot_id}/navigation/goal": {"pose": {"frame": "map", "x": 1.0, "y": 0.0}, "mode": "dry_run"}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | "/api/robots/{robot_id}/navigation/cancel": None, | Statement / continuation | Contributes "/api/robots/{robot_id}/navigation/cancel": None, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | # Stage 28: proposing / cancelling an AI task dispatches nothing; running it reaches the same guard per step. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 | AI_TASK_ROUTES = { | Assignment / annotation | Updates AI_TASK_ROUTES from {'/api/robots/{robot_id}/ai/tasks', '/api/robots/{robot_id}/ai/tasks/{task_id}/run', '/api/robots/{robot_id}/ai/tasks/{task_id}/cancel'}. | Evaluated in module / file scope; state changes may affect later calls. | AI_TASK_ROUTES |
| 83 | "/api/robots/{robot_id}/ai/tasks", | Statement / continuation | Contributes "/api/robots/{robot_id}/ai/tasks", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | "/api/robots/{robot_id}/ai/tasks/{task_id}/run", | Statement / continuation | Contributes "/api/robots/{robot_id}/ai/tasks/{task_id}/run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | "/api/robots/{robot_id}/ai/tasks/{task_id}/cancel", | Statement / continuation | Contributes "/api/robots/{robot_id}/ai/tasks/{task_id}/cancel", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 | # Stage 27: a manipulation request goes through the robot's motion path, so it reaches the same guard. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 88 | MANIPULATION_BODIES = { | Assignment / annotation | Updates MANIPULATION_BODIES from {'/api/robots/{robot_id}/manipulation/request': {'action_id': 'hand_open_left', 'mode': 'dry_run'}}. | Evaluated in module / file scope; state changes may affect later calls. | MANIPULATION_BODIES |
| 89 | "/api/robots/{robot_id}/manipulation/request": {"action_id": "hand_open_left", "mode": "dry_run"}, | Statement / continuation | Contributes "/api/robots/{robot_id}/manipulation/request": {"action_id": "hand_open_left", "mode": "dry_run"}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | def _api_routes(): | Function definition | Binds _api_routes with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | _api_routes |
| 94 | """(method, path, response schema) for every /api operation, from OpenAPI.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 95 | app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=True, mock_scenario='idle'), run_background=False). | Evaluated in _api_routes; state changes may affect later calls. | app |
| 96 | spec = app.openapi() | Assignment / annotation | Updates spec from app.openapi(). | Evaluated in _api_routes; state changes may affect later calls. | spec |
| 97 | components = spec["components"]["schemas"] | Assignment / annotation | Updates components from spec['components']['schemas']. | Evaluated in _api_routes; state changes may affect later calls. | components |
| 98 | for path, ops in spec["paths"].items(): | Iteration | Binds (path, ops) for members of spec['paths'].items(). | Repeats the enclosed operations in _api_routes. | Loop body |
| 99 | if not path.startswith("/api"): | Conditional | Checks not path.startswith('/api'). | Only the matching branch executes in _api_routes. | Branch body |
| 100 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in _api_routes; effects depend on adjacent lines. | Enclosing construct |
| 101 | for method, op in ops.items(): | Iteration | Binds (method, op) for members of ops.items(). | Repeats the enclosed operations in _api_routes. | Loop body |
| 102 | schema = op["responses"].get("200", {}).get("content", {}).get("application/json", {}).get("schema", {}) | Assignment / annotation | Updates schema from op['responses'].get('200', {}).get('content', {}).get('application/json', {}).get('schema', {}). | Evaluated in _api_routes; state changes may affect later calls. | schema |
| 103 | if schema.get("type") == "array": | Conditional | Checks schema.get('type') == 'array'. | Only the matching branch executes in _api_routes. | Branch body |
| 104 | schema = schema["items"] | Assignment / annotation | Updates schema from schema['items']. | Evaluated in _api_routes; state changes may affect later calls. | schema |
| 105 | if "$ref" in schema: | Conditional | Checks '$ref' in schema. | Only the matching branch executes in _api_routes. | Branch body |
| 106 | schema = components[schema["$ref"].split("/")[-1]] | Assignment / annotation | Updates schema from components[schema['$ref'].split('/')[-1]]. | Evaluated in _api_routes; state changes may affect later calls. | schema |
| 107 | yield method.upper(), path, schema | Function or method call | Applies method.upper to the configured arguments. | Runs when _api_routes reaches the expression. | method.upper |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | def test_route_inventory_is_complete(): | Function definition | Binds test_route_inventory_is_complete with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_route_inventory_is_complete |
| 111 | routes = {(m, p) for m, p, _ in _api_routes()} | Assignment / annotation | Updates routes from {(m, p) for m, p, _ in _api_routes()}. | Evaluated in test_route_inventory_is_complete; state changes may affect later calls. | routes |
| 112 | assert len(routes) &gt;= 29 | Assertion | Checks len(routes) &gt;= 29. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 113 | assert ("GET", "/api/robots/{robot_id}/telemetry") in routes | Assertion | Checks ('GET', '/api/robots/{robot_id}/telemetry') in routes. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 114 | assert ("POST", "/api/robots/{robot_id}/teleop/stop") in routes | Assertion | Checks ('POST', '/api/robots/{robot_id}/teleop/stop') in routes. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 115 | assert ("GET", "/api/status") in routes and ("POST", "/api/teleop/cmd-vel") in routes | Assertion | Checks ('GET', '/api/status') in routes and ('POST', '/api/teleop/cmd-vel') in routes. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | def test_every_api_route_has_a_declared_robot_scope(): | Function definition | Binds test_every_api_route_has_a_declared_robot_scope with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_every_api_route_has_a_declared_robot_scope |
| 119 | for method, path, schema in _api_routes(): | Iteration | Binds (method, path, schema) for members of _api_routes(). | Repeats the enclosed operations in test_every_api_route_has_a_declared_robot_scope. | Loop body |
| 120 | key = (method, path) | Assignment / annotation | Updates key from (method, path). | Evaluated in test_every_api_route_has_a_declared_robot_scope; state changes may affect later calls. | key |
| 121 | if key in GLOBAL_ROUTES or key in BINARY_ROUTES: | Conditional | Checks key in GLOBAL_ROUTES or key in BINARY_ROUTES. | Only the matching branch executes in test_every_api_route_has_a_declared_robot_scope. | Branch body |
| 122 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in test_every_api_route_has_a_declared_robot_scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | field = IDENTITY_FIELDS.get(key, "robot_id") | Assignment / annotation | Updates field from IDENTITY_FIELDS.get(key, 'robot_id'). | Evaluated in test_every_api_route_has_a_declared_robot_scope; state changes may affect later calls. | field |
| 124 | assert field in schema.get("properties", {}), f"{method} {path}: response lacks {field}" | Assertion | Checks field in schema.get('properties', {}). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 125 | assert field in schema.get("required", []), f"{method} {path}: {field} must be required" | Assertion | Checks field in schema.get('required', []). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | def test_every_robot_command_route_is_guarded(mismatch_client): | Function definition | Binds test_every_robot_command_route_is_guarded with arguments mismatch_client . | Defines the callable during module or class initialization; body runs on invocation. | test_every_robot_command_route_is_guarded |
| 129 | action = mismatch_client.get("/api/motions/catalog").json()["actions"][0]["id"] | Assignment / annotation | Updates action from mismatch_client.get('/api/motions/catalog').json()['actions'][0]['id']. | Evaluated in test_every_robot_command_route_is_guarded; state changes may affect later calls. | action |
| 130 | posts = [p for m, p, _ in _api_routes() if m == "POST" and (m, p) not in GLOBAL_ROUTES] | Assignment / annotation | Updates posts from [p for m, p, _ in _api_routes() if m == 'POST' and (m, p) not in GLOBAL_ROUTES]. | Evaluated in test_every_robot_command_route_is_guarded; state changes may affect later calls. | posts |
| 131 | assert set(posts) == set(COMMAND_BODIES) \| set(NAVIGATION_BODIES) \| set(MANIPULATION_BODIES) \| AI_TASK_ROUTES, "new POST route: classify it and add it here" | Assertion | Checks set(posts) == set(COMMAND_BODIES) \| set(NAVIGATION_BODIES) \| set(MANIPULATION_BODIES) \| AI_TASK_ROUTES. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 132 | for path, body in NAVIGATION_BODIES.items(): | Iteration | Binds (path, body) for members of NAVIGATION_BODIES.items(). | Repeats the enclosed operations in test_every_robot_command_route_is_guarded. | Loop body |
| 133 | url = path.replace("{robot_id}", "booster_t2") | Assignment / annotation | Updates url from path.replace('{robot_id}', 'booster_t2'). | Evaluated in test_every_robot_command_route_is_guarded; state changes may affect later calls. | url |
| 134 | response = mismatch_client.post(url, json=body) if body is not None else mismatch_client.post(url) | Assignment / annotation | Updates response from mismatch_client.post(url, json=body) if body is not None else mismatch_client.post(url). | Evaluated in test_every_robot_command_route_is_guarded; state changes may affect later calls. | response |
| 135 | assert response.status_code == 501 and response.json()["detail"]["code"] == "CAPABILITY_UNSUPPORTED", path | Assertion | Checks response.status_code == 501 and response.json()['detail']['code'] == 'CAPABILITY_UNSUPPORTED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 136 | task = mismatch_client.post("/api/robots/booster_t2/ai/tasks", json={"intent": "wave", "mode": "dry_run"}).json() | Assignment / annotation | Updates task from mismatch_client.post('/api/robots/booster_t2/ai/tasks', json={'intent': 'wave', 'mode': 'dry_run'}).json(). | Evaluated in test_every_robot_command_route_is_guarded; state changes may affect later calls. | task |
| 137 | assert task["status"] == "VALIDATED"  # not the active robot: proposed, not runnable here | Assertion | Checks task['status'] == 'VALIDATED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 138 | ran = mismatch_client.post(f"/api/robots/booster_t2/ai/tasks/{task['task_id']}/run").json() | Assignment / annotation | Updates ran from mismatch_client.post(f'/api/robots/booster_t2/ai/tasks/{task['task_id']}/run').json(). | Evaluated in test_every_robot_command_route_is_guarded; state changes may affect later calls. | ran |
| 139 | assert (ran["status"], ran["reason"]) == ("WAITING", "robot_switched")  # the guard refused the motion step | Assertion | Checks (ran['status'], ran['reason']) == ('WAITING', 'robot_switched'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 140 | assert [s["request_id"] for s in ran["steps"]] == [None, None, None] | Assertion | Checks [s['request_id'] for s in ran['steps']] == [None, None, None]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 141 | for path, body in {**COMMAND_BODIES, **MANIPULATION_BODIES}.items(): | Iteration | Binds (path, body) for members of {**COMMAND_BODIES, **MANIPULATION_BODIES}.items(). | Repeats the enclosed operations in test_every_robot_command_route_is_guarded. | Loop body |
| 142 | url = path.replace("{action_id}", action).replace("{robot_id}", "booster_t2") | Assignment / annotation | Updates url from path.replace('{action_id}', action).replace('{robot_id}', 'booster_t2'). | Evaluated in test_every_robot_command_route_is_guarded; state changes may affect later calls. | url |
| 143 | response = mismatch_client.post(url, json=body) if body is not None else mismatch_client.post(url) | Assignment / annotation | Updates response from mismatch_client.post(url, json=body) if body is not None else mismatch_client.post(url). | Evaluated in test_every_robot_command_route_is_guarded; state changes may affect later calls. | response |
| 144 | assert response.status_code == 409, path | Assertion | Checks response.status_code == 409. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 145 | assert response.json()["detail"]["code"] == MISMATCH_CODE, path | Assertion | Checks response.json()['detail']['code'] == MISMATCH_CODE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | def _mentions_active(node: ast.AST) -&gt; bool: | Function definition | Binds _mentions_active with arguments node: ast.AST . | Defines the callable during module or class initialization; body runs on invocation. | _mentions_active |
| 149 | return any(isinstance(n, ast.Attribute) and n.attr in {"active", "active_robot_id"} for n in ast.walk(node)) | Return | Exits with any((isinstance(n, ast.Attribute) and n.attr in {'active', 'active_robot_id'} for n in ast.walk(node))). | Control and any result return to the caller. | Caller |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | def test_source_identity_is_never_taken_from_the_active_robot(): | Function definition | Binds test_source_identity_is_never_taken_from_the_active_robot with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_source_identity_is_never_taken_from_the_active_robot |
| 153 | """No `robot_id=...active...` keyword or `robot_id = ...active...` in app/.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 154 | offenders = [] | Assignment / annotation | Updates offenders from []. | Evaluated in test_source_identity_is_never_taken_from_the_active_robot; state changes may affect later calls. | offenders |
| 155 | for path in sorted(APP_DIR.rglob("*.py")): | Iteration | Binds path for members of sorted(APP_DIR.rglob('*.py')). | Repeats the enclosed operations in test_source_identity_is_never_taken_from_the_active_robot. | Loop body |
| 156 | tree = ast.parse(path.read_text(encoding="utf-8")) | API call | Invokes path.read_text with the resolved arguments. | encoding='utf-8'. Runs in test_source_identity_is_never_taken_from_the_active_robot. | path.read_text |
| 157 | for node in ast.walk(tree): | Iteration | Binds node for members of ast.walk(tree). | Repeats the enclosed operations in test_source_identity_is_never_taken_from_the_active_robot. | Loop body |
| 158 | if isinstance(node, ast.keyword) and node.arg == "robot_id" and _mentions_active(node.value): | Conditional | Checks isinstance(node, ast.keyword) and node.arg == 'robot_id' and _mentions_active(node.value). | Only the matching branch executes in test_source_identity_is_never_taken_from_the_active_robot. | Branch body |
| 159 | offenders.append(f"{path.name}:{node.value.lineno}") | Function or method call | Applies offenders.append to f'{path.name}:{node.value.lineno}'. | Runs when test_source_identity_is_never_taken_from_the_active_robot reaches the expression. | offenders.append |
| 160 | if isinstance(node, (ast.Assign, ast.AnnAssign)): | Conditional | Checks isinstance(node, (ast.Assign, ast.AnnAssign)). | Only the matching branch executes in test_source_identity_is_never_taken_from_the_active_robot. | Branch body |
| 161 | targets = node.targets if isinstance(node, ast.Assign) else [node.target] | Assignment / annotation | Updates targets from node.targets if isinstance(node, ast.Assign) else [node.target]. | Evaluated in test_source_identity_is_never_taken_from_the_active_robot; state changes may affect later calls. | targets |
| 162 | names = {t.attr if isinstance(t, ast.Attribute) else getattr(t, "id", "") for t in targets} | Assignment / annotation | Updates names from {t.attr if isinstance(t, ast.Attribute) else getattr(t, 'id', '') for t in targets}. | Evaluated in test_source_identity_is_never_taken_from_the_active_robot; state changes may affect later calls. | names |
| 163 | if names & {"robot_id", "_robot_id"} and node.value is not None and _mentions_active(node.value): | Conditional | Checks names & {'robot_id', '_robot_id'} and node.value is not None and _mentions_active(node.value). | Only the matching branch executes in test_source_identity_is_never_taken_from_the_active_robot. | Branch body |
| 164 | offenders.append(f"{path.name}:{node.lineno}") | Function or method call | Applies offenders.append to f'{path.name}:{node.lineno}'. | Runs when test_source_identity_is_never_taken_from_the_active_robot reaches the expression. | offenders.append |
| 165 | assert offenders == [] | Assertion | Checks offenders == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-ac3c5e4f36ed79"></a>

#### 10.410 Booster_T2/dashboard/backend/tests/test_local_only.py

- Package and format — · python · test/development. 52 lines.
- Role The dashboard must only be usable from this computer..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/local_only.py](part_036.md#f-1344d4e65034a9), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6).
- Referenced by No incoming static filename match.
- Definitions make_client L12, test_local_browser_allowed L17, test_other_computers_rejected L23, test_dns_rebinding_host_rejected L32, test_cross_origin_preflight_not_allowed L37, test_helpers L46.

**Original source with line numbers**

```python
    1  """The dashboard must only be usable from this computer."""
    2  
    3  import pytest
    4  from fastapi.testclient import TestClient
    5  from starlette.websockets import WebSocketDisconnect
    6  
    7  from app.config.settings import Settings
    8  from app.local_only import host_header_allowed, is_loopback
    9  from app.main import create_app
   10  
   11  
   12  def make_client(**kwargs) -> TestClient:
   13      app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False)
   14      return TestClient(app, **kwargs)
   15  
   16  
   17  def test_local_browser_allowed():
   18      with make_client(base_url="http://localhost:8000", client=("127.0.0.1", 1)) as c:
   19          assert c.get("/api/health").status_code == 200
   20  
   21  
   22  @pytest.mark.parametrize("peer", ["192.168.1.50", "10.0.0.7", "172.29.250.1"])
   23  def test_other_computers_rejected(peer):
   24      with make_client(base_url="http://127.0.0.1:8000", client=(peer, 1)) as c:
   25          assert c.get("/api/health").status_code == 403
   26          assert c.post("/api/teleop/stop").status_code == 403
   27          with pytest.raises(WebSocketDisconnect):
   28              with c.websocket_connect("ws://127.0.0.1:8000/ws/telemetry") as ws:
   29                  ws.receive_json()
   30  
   31  
   32  def test_dns_rebinding_host_rejected():
   33      with make_client(base_url="http://evil.example.com:8000", client=("127.0.0.1", 1)) as c:
   34          assert c.get("/api/status").status_code == 403
   35  
   36  
   37  def test_cross_origin_preflight_not_allowed():
   38      with make_client(base_url="http://127.0.0.1:8000", client=("127.0.0.1", 1)) as c:
   39          r = c.options(
   40              "/api/teleop/cmd-vel",
   41              headers={"Origin": "http://evil.example.com", "Access-Control-Request-Method": "POST"},
   42          )
   43          assert "access-control-allow-origin" not in r.headers
   44  
   45  
   46  def test_helpers():
   47      assert is_loopback("127.0.0.1") and is_loopback("::1") and not is_loopback("192.168.0.2")
   48      assert not is_loopback(None) and not is_loopback("testclient")
   49      for ok in ("localhost:8000", "127.0.0.1", "[::1]:8000", "LOCALHOST"):
   50          assert host_header_allowed(ok)
   51      for bad in ("evil.com", "192.168.0.2:8000", "", None, "localhost.evil.com"):
   52          assert not host_header_allowed(bad)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """The dashboard must only be usable from this computer.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from starlette.websockets import WebSocketDisconnect | Python import | from starlette.websockets import WebSocketDisconnect | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from app.local_only import host_header_allowed, is_loopback | Python import | from app.local_only import host_header_allowed, is_loopback | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | def make_client(**kwargs) -&gt; TestClient: | Function definition | Binds make_client with arguments **kwargs . | Defines the callable during module or class initialization; body runs on invocation. | make_client |
| 13 | app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=True, mock_scenario='idle'), run_background=False). | Evaluated in make_client; state changes may affect later calls. | app |
| 14 | return TestClient(app, **kwargs) | Return | Exits with TestClient(app, **kwargs). | Control and any result return to the caller. | Caller |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | def test_local_browser_allowed(): | Function definition | Binds test_local_browser_allowed with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_local_browser_allowed |
| 18 | with make_client(base_url="http://localhost:8000", client=("127.0.0.1", 1)) as c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 19 | assert c.get("/api/health").status_code == 200 | Assertion | Checks c.get('/api/health').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | @pytest.mark.parametrize("peer", ["192.168.1.50", "10.0.0.7", "172.29.250.1"]) | Function or method call | Applies pytest.mark.parametrize to 'peer', ['192.168.1.50', '10.0.0.7', '172.29.250.1']. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 23 | def test_other_computers_rejected(peer): | Function definition | Binds test_other_computers_rejected with arguments peer . | Defines the callable during module or class initialization; body runs on invocation. | test_other_computers_rejected |
| 24 | with make_client(base_url="http://127.0.0.1:8000", client=(peer, 1)) as c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 25 | assert c.get("/api/health").status_code == 403 | Assertion | Checks c.get('/api/health').status_code == 403. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 26 | assert c.post("/api/teleop/stop").status_code == 403 | Assertion | Checks c.post('/api/teleop/stop').status_code == 403. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 27 | with pytest.raises(WebSocketDisconnect): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 28 | with c.websocket_connect("ws://127.0.0.1:8000/ws/telemetry") as ws: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 29 | ws.receive_json() | Function or method call | Applies ws.receive_json to the configured arguments. | Runs when test_other_computers_rejected reaches the expression. | ws.receive_json |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | def test_dns_rebinding_host_rejected(): | Function definition | Binds test_dns_rebinding_host_rejected with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_dns_rebinding_host_rejected |
| 33 | with make_client(base_url="http://evil.example.com:8000", client=("127.0.0.1", 1)) as c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 34 | assert c.get("/api/status").status_code == 403 | Assertion | Checks c.get('/api/status').status_code == 403. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | def test_cross_origin_preflight_not_allowed(): | Function definition | Binds test_cross_origin_preflight_not_allowed with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_cross_origin_preflight_not_allowed |
| 38 | with make_client(base_url="http://127.0.0.1:8000", client=("127.0.0.1", 1)) as c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 39 | r = c.options( | Assignment / annotation | Updates r from c.options('/api/teleop/cmd-vel', headers={'Origin': 'http://evil.example.com', 'Access-Control-Request-Method': 'POST'}). | Evaluated in test_cross_origin_preflight_not_allowed; state changes may affect later calls. | r |
| 40 | "/api/teleop/cmd-vel", | Statement / continuation | Contributes "/api/teleop/cmd-vel", to the surrounding expression, declaration or configuration. | Interpreted in test_cross_origin_preflight_not_allowed; effects depend on adjacent lines. | Enclosing construct |
| 41 | headers={"Origin": "http://evil.example.com", "Access-Control-Request-Method": "POST"}, | Statement / continuation | Contributes headers={"Origin": "http://evil.example.com", "Access-Control-Request-Method": "POST"}, to the surrounding expression, declaration or configuration. | Interpreted in test_cross_origin_preflight_not_allowed; effects depend on adjacent lines. | Enclosing construct |
| 42 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | assert "access-control-allow-origin" not in r.headers | Assertion | Checks 'access-control-allow-origin' not in r.headers. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | def test_helpers(): | Function definition | Binds test_helpers with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_helpers |
| 47 | assert is_loopback("127.0.0.1") and is_loopback("::1") and not is_loopback("192.168.0.2") | Assertion | Checks is_loopback('127.0.0.1') and is_loopback('::1') and (not is_loopback('192.168.0.2')). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 48 | assert not is_loopback(None) and not is_loopback("testclient") | Assertion | Checks not is_loopback(None) and (not is_loopback('testclient')). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 49 | for ok in ("localhost:8000", "127.0.0.1", "[::1]:8000", "LOCALHOST"): | Iteration | Binds ok for members of ('localhost:8000', '127.0.0.1', '[::1]:8000', 'LOCALHOST'). | Repeats the enclosed operations in test_helpers. | Loop body |
| 50 | assert host_header_allowed(ok) | Assertion | Checks host_header_allowed(ok). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 51 | for bad in ("evil.com", "192.168.0.2:8000", "", None, "localhost.evil.com"): | Iteration | Binds bad for members of ('evil.com', '192.168.0.2:8000', '', None, 'localhost.evil.com'). | Repeats the enclosed operations in test_helpers. | Loop body |
| 52 | assert not host_header_allowed(bad) | Assertion | Checks not host_header_allowed(bad). | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-d25f2cec02585e"></a>

#### 10.411 Booster_T2/dashboard/backend/tests/test_logs.py

- Package and format — · python · test/development. 314 lines.
- Role Stage 30: robot-neutral structured logs and audit: ownership, correlation, redaction, bounded queries..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/models/runtime.py](part_037.md#f-4448b6ac67adf6), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](part_040.md#f-283b9e3d572616), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/dashboard/backend/app/services/redaction.py](part_042.md#f-a1968bc3de98d2), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/replay_fixtures.py](part_044.md#f-d8c4440aa199d2), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575).
- Referenced by No incoming static filename match.
- Definitions World L30, world L56, codes L61, test_legacy_queries_and_entries_still_work L68, test_global_entries_belong_to_no_robot L77, test_ordering_is_by_seq_ascending_even_for_equal_timestamps L86, test_queries_are_bounded_and_validated L104, test_limit_is_enforced_in_the_service_too L108, test_unknown_robot_filter_is_refused L119, test_every_forwarded_teleop_command_is_logged_with_its_robot L126, test_refused_commands_are_logged_with_their_robot L141, test_motion_and_manipulation_requests_are_correlated L149, test_unitree_commands_are_unitree_s L158, test_navigation_refusals_are_logged L167, test_ai_tasks_are_logged_with_task_and_request_ids L173, test_replay_imports_are_logged_with_their_session L183, test_state_transitions_keep_their_severity_offline_is_not_an_error L190, test_nested_secrets_are_redacted_before_storage L202, test_secrets_in_messages_are_redacted L220, test_redaction_keeps_ordinary_text L226, test_backend_exceptions_reach_the_log_without_a_traceback L231, test_script_like_messages_are_stored_as_plain_text L240, test_details_are_bounded L246, _audit_workspace L254, test_unitree_native_audit_is_read_only_normalized_and_builds_nothing L269, test_unitree_native_audit_without_files_is_honest L289, test_robot_log_writers_name_their_robot_explicitly L302, __init__ L31, __enter__ L38, __exit__ L42, log L46, logs L49.

**Original source with line numbers**

```python
    1  """Stage 30: robot-neutral structured logs and audit: ownership, correlation, redaction, bounded queries."""
    2  
    3  from __future__ import annotations
    4  
    5  import ast
    6  import hashlib
    7  import json
    8  import logging
    9  from pathlib import Path
   10  
   11  import pytest
   12  from fastapi.testclient import TestClient
   13  
   14  from app.config.settings import Settings
   15  from app.main import create_app
   16  from app.models.status import Severity
   17  from app.robots.booster_t2 import BoosterT2Adapter
   18  from app.robots.registry import RobotRegistry
   19  from app.robots.unitree_r1 import UnitreeR1Adapter
   20  from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig
   21  from app.services.log_service import LogService
   22  from app.services.redaction import REDACTED, redact, redact_text
   23  from tests import replay_fixtures as fx
   24  from tests.conftest import LOCAL, FakeRosFeed
   25  from tests.test_sensors import SpyFactory
   26  
   27  APP = Path(__file__).resolve().parents[1] / "app"
   28  
   29  
   30  class World:
   31      def __init__(self, tmp: Path, unitree=None, live=True):
   32          self.data = tmp / "data"
   33          self.feed = FakeRosFeed().robot_live() if live else FakeRosFeed()
   34          registry = RobotRegistry([BoosterT2Adapter(replay_root=tmp / "none"), unitree or UnitreeR1Adapter()])
   35          self.app = create_app(Settings(mock_mode=False, data_dir=str(self.data)), feed=self.feed, run_background=False, registry=registry)
   36          self.client = TestClient(self.app, **LOCAL)
   37  
   38      def __enter__(self):
   39          self.client.__enter__()
   40          return self
   41  
   42      def __exit__(self, *exc):
   43          self.client.__exit__(*exc)
   44  
   45      @property
   46      def log(self) -> LogService:
   47          return self.app.state.services.logs
   48  
   49      def logs(self, **params):
   50          r = self.client.get("/api/logs", params=params)
   51          assert r.status_code == 200, r.text
   52          return r.json()
   53  
   54  
   55  @pytest.fixture
   56  def world(tmp_path):
   57      with World(tmp_path) as w:
   58          yield w
   59  
   60  
   61  def codes(entries):
   62      return [(e["robot_id"], e["category"], e["code"]) for e in entries]
   63  
   64  
   65  # ---- model, compatibility, ordering ------------------------------------------------------------------
   66  
   67  
   68  def test_legacy_queries_and_entries_still_work(world):
   69      world.log.add(Severity.WARN, "legacy", "a plain old entry")
   70      entries = world.logs(limit=5, min_severity="WARN", subsystem="legacy", after_seq=0, search="plain")
   71      assert [e["message"] for e in entries] == ["a plain old entry"]
   72      e = entries[0]
   73      assert {"seq", "timestamp", "severity", "subsystem", "message"} <= set(e)
   74      assert (e["robot_id"], e["category"], e["code"], e["source"], e["details"]) == (None, None, None, "dashboard", {})
   75  
   76  
   77  def test_global_entries_belong_to_no_robot(world):
   78      started = [e for e in world.logs() if e["code"] == "backend_started"]
   79      assert started and started[0]["robot_id"] is None and started[0]["category"] == "backend"
   80      assert all(e["robot_id"] is None for e in world.logs(robot_id="global"))
   81      assert world.client.post("/api/robots/active/unitree_r1").status_code == 200
   82      [switch] = [e for e in world.logs(code="active_robot_changed")]
   83      assert switch["robot_id"] is None and switch["details"] == {"from": "booster_t2", "to": "unitree_r1"}  # selection is not a robot's event
   84  
   85  
   86  def test_ordering_is_by_seq_ascending_even_for_equal_timestamps(world, monkeypatch):
   87      import app.services.log_service as ls
   88  
   89      monkeypatch.setattr(ls.time, "time", lambda: 1_790_000_000.0)
   90      for i in range(5):
   91          world.log.add(Severity.INFO, "order", f"m{i}")
   92      entries = world.logs(subsystem="order")
   93      assert [e["message"] for e in entries] == ["m0", "m1", "m2", "m3", "m4"]
   94      assert len({e["timestamp"] for e in entries}) == 1 and [e["seq"] for e in entries] == sorted(e["seq"] for e in entries)
   95      newest = world.logs(subsystem="order", limit=2)
   96      assert [e["message"] for e in newest] == ["m3", "m4"]  # the newest `limit`, still ascending
   97      older = world.logs(subsystem="order", before_seq=newest[0]["seq"], limit=2)
   98      assert [e["message"] for e in older] == ["m1", "m2"]
   99      assert [e["message"] for e in world.logs(subsystem="order", after_seq=newest[0]["seq"])] == ["m4"]
  100  
  101  
  102  @pytest.mark.parametrize("params", [{"limit": 0}, {"limit": 2001}, {"limit": 10**9}, {"after_seq": -1}, {"before_seq": 0},
  103                                      {"request_id": "a b"}, {"category": "everything"}, {"search": "x" * 201}])
  104  def test_queries_are_bounded_and_validated(world, params):
  105      assert world.client.get("/api/logs", params=params).status_code == 422
  106  
  107  
  108  def test_limit_is_enforced_in_the_service_too(world):
  109      for i in range(30):
  110          world.log.add(Severity.INFO, "bulk", f"b{i}")
  111      assert len(world.log.query(limit=10**6, subsystem="bulk")) == 30
  112      assert len(world.log.query(limit=5, subsystem="bulk")) == 5
  113      big = LogService(capacity=5000)
  114      for i in range(4000):
  115          big.add(Severity.INFO, "x", "y")
  116      assert len(big.query(limit=10**9)) == 2000
  117  
  118  
  119  def test_unknown_robot_filter_is_refused(world):
  120      assert world.client.get("/api/logs", params={"robot_id": "spot"}).json()["detail"]["code"] == "ROBOT_NOT_FOUND"
  121  
  122  
  123  # ---- command logging with ownership and correlation ---------------------------------------------------------
  124  
  125  
  126  def test_every_forwarded_teleop_command_is_logged_with_its_robot(world):
  127      c = world.client
  128      c.post("/api/robots/booster_t2/teleop/deadman", json={"held": True, "request_id": "t-1"})
  129      for _ in range(5):  # keep-alives of the same command
  130          c.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.2, "request_id": "t-2"})
  131      c.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.0, "request_id": "t-3"})
  132      c.post("/api/robots/booster_t2/teleop/stop", json={"request_id": "t-4"})
  133      teleop = world.logs(category="teleop", code="command_forwarded")
  134      assert all(e["robot_id"] == "booster_t2" for e in teleop)
  135      assert [(e["details"]["command"], e["request_id"]) for e in teleop] == [
  136          ("deadman", "t-1"), ("cmd_vel", "t-2"), ("cmd_vel", "t-3"), ("stop", "t-4")]
  137      assert teleop[2]["details"]["previous_repeats"] == 4  # 4 identical keep-alives coalesced, none lost
  138      assert len(world.feed.published) >= 9  # each command was really forwarded
  139  
  140  
  141  def test_refused_commands_are_logged_with_their_robot(world):
  142      assert world.client.post("/api/robots/active/unitree_r1").status_code == 200
  143      world.client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.1, "request_id": "r-1"})
  144      world.client.post("/api/robots/booster_t2/motions/wave_hand/request", json={"mode": "dry_run", "request_id": "r-2"})
  145      refused = world.logs(code="command_refused")
  146      assert {(e["robot_id"], e["category"], e["request_id"]) for e in refused} >= {("booster_t2", "teleop", "r-1"), ("booster_t2", "motion", "r-2")}
  147  
  148  
  149  def test_motion_and_manipulation_requests_are_correlated(world):
  150      world.client.post("/api/robots/booster_t2/motions/wave_hand/request", json={"mode": "dry_run", "request_id": "m-1"})
  151      world.client.post("/api/robots/booster_t2/manipulation/request", json={"action_id": "hand_open_left", "mode": "dry_run", "request_id": "h-1"})
  152      assert codes(world.logs(request_id="m-1")) == [("booster_t2", "motion", "motion_validated")]
  153      assert codes(world.logs(request_id="h-1")) == [("booster_t2", "motion", "motion_validated"),
  154                                                     ("booster_t2", "manipulation", "command_forwarded")]
  155      assert world.logs(request_id="h-1")[1]["execution_mode"] == "dry_run"
  156  
  157  
  158  def test_unitree_commands_are_unitree_s(world):
  159      assert world.client.post("/api/robots/active/unitree_r1").status_code == 200
  160      world.client.post("/api/robots/unitree_r1/motions/wave_hand_continuous/request", json={"mode": "dry_run", "request_id": "u-1"})
  161      [entry] = world.logs(request_id="u-1")
  162      assert (entry["robot_id"], entry["category"]) == ("unitree_r1", "motion")
  163      assert all(e["robot_id"] == "booster_t2" for e in world.logs(robot_id="booster_t2"))
  164      assert "u-1" not in json.dumps(world.logs(robot_id="booster_t2"))
  165  
  166  
  167  def test_navigation_refusals_are_logged(world):
  168      world.client.post("/api/robots/booster_t2/navigation/goal", json={"pose": {"frame": "map", "x": 1, "y": 0}, "request_id": "n-1"})
  169      [e] = world.logs(category="navigation")
  170      assert (e["robot_id"], e["code"], e["request_id"], e["severity"]) == ("booster_t2", "command_refused", "n-1", "WARN")
  171  
  172  
  173  def test_ai_tasks_are_logged_with_task_and_request_ids(world):
  174      task = world.client.post("/api/robots/booster_t2/ai/tasks", json={"intent": "wave", "mode": "dry_run"}).json()
  175      world.client.post(f"/api/robots/booster_t2/ai/tasks/{task['task_id']}/run")
  176      by_task = world.logs(task_id=task["task_id"])
  177      assert codes(by_task) == [("booster_t2", "ai", "task_proposed"), ("booster_t2", "ai", "task_run")]
  178      step_request = f"{task['task_id']}-s2"
  179      assert by_task[1]["details"]["dispatched_requests"] == [step_request]
  180      assert codes(world.logs(request_id=step_request)) == [("booster_t2", "motion", "motion_validated")]
  181  
  182  
  183  def test_replay_imports_are_logged_with_their_session(world):
  184      content = "\n".join([fx.header("log-session", "unitree_r1"), fx.frame(1, 0, "imu")])
  185      assert world.client.post("/api/replay/import", json={"file_name": "ls", "content": content}).status_code == 200
  186      [e] = world.logs(session_id="log-session")
  187      assert (e["robot_id"], e["category"], e["code"]) == ("unitree_r1", "replay", "replay_imported")
  188  
  189  
  190  def test_state_transitions_keep_their_severity_offline_is_not_an_error(tmp_path):
  191      with World(tmp_path, live=False) as w:
  192          transitions = w.logs(code="state_transition")
  193      assert transitions and all(e["robot_id"] == "booster_t2" for e in transitions)
  194      assert not [e for e in transitions if e["severity"] in ("ERROR", "CRITICAL")]
  195      link = [e for e in transitions if e["message"].startswith("Robot link")]
  196      assert link and link[0]["category"] == "connection"
  197  
  198  
  199  # ---- redaction and exceptions ---------------------------------------------------------------------------
  200  
  201  
  202  def test_nested_secrets_are_redacted_before_storage(world):
  203      world.log.add(Severity.INFO, "cfg", "connect", details={"user": "op", "password": "hunter2", "nested": {"api_key": "AKIA1234",
  204                    "list": [{"token": "t0k"}, {"ok": 1}], "db": {"Authorization": "Bearer abc.def.ghi"}}})
  205      [e] = world.logs(subsystem="cfg")
  206      assert e["details"] == {"user": "op", "password": REDACTED, "nested": {"api_key": REDACTED, "list": [{"token": REDACTED}, {"ok": 1}],
  207                                                                            "db": {"Authorization": REDACTED}}}
  208      assert "hunter2" not in json.dumps(world.logs()) and "AKIA1234" not in json.dumps(world.logs())
  209  
  210  
  211  @pytest.mark.parametrize("raw,secret", [
  212      ("Authorization: Bearer eyJhbGciOi.abc.def", "eyJhbGciOi"),
  213      ("login password=hunter2 user=op", "hunter2"),
  214      ('payload {"secret": "s3cr3t", "x": 1}', "s3cr3t"),
  215      ("db_passwd: 'p@ss w0rd'", "p@ss w0rd"),
  216      ("client_secret=abc123&x=1", "abc123"),
  217      ("-----BEGIN RSA PRIVATE KEY-----\nMIIEow\n-----END RSA PRIVATE KEY-----", "MIIEow"),
  218      ("private_key=AAAA credential=BBBB", "BBBB"),
  219  ])
  220  def test_secrets_in_messages_are_redacted(world, raw, secret):
  221      world.log.add(Severity.WARN, "sec", raw)
  222      [e] = world.logs(subsystem="sec")
  223      assert secret not in e["message"] and REDACTED in e["message"]
  224  
  225  
  226  def test_redaction_keeps_ordinary_text():
  227      assert redact_text("Robot link: CONNECTED -> STALE") == "Robot link: CONNECTED -> STALE"
  228      assert redact({"mode": "dry_run", "count": 3}) == {"mode": "dry_run", "count": 3}
  229  
  230  
  231  def test_backend_exceptions_reach_the_log_without_a_traceback(world):
  232      try:
  233          raise RuntimeError("boom token=abc123456")
  234      except RuntimeError:
  235          logging.getLogger("app.test").exception("handler failed")
  236      [e] = [e for e in world.logs(subsystem="backend") if e["message"].startswith("handler failed")]
  237      assert "Traceback" not in json.dumps(e) and "abc123456" not in json.dumps(e)
  238  
  239  
  240  def test_script_like_messages_are_stored_as_plain_text(world):
  241      world.log.add(Severity.INFO, "html", "<script>alert(1)</script><img src=x onerror=alert(2)>")
  242      [e] = world.logs(subsystem="html")
  243      assert e["message"] == "<script>alert(1)</script><img src=x onerror=alert(2)>"  # text, escaped by the page
  244  
  245  
  246  def test_details_are_bounded(world):
  247      world.log.add(Severity.INFO, "big", "x", details={"blob": "y" * 10_000})
  248      assert world.logs(subsystem="big")[0]["details"] == {"truncated": True, "size": len(json.dumps({"blob": "y" * 10_000}))}
  249  
  250  
  251  # ---- Unitree native audit, read-only -----------------------------------------------------------------
  252  
  253  
  254  def _audit_workspace(tmp: Path) -> Path:
  255      d = tmp / "r1" / "logs" / "command_sessions"
  256      d.mkdir(parents=True)
  257      rows = [
  258          {"timestamp_unix": 1_790_000_000.0, "event": "command", "command": "wave_hand", "arguments": {"continuous": True},
  259           "result": "accepted", "armed": True, "initialized": True, "enable_commands": True},
  260          {"timestamp_unix": 1_790_000_001.0, "event": "command_refused", "command": "damp", "reason": "not armed",
  261           "arguments": {"password": "hunter2"}},
  262          {"timestamp_unix": 1_790_000_002.0, "event": "offline", "reason": "no DDS traffic"},
  263          {"timestamp_unix": 1_790_000_003.0, "event": "command_error", "command": "move", "result": "rpc error 3104"},
  264      ]
  265      (d / "r1_command_session_20261003_120000.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\nnot json\n")
  266      return tmp / "r1"
  267  
  268  
  269  def test_unitree_native_audit_is_read_only_normalized_and_builds_nothing(tmp_path):
  270      workspace = _audit_workspace(tmp_path)
  271      factory = SpyFactory()
  272      factory._config = UnitreeR1RuntimeConfig(workspace=workspace)
  273      path = workspace / "logs" / "command_sessions" / "r1_command_session_20261003_120000.jsonl"
  274      digest, mtime = hashlib.sha256(path.read_bytes()).hexdigest(), path.stat().st_mtime_ns
  275      with World(tmp_path, unitree=UnitreeR1Adapter(runtime_factory=factory)) as w:
  276          audit = w.client.get("/api/robots/unitree_r1/audit").json()
  277          booster = w.client.get("/api/robots/booster_t2/audit").json()
  278      assert factory.calls == 0
  279      assert (hashlib.sha256(path.read_bytes()).hexdigest(), path.stat().st_mtime_ns) == (digest, mtime)  # untouched
  280      assert audit["available"] and audit["robot_id"] == "unitree_r1" and len(audit["entries"]) == 4
  281      sev = [(e["code"], e["severity"]) for e in audit["entries"]]
  282      assert sev == [("command", "INFO"), ("command_refused", "WARN"), ("offline", "INFO"), ("command_error", "ERROR")]
  283      assert all(e["robot_id"] == "unitree_r1" and e["source"] == "unitree_r1_audit" and e["session_id"] == "20261003_120000"
  284                 for e in audit["entries"])
  285      assert "hunter2" not in json.dumps(audit)
  286      assert not booster["available"] and booster["entries"] == []
  287  
  288  
  289  def test_unitree_native_audit_without_files_is_honest(tmp_path):
  290      factory = SpyFactory()
  291      factory._config = UnitreeR1RuntimeConfig(workspace=tmp_path / "empty")
  292      with World(tmp_path, unitree=UnitreeR1Adapter(runtime_factory=factory)) as w:
  293          audit = w.client.get("/api/robots/unitree_r1/audit", params={"limit": 501})
  294          assert audit.status_code == 422
  295          audit = w.client.get("/api/robots/unitree_r1/audit").json()
  296      assert audit["entries"] == [] and "No R1 command audit" in audit["detail"] and factory.calls == 0
  297  
  298  
  299  # ---- architecture ------------------------------------------------------------------------------------
  300  
  301  
  302  def test_robot_log_writers_name_their_robot_explicitly():
  303      """Every LogService.add in robot or command code passes robot_id (never from the active selection)."""
  304      for rel in ("robots/booster_t2/teleop_service.py", "robots/booster_t2/motion_service.py", "robots/unitree_r1/motions.py",
  305                  "services/navigation_service.py", "services/manipulation_service.py", "services/task_service.py",
  306                  "services/telemetry_hub.py", "services/replay_service.py"):
  307          tree = ast.parse((APP / rel).read_text())
  308          adds = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "add"
  309                  and "logs" in ast.unparse(n.func)]
  310          assert adds, rel
  311          for call in adds:
  312              kw = {k.arg: ast.unparse(k.value) for k in call.keywords}
  313              assert "robot_id" in kw, (rel, ast.unparse(call)[:80])
  314              assert "active" not in kw["robot_id"], (rel, kw["robot_id"])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 30: robot-neutral structured logs and audit: ownership, correlation, redaction, bounded queries.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import hashlib | Python import | import hashlib | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | import logging | Python import | import logging | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.models.status import Severity | Python import | from app.models.status import Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.robots.unitree_r1 import UnitreeR1Adapter | Python import | from app.robots.unitree_r1 import UnitreeR1Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig | Python import | from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.services.redaction import REDACTED, redact, redact_text | Python import | from app.services.redaction import REDACTED, redact, redact_text | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from tests import replay_fixtures as fx | Python import | from tests import replay_fixtures as fx | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from tests.conftest import LOCAL, FakeRosFeed | Python import | from tests.conftest import LOCAL, FakeRosFeed | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from tests.test_sensors import SpyFactory | Python import | from tests.test_sensors import SpyFactory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | APP = Path(__file__).resolve().parents[1] / "app" | Assignment / annotation | Updates APP from Path(__file__).resolve().parents[1] / 'app'. | Evaluated in module / file scope; state changes may affect later calls. | APP |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | class World: | Class definition | Binds World with bases object. | Class body is evaluated when the definition is reached. | World |
| 31 | def __init__(self, tmp: Path, unitree=None, live=True): | Function definition | Binds __init__ with arguments self, tmp: Path, unitree=None, live=True . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 32 | self.data = tmp / "data" | Assignment / annotation | Updates self.data from tmp / 'data'. | Evaluated in World.__init__; state changes may affect later calls. | self.data |
| 33 | self.feed = FakeRosFeed().robot_live() if live else FakeRosFeed() | Assignment / annotation | Updates self.feed from FakeRosFeed().robot_live() if live else FakeRosFeed(). | Evaluated in World.__init__; state changes may affect later calls. | self.feed |
| 34 | registry = RobotRegistry([BoosterT2Adapter(replay_root=tmp / "none"), unitree or UnitreeR1Adapter()]) | Assignment / annotation | Updates registry from RobotRegistry([BoosterT2Adapter(replay_root=tmp / 'none'), unitree or UnitreeR1Adapter()]). | Evaluated in World.__init__; state changes may affect later calls. | registry |
| 35 | self.app = create_app(Settings(mock_mode=False, data_dir=str(self.data)), feed=self.feed, run_background=False, registry=registry) | Assignment / annotation | Updates self.app from create_app(Settings(mock_mode=False, data_dir=str(self.data)), feed=self.feed, run_background=False, registry=registry). | Evaluated in World.__init__; state changes may affect later calls. | self.app |
| 36 | self.client = TestClient(self.app, **LOCAL) | Assignment / annotation | Updates self.client from TestClient(self.app, **LOCAL). | Evaluated in World.__init__; state changes may affect later calls. | self.client |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | def __enter__(self): | Function definition | Binds __enter__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __enter__ |
| 39 | self.client.__enter__() | Function or method call | Applies self.client.__enter__ to the configured arguments. | Runs when World.__enter__ reaches the expression. | self.client.__enter__ |
| 40 | return self | Return | Exits with self. | Control and any result return to the caller. | Caller |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | def __exit__(self, *exc): | Function definition | Binds __exit__ with arguments self, *exc . | Defines the callable during module or class initialization; body runs on invocation. | __exit__ |
| 43 | self.client.__exit__(*exc) | Function or method call | Applies self.client.__exit__ to *exc. | Runs when World.__exit__ reaches the expression. | self.client.__exit__ |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in World; effects depend on adjacent lines. | Enclosing construct |
| 46 | def log(self) -&gt; LogService: | Function definition | Binds log with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | log |
| 47 | return self.app.state.services.logs | Return | Exits with self.app.state.services.logs. | Control and any result return to the caller. | Caller |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | def logs(self, **params): | Function definition | Binds logs with arguments self, **params . | Defines the callable during module or class initialization; body runs on invocation. | logs |
| 50 | r = self.client.get("/api/logs", params=params) | Assignment / annotation | Updates r from self.client.get('/api/logs', params=params). | Evaluated in World.logs; state changes may affect later calls. | r |
| 51 | assert r.status_code == 200, r.text | Assertion | Checks r.status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 52 | return r.json() | Return | Exits with r.json(). | Control and any result return to the caller. | Caller |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | @pytest.fixture | Statement / continuation | Contributes @pytest.fixture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | def world(tmp_path): | Function definition | Binds world with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | world |
| 57 | with World(tmp_path) as w: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 58 | yield w | Statement / continuation | Contributes yield w to the surrounding expression, declaration or configuration. | Interpreted in world; effects depend on adjacent lines. | Enclosing construct |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | def codes(entries): | Function definition | Binds codes with arguments entries . | Defines the callable during module or class initialization; body runs on invocation. | codes |
| 62 | return [(e["robot_id"], e["category"], e["code"]) for e in entries] | Return | Exits with [(e['robot_id'], e['category'], e['code']) for e in entries]. | Control and any result return to the caller. | Caller |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | # ---- model, compatibility, ordering ------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | def test_legacy_queries_and_entries_still_work(world): | Function definition | Binds test_legacy_queries_and_entries_still_work with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_legacy_queries_and_entries_still_work |
| 69 | world.log.add(Severity.WARN, "legacy", "a plain old entry") | Function or method call | Applies world.log.add to Severity.WARN, 'legacy', 'a plain old entry'. | Runs when test_legacy_queries_and_entries_still_work reaches the expression. | world.log.add |
| 70 | entries = world.logs(limit=5, min_severity="WARN", subsystem="legacy", after_seq=0, search="plain") | Assignment / annotation | Updates entries from world.logs(limit=5, min_severity='WARN', subsystem='legacy', after_seq=0, search='plain'). | Evaluated in test_legacy_queries_and_entries_still_work; state changes may affect later calls. | entries |
| 71 | assert [e["message"] for e in entries] == ["a plain old entry"] | Assertion | Checks [e['message'] for e in entries] == ['a plain old entry']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 72 | e = entries[0] | Assignment / annotation | Updates e from entries[0]. | Evaluated in test_legacy_queries_and_entries_still_work; state changes may affect later calls. | e |
| 73 | assert {"seq", "timestamp", "severity", "subsystem", "message"} &lt;= set(e) | Assertion | Checks {'seq', 'timestamp', 'severity', 'subsystem', 'message'} &lt;= set(e). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 74 | assert (e["robot_id"], e["category"], e["code"], e["source"], e["details"]) == (None, None, None, "dashboard", {}) | Assertion | Checks (e['robot_id'], e['category'], e['code'], e['source'], e['details']) == (None, None, None, 'dashboard', {}). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | def test_global_entries_belong_to_no_robot(world): | Function definition | Binds test_global_entries_belong_to_no_robot with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_global_entries_belong_to_no_robot |
| 78 | started = [e for e in world.logs() if e["code"] == "backend_started"] | Assignment / annotation | Updates started from [e for e in world.logs() if e['code'] == 'backend_started']. | Evaluated in test_global_entries_belong_to_no_robot; state changes may affect later calls. | started |
| 79 | assert started and started[0]["robot_id"] is None and started[0]["category"] == "backend" | Assertion | Checks started and started[0]['robot_id'] is None and (started[0]['category'] == 'backend'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 80 | assert all(e["robot_id"] is None for e in world.logs(robot_id="global")) | Assertion | Checks all((e['robot_id'] is None for e in world.logs(robot_id='global'))). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 81 | assert world.client.post("/api/robots/active/unitree_r1").status_code == 200 | Assertion | Checks world.client.post('/api/robots/active/unitree_r1').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 82 | [switch] = [e for e in world.logs(code="active_robot_changed")] | Assignment / annotation | Updates [switch] from [e for e in world.logs(code='active_robot_changed')]. | Evaluated in test_global_entries_belong_to_no_robot; state changes may affect later calls. | [switch] |
| 83 | assert switch["robot_id"] is None and switch["details"] == {"from": "booster_t2", "to": "unitree_r1"}  # selection is not a robot's event | Assertion | Checks switch['robot_id'] is None and switch['details'] == {'from': 'booster_t2', 'to': 'unitree_r1'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | def test_ordering_is_by_seq_ascending_even_for_equal_timestamps(world, monkeypatch): | Function definition | Binds test_ordering_is_by_seq_ascending_even_for_equal_timestamps with arguments world, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_ordering_is_by_seq_ascending_even_for_equal_timestamps |
| 87 | import app.services.log_service as ls | Python import | import app.services.log_service as ls | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | monkeypatch.setattr(ls.time, "time", lambda: 1_790_000_000.0) | Function or method call | Applies monkeypatch.setattr to ls.time, 'time', lambda: 1790000000.0. | Runs when test_ordering_is_by_seq_ascending_even_for_equal_timestamps reaches the expression. | monkeypatch.setattr |
| 90 | for i in range(5): | Iteration | Binds i for members of range(5). | Repeats the enclosed operations in test_ordering_is_by_seq_ascending_even_for_equal_timestamps. | Loop body |
| 91 | world.log.add(Severity.INFO, "order", f"m{i}") | Function or method call | Applies world.log.add to Severity.INFO, 'order', f'm{i}'. | Runs when test_ordering_is_by_seq_ascending_even_for_equal_timestamps reaches the expression. | world.log.add |
| 92 | entries = world.logs(subsystem="order") | Assignment / annotation | Updates entries from world.logs(subsystem='order'). | Evaluated in test_ordering_is_by_seq_ascending_even_for_equal_timestamps; state changes may affect later calls. | entries |
| 93 | assert [e["message"] for e in entries] == ["m0", "m1", "m2", "m3", "m4"] | Assertion | Checks [e['message'] for e in entries] == ['m0', 'm1', 'm2', 'm3', 'm4']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 94 | assert len({e["timestamp"] for e in entries}) == 1 and [e["seq"] for e in entries] == sorted(e["seq"] for e in entries) | Assertion | Checks len({e['timestamp'] for e in entries}) == 1 and [e['seq'] for e in entries] == sorted((e['seq'] for e in entries)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 95 | newest = world.logs(subsystem="order", limit=2) | Assignment / annotation | Updates newest from world.logs(subsystem='order', limit=2). | Evaluated in test_ordering_is_by_seq_ascending_even_for_equal_timestamps; state changes may affect later calls. | newest |
| 96 | assert [e["message"] for e in newest] == ["m3", "m4"]  # the newest `limit`, still ascending | Assertion | Checks [e['message'] for e in newest] == ['m3', 'm4']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 97 | older = world.logs(subsystem="order", before_seq=newest[0]["seq"], limit=2) | Assignment / annotation | Updates older from world.logs(subsystem='order', before_seq=newest[0]['seq'], limit=2). | Evaluated in test_ordering_is_by_seq_ascending_even_for_equal_timestamps; state changes may affect later calls. | older |
| 98 | assert [e["message"] for e in older] == ["m1", "m2"] | Assertion | Checks [e['message'] for e in older] == ['m1', 'm2']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 99 | assert [e["message"] for e in world.logs(subsystem="order", after_seq=newest[0]["seq"])] == ["m4"] | Assertion | Checks [e['message'] for e in world.logs(subsystem='order', after_seq=newest[0]['seq'])] == ['m4']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | @pytest.mark.parametrize("params", [{"limit": 0}, {"limit": 2001}, {"limit": 10**9}, {"after_seq": -1}, {"before_seq": 0}, | Function or method call | Applies pytest.mark.parametrize to 'params', [{'limit': 0}, {'limit': 2001}, {'limit': 10 ** 9}, {'after_seq': -1}, {'before_seq': 0}, {'request_id': 'a b'}, {'category': 'everyth…. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 103 | {"request_id": "a b"}, {"category": "everything"}, {"search": "x" * 201}]) | Statement / continuation | Contributes {"request_id": "a b"}, {"category": "everything"}, {"search": "x" * 201}]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | def test_queries_are_bounded_and_validated(world, params): | Function definition | Binds test_queries_are_bounded_and_validated with arguments world, params . | Defines the callable during module or class initialization; body runs on invocation. | test_queries_are_bounded_and_validated |
| 105 | assert world.client.get("/api/logs", params=params).status_code == 422 | Assertion | Checks world.client.get('/api/logs', params=params).status_code == 422. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | def test_limit_is_enforced_in_the_service_too(world): | Function definition | Binds test_limit_is_enforced_in_the_service_too with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_limit_is_enforced_in_the_service_too |
| 109 | for i in range(30): | Iteration | Binds i for members of range(30). | Repeats the enclosed operations in test_limit_is_enforced_in_the_service_too. | Loop body |
| 110 | world.log.add(Severity.INFO, "bulk", f"b{i}") | Function or method call | Applies world.log.add to Severity.INFO, 'bulk', f'b{i}'. | Runs when test_limit_is_enforced_in_the_service_too reaches the expression. | world.log.add |
| 111 | assert len(world.log.query(limit=10**6, subsystem="bulk")) == 30 | Assertion | Checks len(world.log.query(limit=10 ** 6, subsystem='bulk')) == 30. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 112 | assert len(world.log.query(limit=5, subsystem="bulk")) == 5 | Assertion | Checks len(world.log.query(limit=5, subsystem='bulk')) == 5. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 113 | big = LogService(capacity=5000) | Assignment / annotation | Updates big from LogService(capacity=5000). | Evaluated in test_limit_is_enforced_in_the_service_too; state changes may affect later calls. | big |
| 114 | for i in range(4000): | Iteration | Binds i for members of range(4000). | Repeats the enclosed operations in test_limit_is_enforced_in_the_service_too. | Loop body |
| 115 | big.add(Severity.INFO, "x", "y") | Function or method call | Applies big.add to Severity.INFO, 'x', 'y'. | Runs when test_limit_is_enforced_in_the_service_too reaches the expression. | big.add |
| 116 | assert len(big.query(limit=10**9)) == 2000 | Assertion | Checks len(big.query(limit=10 ** 9)) == 2000. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | def test_unknown_robot_filter_is_refused(world): | Function definition | Binds test_unknown_robot_filter_is_refused with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_unknown_robot_filter_is_refused |
| 120 | assert world.client.get("/api/logs", params={"robot_id": "spot"}).json()["detail"]["code"] == "ROBOT_NOT_FOUND" | Assertion | Checks world.client.get('/api/logs', params={'robot_id': 'spot'}).json()['detail']['code'] == 'ROBOT_NOT_FOUND'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | # ---- command logging with ownership and correlation --------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | def test_every_forwarded_teleop_command_is_logged_with_its_robot(world): | Function definition | Binds test_every_forwarded_teleop_command_is_logged_with_its_robot with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_every_forwarded_teleop_command_is_logged_with_its_robot |
| 127 | c = world.client | Assignment / annotation | Updates c from world.client. | Evaluated in test_every_forwarded_teleop_command_is_logged_with_its_robot; state changes may affect later calls. | c |
| 128 | c.post("/api/robots/booster_t2/teleop/deadman", json={"held": True, "request_id": "t-1"}) | Function or method call | Applies c.post to '/api/robots/booster_t2/teleop/deadman'. | Runs when test_every_forwarded_teleop_command_is_logged_with_its_robot reaches the expression. | c.post |
| 129 | for _ in range(5):  # keep-alives of the same command | Iteration | Binds _ for members of range(5). | Repeats the enclosed operations in test_every_forwarded_teleop_command_is_logged_with_its_robot. | Loop body |
| 130 | c.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.2, "request_id": "t-2"}) | Function or method call | Applies c.post to '/api/robots/booster_t2/teleop/cmd-vel'. | Runs when test_every_forwarded_teleop_command_is_logged_with_its_robot reaches the expression. | c.post |
| 131 | c.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.0, "request_id": "t-3"}) | Function or method call | Applies c.post to '/api/robots/booster_t2/teleop/cmd-vel'. | Runs when test_every_forwarded_teleop_command_is_logged_with_its_robot reaches the expression. | c.post |
| 132 | c.post("/api/robots/booster_t2/teleop/stop", json={"request_id": "t-4"}) | Function or method call | Applies c.post to '/api/robots/booster_t2/teleop/stop'. | Runs when test_every_forwarded_teleop_command_is_logged_with_its_robot reaches the expression. | c.post |
| 133 | teleop = world.logs(category="teleop", code="command_forwarded") | Assignment / annotation | Updates teleop from world.logs(category='teleop', code='command_forwarded'). | Evaluated in test_every_forwarded_teleop_command_is_logged_with_its_robot; state changes may affect later calls. | teleop |
| 134 | assert all(e["robot_id"] == "booster_t2" for e in teleop) | Assertion | Checks all((e['robot_id'] == 'booster_t2' for e in teleop)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 135 | assert [(e["details"]["command"], e["request_id"]) for e in teleop] == [ | Assertion | Checks [(e['details']['command'], e['request_id']) for e in teleop] == [('deadman', 't-1'), ('cmd_vel', 't-2'), ('cmd_vel', 't-3'), ('stop', 't-4')]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 136 | ("deadman", "t-1"), ("cmd_vel", "t-2"), ("cmd_vel", "t-3"), ("stop", "t-4")] | Statement / continuation | Contributes ("deadman", "t-1"), ("cmd_vel", "t-2"), ("cmd_vel", "t-3"), ("stop", "t-4")] to the surrounding expression, declaration or configuration. | Interpreted in test_every_forwarded_teleop_command_is_logged_with_its_robot; effects depend on adjacent lines. | Enclosing construct |
| 137 | assert teleop[2]["details"]["previous_repeats"] == 4  # 4 identical keep-alives coalesced, none lost | Assertion | Checks teleop[2]['details']['previous_repeats'] == 4. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 138 | assert len(world.feed.published) &gt;= 9  # each command was really forwarded | Assertion | Checks len(world.feed.published) &gt;= 9. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | def test_refused_commands_are_logged_with_their_robot(world): | Function definition | Binds test_refused_commands_are_logged_with_their_robot with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_refused_commands_are_logged_with_their_robot |
| 142 | assert world.client.post("/api/robots/active/unitree_r1").status_code == 200 | Assertion | Checks world.client.post('/api/robots/active/unitree_r1').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 143 | world.client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.1, "request_id": "r-1"}) | Function or method call | Applies world.client.post to '/api/robots/booster_t2/teleop/cmd-vel'. | Runs when test_refused_commands_are_logged_with_their_robot reaches the expression. | world.client.post |
| 144 | world.client.post("/api/robots/booster_t2/motions/wave_hand/request", json={"mode": "dry_run", "request_id": "r-2"}) | Function or method call | Applies world.client.post to '/api/robots/booster_t2/motions/wave_hand/request'. | Runs when test_refused_commands_are_logged_with_their_robot reaches the expression. | world.client.post |
| 145 | refused = world.logs(code="command_refused") | Assignment / annotation | Updates refused from world.logs(code='command_refused'). | Evaluated in test_refused_commands_are_logged_with_their_robot; state changes may affect later calls. | refused |
| 146 | assert {(e["robot_id"], e["category"], e["request_id"]) for e in refused} &gt;= {("booster_t2", "teleop", "r-1"), ("booster_t2", "motion", "r-2")} | Assertion | Checks {(e['robot_id'], e['category'], e['request_id']) for e in refused} &gt;= {('booster_t2', 'teleop', 'r-1'), ('booster_t2', 'motion', 'r-2')}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | def test_motion_and_manipulation_requests_are_correlated(world): | Function definition | Binds test_motion_and_manipulation_requests_are_correlated with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_motion_and_manipulation_requests_are_correlated |
| 150 | world.client.post("/api/robots/booster_t2/motions/wave_hand/request", json={"mode": "dry_run", "request_id": "m-1"}) | Function or method call | Applies world.client.post to '/api/robots/booster_t2/motions/wave_hand/request'. | Runs when test_motion_and_manipulation_requests_are_correlated reaches the expression. | world.client.post |
| 151 | world.client.post("/api/robots/booster_t2/manipulation/request", json={"action_id": "hand_open_left", "mode": "dry_run", "request_id": "h-1"}) | Function or method call | Applies world.client.post to '/api/robots/booster_t2/manipulation/request'. | Runs when test_motion_and_manipulation_requests_are_correlated reaches the expression. | world.client.post |
| 152 | assert codes(world.logs(request_id="m-1")) == [("booster_t2", "motion", "motion_validated")] | Assertion | Checks codes(world.logs(request_id='m-1')) == [('booster_t2', 'motion', 'motion_validated')]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 153 | assert codes(world.logs(request_id="h-1")) == [("booster_t2", "motion", "motion_validated"), | Assertion | Checks codes(world.logs(request_id='h-1')) == [('booster_t2', 'motion', 'motion_validated'), ('booster_t2', 'manipulation', 'command_forwarded')]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 154 | ("booster_t2", "manipulation", "command_forwarded")] | Statement / continuation | Contributes ("booster_t2", "manipulation", "command_forwarded")] to the surrounding expression, declaration or configuration. | Interpreted in test_motion_and_manipulation_requests_are_correlated; effects depend on adjacent lines. | Enclosing construct |
| 155 | assert world.logs(request_id="h-1")[1]["execution_mode"] == "dry_run" | Assertion | Checks world.logs(request_id='h-1')[1]['execution_mode'] == 'dry_run'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | def test_unitree_commands_are_unitree_s(world): | Function definition | Binds test_unitree_commands_are_unitree_s with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_commands_are_unitree_s |
| 159 | assert world.client.post("/api/robots/active/unitree_r1").status_code == 200 | Assertion | Checks world.client.post('/api/robots/active/unitree_r1').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 160 | world.client.post("/api/robots/unitree_r1/motions/wave_hand_continuous/request", json={"mode": "dry_run", "request_id": "u-1"}) | Function or method call | Applies world.client.post to '/api/robots/unitree_r1/motions/wave_hand_continuous/request'. | Runs when test_unitree_commands_are_unitree_s reaches the expression. | world.client.post |
| 161 | [entry] = world.logs(request_id="u-1") | Assignment / annotation | Updates [entry] from world.logs(request_id='u-1'). | Evaluated in test_unitree_commands_are_unitree_s; state changes may affect later calls. | [entry] |
| 162 | assert (entry["robot_id"], entry["category"]) == ("unitree_r1", "motion") | Assertion | Checks (entry['robot_id'], entry['category']) == ('unitree_r1', 'motion'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 163 | assert all(e["robot_id"] == "booster_t2" for e in world.logs(robot_id="booster_t2")) | Assertion | Checks all((e['robot_id'] == 'booster_t2' for e in world.logs(robot_id='booster_t2'))). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 164 | assert "u-1" not in json.dumps(world.logs(robot_id="booster_t2")) | Assertion | Checks 'u-1' not in json.dumps(world.logs(robot_id='booster_t2')). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | def test_navigation_refusals_are_logged(world): | Function definition | Binds test_navigation_refusals_are_logged with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_navigation_refusals_are_logged |
| 168 | world.client.post("/api/robots/booster_t2/navigation/goal", json={"pose": {"frame": "map", "x": 1, "y": 0}, "request_id": "n-1"}) | Function or method call | Applies world.client.post to '/api/robots/booster_t2/navigation/goal'. | Runs when test_navigation_refusals_are_logged reaches the expression. | world.client.post |
| 169 | [e] = world.logs(category="navigation") | Assignment / annotation | Updates [e] from world.logs(category='navigation'). | Evaluated in test_navigation_refusals_are_logged; state changes may affect later calls. | [e] |
| 170 | assert (e["robot_id"], e["code"], e["request_id"], e["severity"]) == ("booster_t2", "command_refused", "n-1", "WARN") | Assertion | Checks (e['robot_id'], e['code'], e['request_id'], e['severity']) == ('booster_t2', 'command_refused', 'n-1', 'WARN'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | def test_ai_tasks_are_logged_with_task_and_request_ids(world): | Function definition | Binds test_ai_tasks_are_logged_with_task_and_request_ids with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_ai_tasks_are_logged_with_task_and_request_ids |
| 174 | task = world.client.post("/api/robots/booster_t2/ai/tasks", json={"intent": "wave", "mode": "dry_run"}).json() | Assignment / annotation | Updates task from world.client.post('/api/robots/booster_t2/ai/tasks', json={'intent': 'wave', 'mode': 'dry_run'}).json(). | Evaluated in test_ai_tasks_are_logged_with_task_and_request_ids; state changes may affect later calls. | task |
| 175 | world.client.post(f"/api/robots/booster_t2/ai/tasks/{task['task_id']}/run") | Function or method call | Applies world.client.post to f'/api/robots/booster_t2/ai/tasks/{task['task_id']}/run'. | Runs when test_ai_tasks_are_logged_with_task_and_request_ids reaches the expression. | world.client.post |
| 176 | by_task = world.logs(task_id=task["task_id"]) | Assignment / annotation | Updates by_task from world.logs(task_id=task['task_id']). | Evaluated in test_ai_tasks_are_logged_with_task_and_request_ids; state changes may affect later calls. | by_task |
| 177 | assert codes(by_task) == [("booster_t2", "ai", "task_proposed"), ("booster_t2", "ai", "task_run")] | Assertion | Checks codes(by_task) == [('booster_t2', 'ai', 'task_proposed'), ('booster_t2', 'ai', 'task_run')]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 178 | step_request = f"{task['task_id']}-s2" | Assignment / annotation | Updates step_request from f'{task['task_id']}-s2'. | Evaluated in test_ai_tasks_are_logged_with_task_and_request_ids; state changes may affect later calls. | step_request |
| 179 | assert by_task[1]["details"]["dispatched_requests"] == [step_request] | Assertion | Checks by_task[1]['details']['dispatched_requests'] == [step_request]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 180 | assert codes(world.logs(request_id=step_request)) == [("booster_t2", "motion", "motion_validated")] | Assertion | Checks codes(world.logs(request_id=step_request)) == [('booster_t2', 'motion', 'motion_validated')]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 | def test_replay_imports_are_logged_with_their_session(world): | Function definition | Binds test_replay_imports_are_logged_with_their_session with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_replay_imports_are_logged_with_their_session |
| 184 | content = "\\n".join([fx.header("log-session", "unitree_r1"), fx.frame(1, 0, "imu")]) | Assignment / annotation | Updates content from '\\n'.join([fx.header('log-session', 'unitree_r1'), fx.frame(1, 0, 'imu')]). | Evaluated in test_replay_imports_are_logged_with_their_session; state changes may affect later calls. | content |
| 185 | assert world.client.post("/api/replay/import", json={"file_name": "ls", "content": content}).status_code == 200 | Assertion | Checks world.client.post('/api/replay/import', json={'file_name': 'ls', 'content': content}).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 186 | [e] = world.logs(session_id="log-session") | Assignment / annotation | Updates [e] from world.logs(session_id='log-session'). | Evaluated in test_replay_imports_are_logged_with_their_session; state changes may affect later calls. | [e] |
| 187 | assert (e["robot_id"], e["category"], e["code"]) == ("unitree_r1", "replay", "replay_imported") | Assertion | Checks (e['robot_id'], e['category'], e['code']) == ('unitree_r1', 'replay', 'replay_imported'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | def test_state_transitions_keep_their_severity_offline_is_not_an_error(tmp_path): | Function definition | Binds test_state_transitions_keep_their_severity_offline_is_not_an_error with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_state_transitions_keep_their_severity_offline_is_not_an_error |
| 191 | with World(tmp_path, live=False) as w: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 192 | transitions = w.logs(code="state_transition") | Assignment / annotation | Updates transitions from w.logs(code='state_transition'). | Evaluated in test_state_transitions_keep_their_severity_offline_is_not_an_error; state changes may affect later calls. | transitions |
| 193 | assert transitions and all(e["robot_id"] == "booster_t2" for e in transitions) | Assertion | Checks transitions and all((e['robot_id'] == 'booster_t2' for e in transitions)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 194 | assert not [e for e in transitions if e["severity"] in ("ERROR", "CRITICAL")] | Assertion | Checks not [e for e in transitions if e['severity'] in ('ERROR', 'CRITICAL')]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 195 | link = [e for e in transitions if e["message"].startswith("Robot link")] | Assignment / annotation | Updates link from [e for e in transitions if e['message'].startswith('Robot link')]. | Evaluated in test_state_transitions_keep_their_severity_offline_is_not_an_error; state changes may affect later calls. | link |
| 196 | assert link and link[0]["category"] == "connection" | Assertion | Checks link and link[0]['category'] == 'connection'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 | # ---- redaction and exceptions --------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | def test_nested_secrets_are_redacted_before_storage(world): | Function definition | Binds test_nested_secrets_are_redacted_before_storage with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_nested_secrets_are_redacted_before_storage |
| 203 | world.log.add(Severity.INFO, "cfg", "connect", details={"user": "op", "password": "hunter2", "nested": {"api_key": "AKIA1234", | Function or method call | Applies world.log.add to Severity.INFO, 'cfg', 'connect'. | Runs when test_nested_secrets_are_redacted_before_storage reaches the expression. | world.log.add |
| 204 | "list": [{"token": "t0k"}, {"ok": 1}], "db": {"Authorization": "Bearer abc.def.ghi"}}}) | Statement / continuation | Contributes "list": [{"token": "t0k"}, {"ok": 1}], "db": {"Authorization": "Bearer abc.def.ghi"}}}) to the surrounding expression, declaration or configuration. | Interpreted in test_nested_secrets_are_redacted_before_storage; effects depend on adjacent lines. | Enclosing construct |
| 205 | [e] = world.logs(subsystem="cfg") | Assignment / annotation | Updates [e] from world.logs(subsystem='cfg'). | Evaluated in test_nested_secrets_are_redacted_before_storage; state changes may affect later calls. | [e] |
| 206 | assert e["details"] == {"user": "op", "password": REDACTED, "nested": {"api_key": REDACTED, "list": [{"token": REDACTED}, {"ok": 1}], | Assertion | Checks e['details'] == {'user': 'op', 'password': REDACTED, 'nested': {'api_key': REDACTED, 'list': [{'token': REDACTED}, {'ok': 1}], 'db': {'Authorization'…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 207 | "db": {"Authorization": REDACTED}}} | Statement / continuation | Contributes "db": {"Authorization": REDACTED}}} to the surrounding expression, declaration or configuration. | Interpreted in test_nested_secrets_are_redacted_before_storage; effects depend on adjacent lines. | Enclosing construct |
| 208 | assert "hunter2" not in json.dumps(world.logs()) and "AKIA1234" not in json.dumps(world.logs()) | Assertion | Checks 'hunter2' not in json.dumps(world.logs()) and 'AKIA1234' not in json.dumps(world.logs()). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 | @pytest.mark.parametrize("raw,secret", [ | Function or method call | Applies pytest.mark.parametrize to 'raw,secret', [('Authorization: Bearer eyJhbGciOi.abc.def', 'eyJhbGciOi'), ('login password=hunter2 user=op', 'hunter2'), ('payload {"secret": "…. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 212 | ("Authorization: Bearer eyJhbGciOi.abc.def", "eyJhbGciOi"), | Statement / continuation | Contributes ("Authorization: Bearer eyJhbGciOi.abc.def", "eyJhbGciOi"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | ("login password=hunter2 user=op", "hunter2"), | Statement / continuation | Contributes ("login password=hunter2 user=op", "hunter2"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | ('payload {"secret": "s3cr3t", "x": 1}', "s3cr3t"), | Statement / continuation | Contributes ('payload {"secret": "s3cr3t", "x": 1}', "s3cr3t"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | ("db_passwd: 'p@ss w0rd'", "p@ss w0rd"), | Statement / continuation | Contributes ("db_passwd: 'p@ss w0rd'", "p@ss w0rd"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | ("client_secret=abc123&x=1", "abc123"), | Statement / continuation | Contributes ("client_secret=abc123&x=1", "abc123"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | ("-----BEGIN RSA PRIVATE KEY-----\\nMIIEow\\n-----END RSA PRIVATE KEY-----", "MIIEow"), | Statement / continuation | Contributes ("-----BEGIN RSA PRIVATE KEY-----\\nMIIEow\\n-----END RSA PRIVATE KEY-----", "MIIEow"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | ("private_key=AAAA credential=BBBB", "BBBB"), | Statement / continuation | Contributes ("private_key=AAAA credential=BBBB", "BBBB"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | def test_secrets_in_messages_are_redacted(world, raw, secret): | Function definition | Binds test_secrets_in_messages_are_redacted with arguments world, raw, secret . | Defines the callable during module or class initialization; body runs on invocation. | test_secrets_in_messages_are_redacted |
| 221 | world.log.add(Severity.WARN, "sec", raw) | Function or method call | Applies world.log.add to Severity.WARN, 'sec', raw. | Runs when test_secrets_in_messages_are_redacted reaches the expression. | world.log.add |
| 222 | [e] = world.logs(subsystem="sec") | Assignment / annotation | Updates [e] from world.logs(subsystem='sec'). | Evaluated in test_secrets_in_messages_are_redacted; state changes may affect later calls. | [e] |
| 223 | assert secret not in e["message"] and REDACTED in e["message"] | Assertion | Checks secret not in e['message'] and REDACTED in e['message']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 | def test_redaction_keeps_ordinary_text(): | Function definition | Binds test_redaction_keeps_ordinary_text with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_redaction_keeps_ordinary_text |
| 227 | assert redact_text("Robot link: CONNECTED -&gt; STALE") == "Robot link: CONNECTED -&gt; STALE" | Assertion | Checks redact_text('Robot link: CONNECTED -&gt; STALE') == 'Robot link: CONNECTED -&gt; STALE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 228 | assert redact({"mode": "dry_run", "count": 3}) == {"mode": "dry_run", "count": 3} | Assertion | Checks redact({'mode': 'dry_run', 'count': 3}) == {'mode': 'dry_run', 'count': 3}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 231 | def test_backend_exceptions_reach_the_log_without_a_traceback(world): | Function definition | Binds test_backend_exceptions_reach_the_log_without_a_traceback with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_backend_exceptions_reach_the_log_without_a_traceback |
| 232 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in test_backend_exceptions_reach_the_log_without_a_traceback; effects depend on adjacent lines. | Enclosing construct |
| 233 | raise RuntimeError("boom token=abc123456") | Exception | Raises RuntimeError('boom token=abc123456'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 234 | except RuntimeError: | Statement / continuation | Contributes except RuntimeError: to the surrounding expression, declaration or configuration. | Interpreted in test_backend_exceptions_reach_the_log_without_a_traceback; effects depend on adjacent lines. | Enclosing construct |
| 235 | logging.getLogger("app.test").exception("handler failed") | Function or method call | Applies logging.getLogger('app.test').exception to 'handler failed'. | Runs when test_backend_exceptions_reach_the_log_without_a_traceback reaches the expression. | logging.getLogger('app.test').exception |
| 236 | [e] = [e for e in world.logs(subsystem="backend") if e["message"].startswith("handler failed")] | Assignment / annotation | Updates [e] from [e for e in world.logs(subsystem='backend') if e['message'].startswith('handler failed')]. | Evaluated in test_backend_exceptions_reach_the_log_without_a_traceback; state changes may affect later calls. | [e] |
| 237 | assert "Traceback" not in json.dumps(e) and "abc123456" not in json.dumps(e) | Assertion | Checks 'Traceback' not in json.dumps(e) and 'abc123456' not in json.dumps(e). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | def test_script_like_messages_are_stored_as_plain_text(world): | Function definition | Binds test_script_like_messages_are_stored_as_plain_text with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_script_like_messages_are_stored_as_plain_text |
| 241 | world.log.add(Severity.INFO, "html", "&lt;script&gt;alert(1)&lt;/script&gt;&lt;img src=x onerror=alert(2)&gt;") | Function or method call | Applies world.log.add to Severity.INFO, 'html', '&lt;script&gt;alert(1)&lt;/script&gt;&lt;img src=x onerror=alert(2)&gt;'. | Runs when test_script_like_messages_are_stored_as_plain_text reaches the expression. | world.log.add |
| 242 | [e] = world.logs(subsystem="html") | Assignment / annotation | Updates [e] from world.logs(subsystem='html'). | Evaluated in test_script_like_messages_are_stored_as_plain_text; state changes may affect later calls. | [e] |
| 243 | assert e["message"] == "&lt;script&gt;alert(1)&lt;/script&gt;&lt;img src=x onerror=alert(2)&gt;"  # text, escaped by the page | Assertion | Checks e['message'] == '&lt;script&gt;alert(1)&lt;/script&gt;&lt;img src=x onerror=alert(2)&gt;'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | def test_details_are_bounded(world): | Function definition | Binds test_details_are_bounded with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_details_are_bounded |
| 247 | world.log.add(Severity.INFO, "big", "x", details={"blob": "y" * 10_000}) | Function or method call | Applies world.log.add to Severity.INFO, 'big', 'x'. | Runs when test_details_are_bounded reaches the expression. | world.log.add |
| 248 | assert world.logs(subsystem="big")[0]["details"] == {"truncated": True, "size": len(json.dumps({"blob": "y" * 10_000}))} | Assertion | Checks world.logs(subsystem='big')[0]['details'] == {'truncated': True, 'size': len(json.dumps({'blob': 'y' * 10000}))}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 | # ---- Unitree native audit, read-only ----------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | def _audit_workspace(tmp: Path) -&gt; Path: | Function definition | Binds _audit_workspace with arguments tmp: Path . | Defines the callable during module or class initialization; body runs on invocation. | _audit_workspace |
| 255 | d = tmp / "r1" / "logs" / "command_sessions" | Assignment / annotation | Updates d from tmp / 'r1' / 'logs' / 'command_sessions'. | Evaluated in _audit_workspace; state changes may affect later calls. | d |
| 256 | d.mkdir(parents=True) | Function or method call | Applies d.mkdir to the configured arguments. | Runs when _audit_workspace reaches the expression. | d.mkdir |
| 257 | rows = [ | Assignment / annotation | Updates rows from [{'timestamp_unix': 1790000000.0, 'event': 'command', 'command': 'wave_hand', 'arguments': {'continuous': True}, 'result': 'accepted', 'armed': True, 'initiali…. | Evaluated in _audit_workspace; state changes may affect later calls. | rows |
| 258 | {"timestamp_unix": 1_790_000_000.0, "event": "command", "command": "wave_hand", "arguments": {"continuous": True}, | Statement / continuation | Contributes {"timestamp_unix": 1_790_000_000.0, "event": "command", "command": "wave_hand", "arguments": {"continuous": True}, to the surrounding expression, declaration or configuration. | Interpreted in _audit_workspace; effects depend on adjacent lines. | Enclosing construct |
| 259 | "result": "accepted", "armed": True, "initialized": True, "enable_commands": True}, | Statement / continuation | Contributes "result": "accepted", "armed": True, "initialized": True, "enable_commands": True}, to the surrounding expression, declaration or configuration. | Interpreted in _audit_workspace; effects depend on adjacent lines. | Enclosing construct |
| 260 | {"timestamp_unix": 1_790_000_001.0, "event": "command_refused", "command": "damp", "reason": "not armed", | Statement / continuation | Contributes {"timestamp_unix": 1_790_000_001.0, "event": "command_refused", "command": "damp", "reason": "not armed", to the surrounding expression, declaration or configuration. | Interpreted in _audit_workspace; effects depend on adjacent lines. | Enclosing construct |
| 261 | "arguments": {"password": "hunter2"}}, | Statement / continuation | Contributes "arguments": {"password": "hunter2"}}, to the surrounding expression, declaration or configuration. | Interpreted in _audit_workspace; effects depend on adjacent lines. | Enclosing construct |
| 262 | {"timestamp_unix": 1_790_000_002.0, "event": "offline", "reason": "no DDS traffic"}, | Statement / continuation | Contributes {"timestamp_unix": 1_790_000_002.0, "event": "offline", "reason": "no DDS traffic"}, to the surrounding expression, declaration or configuration. | Interpreted in _audit_workspace; effects depend on adjacent lines. | Enclosing construct |
| 263 | {"timestamp_unix": 1_790_000_003.0, "event": "command_error", "command": "move", "result": "rpc error 3104"}, | Statement / continuation | Contributes {"timestamp_unix": 1_790_000_003.0, "event": "command_error", "command": "move", "result": "rpc error 3104"}, to the surrounding expression, declaration or configuration. | Interpreted in _audit_workspace; effects depend on adjacent lines. | Enclosing construct |
| 264 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 265 | (d / "r1_command_session_20261003_120000.jsonl").write_text("\\n".join(json.dumps(r) for r in rows) + "\\nnot json\\n") | Function or method call | Applies (d / 'r1_command_session_20261003_120000.jsonl').write_text to '\\n'.join((json.dumps(r) for r in rows)) + '\\nnot json\\n'. | Runs when _audit_workspace reaches the expression. | (d / 'r1_command_session_20261003_120000.jsonl').write_text |
| 266 | return tmp / "r1" | Return | Exits with tmp / 'r1'. | Control and any result return to the caller. | Caller |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | def test_unitree_native_audit_is_read_only_normalized_and_builds_nothing(tmp_path): | Function definition | Binds test_unitree_native_audit_is_read_only_normalized_and_builds_nothing with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_native_audit_is_read_only_normalized_and_builds_nothing |
| 270 | workspace = _audit_workspace(tmp_path) | Assignment / annotation | Updates workspace from _audit_workspace(tmp_path). | Evaluated in test_unitree_native_audit_is_read_only_normalized_and_builds_nothing; state changes may affect later calls. | workspace |
| 271 | factory = SpyFactory() | Assignment / annotation | Updates factory from SpyFactory(). | Evaluated in test_unitree_native_audit_is_read_only_normalized_and_builds_nothing; state changes may affect later calls. | factory |
| 272 | factory._config = UnitreeR1RuntimeConfig(workspace=workspace) | Assignment / annotation | Updates factory._config from UnitreeR1RuntimeConfig(workspace=workspace). | Evaluated in test_unitree_native_audit_is_read_only_normalized_and_builds_nothing; state changes may affect later calls. | factory._config |
| 273 | path = workspace / "logs" / "command_sessions" / "r1_command_session_20261003_120000.jsonl" | Assignment / annotation | Updates path from workspace / 'logs' / 'command_sessions' / 'r1_command_session_20261003_120000.jsonl'. | Evaluated in test_unitree_native_audit_is_read_only_normalized_and_builds_nothing; state changes may affect later calls. | path |
| 274 | digest, mtime = hashlib.sha256(path.read_bytes()).hexdigest(), path.stat().st_mtime_ns | Assignment / annotation | Updates (digest, mtime) from (hashlib.sha256(path.read_bytes()).hexdigest(), path.stat().st_mtime_ns). | Evaluated in test_unitree_native_audit_is_read_only_normalized_and_builds_nothing; state changes may affect later calls. | (digest, mtime) |
| 275 | with World(tmp_path, unitree=UnitreeR1Adapter(runtime_factory=factory)) as w: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 276 | audit = w.client.get("/api/robots/unitree_r1/audit").json() | Assignment / annotation | Updates audit from w.client.get('/api/robots/unitree_r1/audit').json(). | Evaluated in test_unitree_native_audit_is_read_only_normalized_and_builds_nothing; state changes may affect later calls. | audit |
| 277 | booster = w.client.get("/api/robots/booster_t2/audit").json() | Assignment / annotation | Updates booster from w.client.get('/api/robots/booster_t2/audit').json(). | Evaluated in test_unitree_native_audit_is_read_only_normalized_and_builds_nothing; state changes may affect later calls. | booster |
| 278 | assert factory.calls == 0 | Assertion | Checks factory.calls == 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 279 | assert (hashlib.sha256(path.read_bytes()).hexdigest(), path.stat().st_mtime_ns) == (digest, mtime)  # untouched | Assertion | Checks (hashlib.sha256(path.read_bytes()).hexdigest(), path.stat().st_mtime_ns) == (digest, mtime). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 280 | assert audit["available"] and audit["robot_id"] == "unitree_r1" and len(audit["entries"]) == 4 | Assertion | Checks audit['available'] and audit['robot_id'] == 'unitree_r1' and (len(audit['entries']) == 4). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 281 | sev = [(e["code"], e["severity"]) for e in audit["entries"]] | Assignment / annotation | Updates sev from [(e['code'], e['severity']) for e in audit['entries']]. | Evaluated in test_unitree_native_audit_is_read_only_normalized_and_builds_nothing; state changes may affect later calls. | sev |
| 282 | assert sev == [("command", "INFO"), ("command_refused", "WARN"), ("offline", "INFO"), ("command_error", "ERROR")] | Assertion | Checks sev == [('command', 'INFO'), ('command_refused', 'WARN'), ('offline', 'INFO'), ('command_error', 'ERROR')]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 283 | assert all(e["robot_id"] == "unitree_r1" and e["source"] == "unitree_r1_audit" and e["session_id"] == "20261003_120000" | Assertion | Checks all((e['robot_id'] == 'unitree_r1' and e['source'] == 'unitree_r1_audit' and (e['session_id'] == '20261003_120000') for e in audit['entries'])). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 284 | for e in audit["entries"]) | Statement / continuation | Contributes for e in audit["entries"]) to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_native_audit_is_read_only_normalized_and_builds_nothing; effects depend on adjacent lines. | Enclosing construct |
| 285 | assert "hunter2" not in json.dumps(audit) | Assertion | Checks 'hunter2' not in json.dumps(audit). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 286 | assert not booster["available"] and booster["entries"] == [] | Assertion | Checks not booster['available'] and booster['entries'] == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 287 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 288 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 289 | def test_unitree_native_audit_without_files_is_honest(tmp_path): | Function definition | Binds test_unitree_native_audit_without_files_is_honest with arguments tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_native_audit_without_files_is_honest |
| 290 | factory = SpyFactory() | Assignment / annotation | Updates factory from SpyFactory(). | Evaluated in test_unitree_native_audit_without_files_is_honest; state changes may affect later calls. | factory |
| 291 | factory._config = UnitreeR1RuntimeConfig(workspace=tmp_path / "empty") | Assignment / annotation | Updates factory._config from UnitreeR1RuntimeConfig(workspace=tmp_path / 'empty'). | Evaluated in test_unitree_native_audit_without_files_is_honest; state changes may affect later calls. | factory._config |
| 292 | with World(tmp_path, unitree=UnitreeR1Adapter(runtime_factory=factory)) as w: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 293 | audit = w.client.get("/api/robots/unitree_r1/audit", params={"limit": 501}) | Assignment / annotation | Updates audit from w.client.get('/api/robots/unitree_r1/audit', params={'limit': 501}). | Evaluated in test_unitree_native_audit_without_files_is_honest; state changes may affect later calls. | audit |
| 294 | assert audit.status_code == 422 | Assertion | Checks audit.status_code == 422. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 295 | audit = w.client.get("/api/robots/unitree_r1/audit").json() | Assignment / annotation | Updates audit from w.client.get('/api/robots/unitree_r1/audit').json(). | Evaluated in test_unitree_native_audit_without_files_is_honest; state changes may affect later calls. | audit |
| 296 | assert audit["entries"] == [] and "No R1 command audit" in audit["detail"] and factory.calls == 0 | Assertion | Checks audit['entries'] == [] and 'No R1 command audit' in audit['detail'] and (factory.calls == 0). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 297 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 298 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 299 | # ---- architecture ------------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 300 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 301 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 302 | def test_robot_log_writers_name_their_robot_explicitly(): | Function definition | Binds test_robot_log_writers_name_their_robot_explicitly with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_robot_log_writers_name_their_robot_explicitly |
| 303 | """Every LogService.add in robot or command code passes robot_id (never from the active selection).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 304 | for rel in ("robots/booster_t2/teleop_service.py", "robots/booster_t2/motion_service.py", "robots/unitree_r1/motions.py", | Iteration | Binds rel for members of ('robots/booster_t2/teleop_service.py', 'robots/booster_t2/motion_service.py', 'robots/unitree_r1/motions.py', 'services/navigation_service…. | Repeats the enclosed operations in test_robot_log_writers_name_their_robot_explicitly. | Loop body |
| 305 | "services/navigation_service.py", "services/manipulation_service.py", "services/task_service.py", | Statement / continuation | Contributes "services/navigation_service.py", "services/manipulation_service.py", "services/task_service.py", to the surrounding expression, declaration or configuration. | Interpreted in test_robot_log_writers_name_their_robot_explicitly; effects depend on adjacent lines. | Enclosing construct |
| 306 | "services/telemetry_hub.py", "services/replay_service.py"): | Statement / continuation | Contributes "services/telemetry_hub.py", "services/replay_service.py"): to the surrounding expression, declaration or configuration. | Interpreted in test_robot_log_writers_name_their_robot_explicitly; effects depend on adjacent lines. | Enclosing construct |
| 307 | tree = ast.parse((APP / rel).read_text()) | API call | Invokes (APP / rel).read_text with the resolved arguments. | (APP / rel).read_text. Runs in test_robot_log_writers_name_their_robot_explicitly. | (APP / rel).read_text |
| 308 | adds = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "add" | Assignment / annotation | Updates adds from [n for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, 'attr', '') == 'add' and ('logs' in ast.unparse(n.func))]. | Evaluated in test_robot_log_writers_name_their_robot_explicitly; state changes may affect later calls. | adds |
| 309 | and "logs" in ast.unparse(n.func)] | Function or method call | Applies ast.unparse to n.func. | Runs when test_robot_log_writers_name_their_robot_explicitly reaches the expression. | ast.unparse |
| 310 | assert adds, rel | Assertion | Checks adds. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 311 | for call in adds: | Iteration | Binds call for members of adds. | Repeats the enclosed operations in test_robot_log_writers_name_their_robot_explicitly. | Loop body |
| 312 | kw = {k.arg: ast.unparse(k.value) for k in call.keywords} | Assignment / annotation | Updates kw from {k.arg: ast.unparse(k.value) for k in call.keywords}. | Evaluated in test_robot_log_writers_name_their_robot_explicitly; state changes may affect later calls. | kw |
| 313 | assert "robot_id" in kw, (rel, ast.unparse(call)[:80]) | Assertion | Checks 'robot_id' in kw. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 314 | assert "active" not in kw["robot_id"], (rel, kw["robot_id"]) | Assertion | Checks 'active' not in kw['robot_id']. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-3397704567db60"></a>

#### 10.412 Booster_T2/dashboard/backend/tests/test_manipulation.py

- Package and format — · python · test/development. 381 lines.
- Role Stage 27: robot-neutral manipulation state, catalog from the adapter, requests through the Stage 21/22 guards..
- Entry Python import / console entry point if registered.
- References [Booster_T2/assets/booster_assets/src/booster_assets/motions.py](part_035.md#f-d4ef62dd9e85c9), [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/models/manipulation.py](part_036.md#f-acaae012c00999), [Booster_T2/dashboard/backend/app/models/motions.py](part_036.md#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/models/sensors.py](part_037.md#f-e08d624cba2869), [Booster_T2/dashboard/backend/app/robots/booster_t2/manipulation.py](part_038.md#f-24a7eb9c303fa0), [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_catalog.py](part_038.md#f-4983490160a7bd), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/robot_msg_convert.py](part_039.md#f-bf56eb6f27e318), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/manipulation.py](part_039.md#f-c29e30fc7763a8), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde), [Booster_T2/dashboard/backend/app/robots/unitree_r1/manipulation.py](part_040.md#f-de85983446ee93), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/robots/unitree_r1/sensors.py](part_040.md#f-4a2ee28d983b28), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/manipulation_fakes.py](part_044.md#f-72081d41a6b7ee), [Booster_T2/dashboard/backend/tests/perception_fixtures.py](part_044.md#f-6e3bcb554f7a39), [Booster_T2/dashboard/backend/tests/test_robot_state.py](part_048.md#f-a81d82669c311d), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575).
- Referenced by [Booster_T2/dashboard/backend/tests/test_ai_tasks.py](part_045.md#f-27791be354e15c).
- Definitions t2_cache L34, client L40, manip L48, request L54, code L58, motion_log L62, test_booster_catalog_is_its_sdk_end_effector_actions_only L69, test_booster_arm_state_is_its_arm_joints_and_hand_state_is_not_reported L89, test_no_fake_joint_values L102, test_stale_arm_state_is_stale_and_keeps_its_values L114, test_booster_without_its_motion_path_is_unavailable_without_controls L121, test_unitree_is_integration_pending_and_builds_nothing L130, test_the_two_robots_report_different_arm_capabilities L146, test_dry_run_is_validated_by_the_booster_motion_path_and_bound_to_it L158, test_booster_simulate_is_not_offered L171, test_physical_is_refused_by_the_stage22_policy L179, test_physical_on_an_offline_robot_is_refused_by_the_stage21_guard_first L191, test_active_is_refused_as_a_command_target L198, test_only_catalog_actions_reach_the_robot_path L206, test_unsupported_catalog_actions_are_not_requestable L215, test_request_body_is_strict L232, test_a_request_for_a_robot_that_is_not_active_is_refused_by_the_guard L240, test_a_robot_switch_sends_no_manipulation_request L249, test_simulate_through_a_path_that_offers_it L264, test_a_result_naming_another_robot_is_refused L281, test_no_perception_source_means_no_targets L293, test_targets_come_from_common_perception_detections L302, test_stale_perception_gives_stale_targets L313, _base L323, test_unsupported_robot_cannot_offer_controls L327, test_common_action_model_has_no_robot_specific_fields L338, _imports L354, test_manipulation_code_imports_no_vendor_sdk_or_perception_implementation L363, test_no_low_level_arm_command_path L372.

**Original source with line numbers**

```python
    1  """Stage 27: robot-neutral manipulation state, catalog from the adapter, requests through the Stage 21/22 guards."""
    2  
    3  from __future__ import annotations
    4  
    5  import ast
    6  from pathlib import Path
    7  
    8  import pytest
    9  from fastapi.testclient import TestClient
   10  from pydantic import ValidationError
   11  
   12  from app.config.settings import Settings
   13  from app.main import create_app
   14  from app.models.manipulation import ManipulationAction, ManipulationCommand, ManipulationRequest, ManipulationSnapshot
   15  from app.models.motions import MotionMode
   16  from app.models.sensors import SensorOrigin, SensorState
   17  from app.robots.booster_t2 import BoosterT2Adapter
   18  from app.robots.booster_t2.motion_catalog import MOTION_CATALOG
   19  from app.robots.booster_t2.ros import robot_msg_convert as conv
   20  from app.robots.manipulation import no_manipulation_snapshot
   21  from app.robots.registry import RobotRegistry
   22  from app.robots.unitree_r1 import UnitreeR1Adapter
   23  from tests.conftest import LOCAL, FakeRosFeed
   24  from tests.manipulation_fakes import FakeManipulatorPath, ManipulatingBooster
   25  from tests.perception_fixtures import PerceivingBooster, scenario
   26  from tests.test_robot_state import T, full_cache, low_state, put
   27  from tests.test_sensors import SpyFactory
   28  
   29  APP = Path(__file__).resolve().parents[1] / "app"
   30  MANIP_IDS = {a.id for a in MOTION_CATALOG if a.category in ("gripper", "dexterous_hand", "arms")}
   31  HAND = {"action_id": "hand_open_left", "mode": "dry_run"}
   32  
   33  
   34  def t2_cache(age_s=0.0):
   35      cache = full_cache(age_s=age_s)
   36      put(cache, T.low_state, conv.low_state_to_dict(low_state(temps=[40] * len(conv.T2_JOINT_NAMES))), age_s)
   37      return cache
   38  
   39  
   40  def client(booster=None, unitree=None, live=True, cache=None):
   41      feed = FakeRosFeed().robot_live() if live else FakeRosFeed()
   42      if cache is not None:
   43          feed.cache = cache
   44      registry = RobotRegistry([booster or BoosterT2Adapter(), unitree or UnitreeR1Adapter()])
   45      return TestClient(create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry), **LOCAL), feed
   46  
   47  
   48  def manip(c, robot="booster_t2") -> ManipulationSnapshot:
   49      r = c.get(f"/api/robots/{robot}/manipulation")
   50      assert r.status_code == 200, r.text
   51      return ManipulationSnapshot.model_validate(r.json())
   52  
   53  
   54  def request(c, robot="booster_t2", **body):
   55      return c.post(f"/api/robots/{robot}/manipulation/request", json={**HAND, **body})
   56  
   57  
   58  def code(response):
   59      return response.status_code, response.json()["detail"]["code"]
   60  
   61  
   62  def motion_log(c, robot="booster_t2"):
   63      return c.get(f"/api/robots/{robot}/motions/log").json()
   64  
   65  
   66  # ---- Booster: SDK end-effector actions, dry run; arm joints; no hand state -----------------------------
   67  
   68  
   69  def test_booster_catalog_is_its_sdk_end_effector_actions_only():
   70      c, _ = client(cache=t2_cache())
   71      with c:
   72          snap = manip(c)
   73      assert (snap.capability, snap.supported, snap.available) == ("available", True, True)
   74      assert {a.id for a in snap.actions} == MANIP_IDS  # from the adapter's catalog: nothing added, nothing else
   75      by_id = {a.id: a for a in snap.actions}
   76      assert (by_id["hand_open_left"].kind, by_id["hand_open_left"].effector, by_id["hand_open_left"].side) == ("open", "dexterous_hand", "left")
   77      assert (by_id["gripper_close_right"].kind, by_id["gripper_close_right"].effector) == ("close", "gripper")
   78      assert by_id["hand_grasp_right"].param == "closure"
   79      # Requestable: supported SDK calls, dry run only (not approved in the Booster action port: no simulation).
   80      assert all(by_id[a].modes == [MotionMode.DRY_RUN] for a in MANIP_IDS if a.startswith(("hand_open", "hand_close", "hand_grasp", "gripper")))
   81      # Not on T2 / excluded by policy: listed with the reason, no control.
   82      for unsupported in ("hand_ee_move", "dual_hand_ee_move", "hand_ee_stop", "upper_body_custom"):
   83          assert by_id[unsupported].modes == [] and by_id[unsupported].kind in ("cartesian", "stop", "custom")
   84      assert snap.commands == ManipulationCommand(supported=True, modes=[MotionMode.DRY_RUN], detail=snap.commands.detail)
   85      assert all(MotionMode.PHYSICAL not in a.modes for a in snap.actions)
   86      assert "no_simulation" in {i.code for i in snap.issues}
   87  
   88  
   89  def test_booster_arm_state_is_its_arm_joints_and_hand_state_is_not_reported():
   90      c, _ = client(cache=t2_cache())
   91      with c:
   92          snap = manip(c)
   93      assert [(a.key, a.side, a.state) for a in snap.arms] == [("arm:left", "left", SensorState.LIVE), ("arm:right", "right", SensorState.LIVE)]
   94      left = snap.arms[0].values.joints
   95      assert len(left) == 7 and all(j.group == "Left Arm" and j.name.startswith("left_") for j in left)
   96      assert snap.arms[0].source == T.low_state
   97      for hand in snap.hands:
   98          assert hand.state == SensorState.NOT_REPORTED and hand.values is None and "booster_hand_data" in hand.reason
   99      assert snap.activity.state == SensorState.NOT_REPORTED and snap.activity.values is None
  100  
  101  
  102  def test_no_fake_joint_values():
  103      c, _ = client(live=False)  # no robot data
  104      with c:
  105          snap = manip(c)
  106      assert all(a.state == SensorState.NO_DATA and a.values is None and not a.available for a in snap.arms)
  107      cache = full_cache()  # 3 motors: not the T2 layout, arm joints cannot be told apart
  108      c, _ = client(cache=cache)
  109      with c:
  110          snap = manip(c)
  111      assert snap.arms == [] and "layout not recognised" in snap.arms_reason
  112  
  113  
  114  def test_stale_arm_state_is_stale_and_keeps_its_values():
  115      c, _ = client(cache=t2_cache(age_s=5.0))
  116      with c:
  117          snap = manip(c)
  118      assert all(a.state == SensorState.STALE and a.available and a.freshness.stale for a in snap.arms)
  119  
  120  
  121  def test_booster_without_its_motion_path_is_unavailable_without_controls():
  122      snap = BoosterT2Adapter().manipulation_snapshot()  # not attached in this backend
  123      assert (snap.capability, snap.supported, snap.available) == ("unavailable", True, False)
  124      assert snap.actions == [] and not snap.commands.supported and snap.execution is None
  125  
  126  
  127  # ---- Unitree: integration pending, nothing built ---------------------------------------------------------
  128  
  129  
  130  def test_unitree_is_integration_pending_and_builds_nothing():
  131      factory = SpyFactory()
  132      c, feed = client(unitree=UnitreeR1Adapter(runtime_factory=factory))
  133      with c:
  134          snap = manip(c, "unitree_r1")
  135          assert code(request(c, "unitree_r1", action_id="shake_hand")) == (501, "CAPABILITY_UNSUPPORTED")
  136          assert code(request(c, "unitree_r1", action_id="wave_hand_continuous", mode="simulate")) == (501, "CAPABILITY_UNSUPPORTED")
  137          assert motion_log(c, "unitree_r1") == []
  138      assert (snap.capability, snap.supported, snap.available) == ("integration_pending", False, False)
  139      assert snap.actions == [] and "GetActionList" in snap.actions_reason
  140      assert snap.arms == [] and snap.hands == [] and not snap.commands.supported
  141      assert snap.activity.state == SensorState.INTEGRATION_PENDING and "rt/arm/action/state" in snap.activity.reason
  142      assert snap.extensions["unitree_r1"]["hardware_tested"] is False
  143      assert factory.calls == 0 and feed.published == []
  144  
  145  
  146  def test_the_two_robots_report_different_arm_capabilities():
  147      c, _ = client(cache=t2_cache())
  148      with c:
  149          booster, unitree = manip(c), manip(c, "unitree_r1")
  150      assert len(booster.arms) == 2 and booster.commands.supported
  151      assert unitree.arms == [] and not unitree.commands.supported
  152      assert booster.robot_id == "booster_t2" and unitree.robot_id == "unitree_r1"
  153  
  154  
  155  # ---- requests: dry run, simulate, physical, identity ---------------------------------------------------------
  156  
  157  
  158  def test_dry_run_is_validated_by_the_booster_motion_path_and_bound_to_it():
  159      c, feed = client()
  160      with c:
  161          record = request(c, request_id="m-1").json()
  162          assert (record["robot_id"], record["state"], record["backend"], record["physical"]) == ("booster_t2", "VALIDATED", "validation", False)
  163          assert record["request_id"] == "m-1" and record["action_id"] == "hand_open_left"
  164          assert manip(c).last_request.request_id == "m-1"
  165          assert manip(c, "unitree_r1").last_request is None  # never shown for another robot
  166          grasp = request(c, action_id="hand_grasp_left", closure=1.7).json()
  167          assert grasp["state"] == "REJECTED"  # the Booster path validates the closure
  168      assert feed.published == []
  169  
  170  
  171  def test_booster_simulate_is_not_offered():
  172      c, _ = client()
  173      with c:
  174          r = request(c, mode="simulate")
  175          assert code(r) == (409, "COMMAND_DISABLED") and r.json()["detail"]["details"]["reason"] == "mode_not_offered"
  176          assert motion_log(c) == []
  177  
  178  
  179  def test_physical_is_refused_by_the_stage22_policy():
  180      c, feed = client()
  181      with c:
  182          r = request(c, mode="physical")
  183          details = r.json()["detail"]["details"]
  184          assert code(r) == (409, "COMMAND_DISABLED") and details["reason"] == "physical_execution_disabled"
  185          # The policy's own refusal (not only the Booster action port's physical switch).
  186          assert details["hardware_acceptance"] == "NOT_ACCEPTED" and "policy_enabled" in details["missing"]
  187          assert motion_log(c) == []
  188      assert feed.published == []
  189  
  190  
  191  def test_physical_on_an_offline_robot_is_refused_by_the_stage21_guard_first():
  192      c, _ = client(live=False)
  193      with c:
  194          r = request(c, mode="physical")
  195          assert code(r) == (503, "RUNTIME_UNAVAILABLE") and r.json()["detail"]["details"]["reason"] == "robot_offline"
  196  
  197  
  198  def test_active_is_refused_as_a_command_target():
  199      c, _ = client()
  200      with c:
  201          assert c.get("/api/robots/active/manipulation").json()["robot_id"] == "booster_t2"  # reads may use it
  202          assert code(c.post("/api/robots/active/manipulation/request", json=HAND)) == (400, "EXPLICIT_ROBOT_REQUIRED")
  203  
  204  
  205  @pytest.mark.parametrize("action_id", ["mode_damping", "wave_hand", "ControlDexterousHand", "LowCmd", "upper_body_custom_x"])
  206  def test_only_catalog_actions_reach_the_robot_path(action_id):
  207      c, feed = client()
  208      with c:
  209          r = request(c, action_id=action_id)
  210          assert code(r) == (404, "NOT_FOUND") and r.json()["detail"]["details"]["reason"] == "not_in_manipulation_catalog"
  211          assert motion_log(c) == []
  212      assert feed.published == []
  213  
  214  
  215  def test_unsupported_catalog_actions_are_not_requestable():
  216      c, _ = client()
  217      with c:
  218          for action_id in ("hand_ee_move", "upper_body_custom"):
  219              r = request(c, action_id=action_id)
  220              assert code(r) == (409, "COMMAND_DISABLED") and r.json()["detail"]["details"]["offered"] == []
  221          assert motion_log(c) == []
  222  
  223  
  224  @pytest.mark.parametrize("body", [
  225      {"action_id": "hand_open_left"},  # mode is explicit
  226      {"action_id": "hand_open_left", "mode": "dry_run", "robot_id": "unitree_r1"},  # the robot is the URL
  227      {"action_id": "hand_open_left", "mode": "dry_run", "joints": [0.1, 0.2]},  # no joint command field
  228      {"action_id": "hand_open_left", "mode": "dry_run", "pose": {"frame": "base", "x": 0.3, "y": 0}},  # no Cartesian target
  229      {"action_id": "hand_open_left; rm -rf /", "mode": "dry_run"},
  230      {"action_id": "hand_open_left", "mode": "execute"},
  231  ])
  232  def test_request_body_is_strict(body):
  233      with pytest.raises(ValidationError):
  234          ManipulationRequest.model_validate(body)
  235      c, _ = client()
  236      with c:
  237          assert c.post("/api/robots/booster_t2/manipulation/request", json=body).status_code == 422
  238  
  239  
  240  def test_a_request_for_a_robot_that_is_not_active_is_refused_by_the_guard():
  241      c, feed = client()
  242      with c:
  243          assert c.post("/api/robots/active/unitree_r1").status_code == 200
  244          assert code(request(c)) == (409, "ROBOT_COMMAND_TARGET_MISMATCH")
  245          assert motion_log(c) == []
  246      assert feed.published == []
  247  
  248  
  249  def test_a_robot_switch_sends_no_manipulation_request():
  250      c, feed = client()
  251      with c:
  252          request(c, request_id="before")
  253          before = motion_log(c)
  254          assert c.post("/api/robots/active/unitree_r1").status_code == 200
  255          assert c.post("/api/robots/active/booster_t2").status_code == 200
  256          assert motion_log(c) == before and motion_log(c, "unitree_r1") == []
  257          assert manip(c).last_request.request_id == "before"  # still the Booster's own
  258      assert feed.published == []
  259  
  260  
  261  # ---- simulate through a software path double (no robot has one) ------------------------------------------------
  262  
  263  
  264  def test_simulate_through_a_path_that_offers_it():
  265      path = FakeManipulatorPath()
  266      c, _ = client(booster=ManipulatingBooster(path))
  267      with c:
  268          snap = manip(c)
  269          assert {a.id for a in snap.actions} == {"hand_open_left", "hand_close_left", "hand_grasp_left"}  # not mode_damping
  270          assert snap.commands.modes == [MotionMode.DRY_RUN, MotionMode.SIMULATE] and "no_simulation" not in {i.code for i in snap.issues}
  271          record = request(c, mode="simulate", request_id="sim-1").json()
  272          assert (record["state"], record["backend"], record["physical"]) == ("ACCEPTED", "simulation", False)
  273          assert path.dispatched == [("hand_open_left", MotionMode.SIMULATE)]
  274          # Same request id again: the same request, nothing dispatched twice (Stage 18 identity).
  275          assert request(c, mode="simulate", request_id="sim-1").json()["seq"] == record["seq"]
  276          assert code(request(c, mode="physical")) == (409, "COMMAND_DISABLED")
  277          assert code(request(c, action_id="mode_damping")) == (404, "NOT_FOUND")
  278      assert path.dispatched == [("hand_open_left", MotionMode.SIMULATE)]
  279  
  280  
  281  def test_a_result_naming_another_robot_is_refused():
  282      path = FakeManipulatorPath()
  283      path.report_robot = "unitree_r1"
  284      c, _ = client(booster=ManipulatingBooster(path))
  285      with c:
  286          r = request(c, mode="simulate")
  287          assert code(r) == (503, "CAPABILITY_UNAVAILABLE") and r.json()["detail"]["details"]["served"] == "unitree_r1"
  288  
  289  
  290  # ---- perception dependency --------------------------------------------------------------------------------------
  291  
  292  
  293  def test_no_perception_source_means_no_targets():
  294      c, _ = client()
  295      with c:
  296          booster, unitree = manip(c), manip(c, "unitree_r1")
  297      assert booster.targets.state == SensorState.NOT_REPORTED and booster.targets.values is None
  298      assert not booster.perception.available and "No object source" in booster.targets.reason
  299      assert unitree.targets.state == SensorState.UNSUPPORTED and unitree.targets.values is None
  300  
  301  
  302  def test_targets_come_from_common_perception_detections():
  303      c, _ = client(booster=PerceivingBooster(perception_source=scenario("one_detection")))
  304      with c:
  305          snap = manip(c)
  306      assert snap.perception.available and snap.targets.state == SensorState.LIVE and snap.targets.origin == SensorOrigin.MOCK
  307      [target] = snap.targets.values.targets
  308      assert (target.id, target.label, target.confidence, target.source) == ("1", "person", 0.5, "fixture:/perception/frame")
  309      assert target.pose is None and target.bbox is not None  # a 2D detection carries no pose: none invented
  310      assert "class_id" not in target.model_dump_json()  # detector internals stay in perception
  311  
  312  
  313  def test_stale_perception_gives_stale_targets():
  314      c, _ = client(booster=PerceivingBooster(perception_source=scenario("stale_frame")))
  315      with c:
  316          snap = manip(c)
  317      assert snap.targets.state == SensorState.STALE and snap.targets.freshness.stale
  318  
  319  
  320  # ---- model honesty ---------------------------------------------------------------------------------------------
  321  
  322  
  323  def _base(**changes):
  324      return {**no_manipulation_snapshot("booster_t2", "unsupported", "none", None).model_dump(), **changes}
  325  
  326  
  327  def test_unsupported_robot_cannot_offer_controls():
  328      action = ManipulationAction(id="x", label="X", kind="open", effector="hand", availability="DRY_RUN",
  329                                  availability_detail="", modes=[MotionMode.DRY_RUN])
  330      with pytest.raises(ValidationError):
  331          ManipulationSnapshot.model_validate(_base(actions=[action.model_dump()]))
  332      with pytest.raises(ValidationError):
  333          ManipulationSnapshot.model_validate(_base(commands={"supported": True, "modes": ["dry_run"], "detail": ""}))
  334      with pytest.raises(ValidationError):
  335          ManipulationSnapshot.model_validate(_base(supported=True))
  336  
  337  
  338  def test_common_action_model_has_no_robot_specific_fields():
  339      fields = set(ManipulationAction.model_fields)
  340      assert not fields & {"sdk_call", "t2_support", "section", "fsm_id", "api_id", "task_id", "joint", "joints", "motor"}
  341      c, _ = client()
  342      with c:
  343          action = next(a for a in manip(c).actions if a.id == "hand_open_left")
  344      assert action.extensions["sdk_call"].startswith("ControlDexterousHand")  # Booster facts stay in extensions
  345  
  346  
  347  # ---- architecture --------------------------------------------------------------------------------------------------
  348  
  349  COMMON = ("models/manipulation.py", "robots/manipulation.py", "services/manipulation_service.py")
  350  ROBOT_SIDE = ("robots/booster_t2/manipulation.py", "robots/unitree_r1/manipulation.py")
  351  VENDOR = ("booster_robotics_sdk", "unitree_sdk2py", "rclpy", "booster_interface", "unitree_r1.", "booster_t2_actions", "cyclonedds")
  352  
  353  
  354  def _imports(rel):
  355      tree = ast.parse((APP / rel).read_text(encoding="utf-8"))
  356      for node in ast.walk(tree):
  357          if isinstance(node, ast.Import):
  358              yield from (a.name for a in node.names)
  359          elif isinstance(node, ast.ImportFrom) and node.module:
  360              yield node.module
  361  
  362  
  363  def test_manipulation_code_imports_no_vendor_sdk_or_perception_implementation():
  364      for rel in COMMON + ROBOT_SIDE:
  365          for name in _imports(rel):
  366              assert not name.startswith(VENDOR), f"{rel} imports {name}"
  367              assert name not in ("app.robots.perception", "app.robots.booster_t2.perception"), f"{rel} imports {name}"
  368      for rel in COMMON:
  369          assert not [n for n in _imports(rel) if n.startswith(("app.robots.booster_t2", "app.robots.unitree_r1"))], rel
  370  
  371  
  372  def test_no_low_level_arm_command_path():
  373      """No joint / motor / Cartesian / trajectory command, IK or controller in manipulation code."""
  374      banned = ("LowCmd", "lowcmd", "set_joint", "joint_command", "motor_cmd", "arm_sdk", "inverse_kinematics", "solve_ik",
  375                "trajectory_planner", "servo", "ExecuteAction", "StopCustomAction", "MoveHandEndEffector(")
  376      for rel in COMMON + ROBOT_SIDE:
  377          code_only = "\n".join(line for line in (APP / rel).read_text(encoding="utf-8").splitlines() if not line.strip().startswith("#"))
  378          tree = ast.parse(code_only)
  379          names = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)} | {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)}
  380          calls = {getattr(n.func, "attr", getattr(n.func, "id", "")) for n in ast.walk(tree) if isinstance(n, ast.Call)}
  381          assert not [b for b in banned if b in names | calls], rel
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 27: robot-neutral manipulation state, catalog from the adapter, requests through the Stage 21/22 guards.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from pydantic import ValidationError | Python import | from pydantic import ValidationError | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from app.models.manipulation import ManipulationAction, ManipulationCommand, ManipulationRequest, ManipulationSnapshot | Python import | from app.models.manipulation import ManipulationAction, ManipulationCommand, ManipulationRequest, ManipulationSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from app.models.motions import MotionMode | Python import | from app.models.motions import MotionMode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.models.sensors import SensorOrigin, SensorState | Python import | from app.models.sensors import SensorOrigin, SensorState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.robots.booster_t2.motion_catalog import MOTION_CATALOG | Python import | from app.robots.booster_t2.motion_catalog import MOTION_CATALOG | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.robots.booster_t2.ros import robot_msg_convert as conv | Python import | from app.robots.booster_t2.ros import robot_msg_convert as conv | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from app.robots.manipulation import no_manipulation_snapshot | Python import | from app.robots.manipulation import no_manipulation_snapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.robots.unitree_r1 import UnitreeR1Adapter | Python import | from app.robots.unitree_r1 import UnitreeR1Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from tests.conftest import LOCAL, FakeRosFeed | Python import | from tests.conftest import LOCAL, FakeRosFeed | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from tests.manipulation_fakes import FakeManipulatorPath, ManipulatingBooster | Python import | from tests.manipulation_fakes import FakeManipulatorPath, ManipulatingBooster | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from tests.perception_fixtures import PerceivingBooster, scenario | Python import | from tests.perception_fixtures import PerceivingBooster, scenario | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from tests.test_robot_state import T, full_cache, low_state, put | Python import | from tests.test_robot_state import T, full_cache, low_state, put | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from tests.test_sensors import SpyFactory | Python import | from tests.test_sensors import SpyFactory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | APP = Path(__file__).resolve().parents[1] / "app" | Assignment / annotation | Updates APP from Path(__file__).resolve().parents[1] / 'app'. | Evaluated in module / file scope; state changes may affect later calls. | APP |
| 30 | MANIP_IDS = {a.id for a in MOTION_CATALOG if a.category in ("gripper", "dexterous_hand", "arms")} | Assignment / annotation | Updates MANIP_IDS from {a.id for a in MOTION_CATALOG if a.category in ('gripper', 'dexterous_hand', 'arms')}. | Evaluated in module / file scope; state changes may affect later calls. | MANIP_IDS |
| 31 | HAND = {"action_id": "hand_open_left", "mode": "dry_run"} | Assignment / annotation | Updates HAND from {'action_id': 'hand_open_left', 'mode': 'dry_run'}. | Evaluated in module / file scope; state changes may affect later calls. | HAND |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | def t2_cache(age_s=0.0): | Function definition | Binds t2_cache with arguments age_s=0.0 . | Defines the callable during module or class initialization; body runs on invocation. | t2_cache |
| 35 | cache = full_cache(age_s=age_s) | Assignment / annotation | Updates cache from full_cache(age_s=age_s). | Evaluated in t2_cache; state changes may affect later calls. | cache |
| 36 | put(cache, T.low_state, conv.low_state_to_dict(low_state(temps=[40] * len(conv.T2_JOINT_NAMES))), age_s) | Function or method call | Applies put to cache, T.low_state, conv.low_state_to_dict(low_state(temps=[40] * len(conv.T2_JOINT_NAMES))), age_s. | Runs when t2_cache reaches the expression. | put |
| 37 | return cache | Return | Exits with cache. | Control and any result return to the caller. | Caller |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | def client(booster=None, unitree=None, live=True, cache=None): | Function definition | Binds client with arguments booster=None, unitree=None, live=True, cache=None . | Defines the callable during module or class initialization; body runs on invocation. | client |
| 41 | feed = FakeRosFeed().robot_live() if live else FakeRosFeed() | Assignment / annotation | Updates feed from FakeRosFeed().robot_live() if live else FakeRosFeed(). | Evaluated in client; state changes may affect later calls. | feed |
| 42 | if cache is not None: | Conditional | Checks cache is not None. | Only the matching branch executes in client. | Branch body |
| 43 | feed.cache = cache | Assignment / annotation | Updates feed.cache from cache. | Evaluated in client; state changes may affect later calls. | feed.cache |
| 44 | registry = RobotRegistry([booster or BoosterT2Adapter(), unitree or UnitreeR1Adapter()]) | Assignment / annotation | Updates registry from RobotRegistry([booster or BoosterT2Adapter(), unitree or UnitreeR1Adapter()]). | Evaluated in client; state changes may affect later calls. | registry |
| 45 | return TestClient(create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry), **LOCAL), feed | Return | Exits with (TestClient(create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry), **LOCAL), feed). | Control and any result return to the caller. | Caller |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | def manip(c, robot="booster_t2") -&gt; ManipulationSnapshot: | Function definition | Binds manip with arguments c, robot='booster_t2' . | Defines the callable during module or class initialization; body runs on invocation. | manip |
| 49 | r = c.get(f"/api/robots/{robot}/manipulation") | Assignment / annotation | Updates r from c.get(f'/api/robots/{robot}/manipulation'). | Evaluated in manip; state changes may affect later calls. | r |
| 50 | assert r.status_code == 200, r.text | Assertion | Checks r.status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 51 | return ManipulationSnapshot.model_validate(r.json()) | Return | Exits with ManipulationSnapshot.model_validate(r.json()). | Control and any result return to the caller. | Caller |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | def request(c, robot="booster_t2", **body): | Function definition | Binds request with arguments c, robot='booster_t2', **body . | Defines the callable during module or class initialization; body runs on invocation. | request |
| 55 | return c.post(f"/api/robots/{robot}/manipulation/request", json={**HAND, **body}) | Return | Exits with c.post(f'/api/robots/{robot}/manipulation/request', json={**HAND, **body}). | Control and any result return to the caller. | Caller |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | def code(response): | Function definition | Binds code with arguments response . | Defines the callable during module or class initialization; body runs on invocation. | code |
| 59 | return response.status_code, response.json()["detail"]["code"] | Return | Exits with (response.status_code, response.json()['detail']['code']). | Control and any result return to the caller. | Caller |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | def motion_log(c, robot="booster_t2"): | Function definition | Binds motion_log with arguments c, robot='booster_t2' . | Defines the callable during module or class initialization; body runs on invocation. | motion_log |
| 63 | return c.get(f"/api/robots/{robot}/motions/log").json() | Return | Exits with c.get(f'/api/robots/{robot}/motions/log').json(). | Control and any result return to the caller. | Caller |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | # ---- Booster: SDK end-effector actions, dry run; arm joints; no hand state ----------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | def test_booster_catalog_is_its_sdk_end_effector_actions_only(): | Function definition | Binds test_booster_catalog_is_its_sdk_end_effector_actions_only with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_catalog_is_its_sdk_end_effector_actions_only |
| 70 | c, _ = client(cache=t2_cache()) | Assignment / annotation | Updates (c, _) from client(cache=t2_cache()). | Evaluated in test_booster_catalog_is_its_sdk_end_effector_actions_only; state changes may affect later calls. | (c, _) |
| 71 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 72 | snap = manip(c) | Assignment / annotation | Updates snap from manip(c). | Evaluated in test_booster_catalog_is_its_sdk_end_effector_actions_only; state changes may affect later calls. | snap |
| 73 | assert (snap.capability, snap.supported, snap.available) == ("available", True, True) | Assertion | Checks (snap.capability, snap.supported, snap.available) == ('available', True, True). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 74 | assert {a.id for a in snap.actions} == MANIP_IDS  # from the adapter's catalog: nothing added, nothing else | Assertion | Checks {a.id for a in snap.actions} == MANIP_IDS. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 75 | by_id = {a.id: a for a in snap.actions} | Assignment / annotation | Updates by_id from {a.id: a for a in snap.actions}. | Evaluated in test_booster_catalog_is_its_sdk_end_effector_actions_only; state changes may affect later calls. | by_id |
| 76 | assert (by_id["hand_open_left"].kind, by_id["hand_open_left"].effector, by_id["hand_open_left"].side) == ("open", "dexterous_hand", "left") | Assertion | Checks (by_id['hand_open_left'].kind, by_id['hand_open_left'].effector, by_id['hand_open_left'].side) == ('open', 'dexterous_hand', 'left'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 77 | assert (by_id["gripper_close_right"].kind, by_id["gripper_close_right"].effector) == ("close", "gripper") | Assertion | Checks (by_id['gripper_close_right'].kind, by_id['gripper_close_right'].effector) == ('close', 'gripper'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 78 | assert by_id["hand_grasp_right"].param == "closure" | Assertion | Checks by_id['hand_grasp_right'].param == 'closure'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 79 | # Requestable: supported SDK calls, dry run only (not approved in the Booster action port: no simulation). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 80 | assert all(by_id[a].modes == [MotionMode.DRY_RUN] for a in MANIP_IDS if a.startswith(("hand_open", "hand_close", "hand_grasp", "gripper"))) | Assertion | Checks all((by_id[a].modes == [MotionMode.DRY_RUN] for a in MANIP_IDS if a.startswith(('hand_open', 'hand_close', 'hand_grasp', 'gripper')))). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 81 | # Not on T2 / excluded by policy: listed with the reason, no control. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 | for unsupported in ("hand_ee_move", "dual_hand_ee_move", "hand_ee_stop", "upper_body_custom"): | Iteration | Binds unsupported for members of ('hand_ee_move', 'dual_hand_ee_move', 'hand_ee_stop', 'upper_body_custom'). | Repeats the enclosed operations in test_booster_catalog_is_its_sdk_end_effector_actions_only. | Loop body |
| 83 | assert by_id[unsupported].modes == [] and by_id[unsupported].kind in ("cartesian", "stop", "custom") | Assertion | Checks by_id[unsupported].modes == [] and by_id[unsupported].kind in ('cartesian', 'stop', 'custom'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 84 | assert snap.commands == ManipulationCommand(supported=True, modes=[MotionMode.DRY_RUN], detail=snap.commands.detail) | Assertion | Checks snap.commands == ManipulationCommand(supported=True, modes=[MotionMode.DRY_RUN], detail=snap.commands.detail). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 85 | assert all(MotionMode.PHYSICAL not in a.modes for a in snap.actions) | Assertion | Checks all((MotionMode.PHYSICAL not in a.modes for a in snap.actions)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 86 | assert "no_simulation" in {i.code for i in snap.issues} | Assertion | Checks 'no_simulation' in {i.code for i in snap.issues}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | def test_booster_arm_state_is_its_arm_joints_and_hand_state_is_not_reported(): | Function definition | Binds test_booster_arm_state_is_its_arm_joints_and_hand_state_is_not_reported with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_arm_state_is_its_arm_joints_and_hand_state_is_not_reported |
| 90 | c, _ = client(cache=t2_cache()) | Assignment / annotation | Updates (c, _) from client(cache=t2_cache()). | Evaluated in test_booster_arm_state_is_its_arm_joints_and_hand_state_is_not_reported; state changes may affect later calls. | (c, _) |
| 91 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 92 | snap = manip(c) | Assignment / annotation | Updates snap from manip(c). | Evaluated in test_booster_arm_state_is_its_arm_joints_and_hand_state_is_not_reported; state changes may affect later calls. | snap |
| 93 | assert [(a.key, a.side, a.state) for a in snap.arms] == [("arm:left", "left", SensorState.LIVE), ("arm:right", "right", SensorState.LIVE)] | Assertion | Checks [(a.key, a.side, a.state) for a in snap.arms] == [('arm:left', 'left', SensorState.LIVE), ('arm:right', 'right', SensorState.LIVE)]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 94 | left = snap.arms[0].values.joints | Assignment / annotation | Updates left from snap.arms[0].values.joints. | Evaluated in test_booster_arm_state_is_its_arm_joints_and_hand_state_is_not_reported; state changes may affect later calls. | left |
| 95 | assert len(left) == 7 and all(j.group == "Left Arm" and j.name.startswith("left_") for j in left) | Assertion | Checks len(left) == 7 and all((j.group == 'Left Arm' and j.name.startswith('left_') for j in left)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 96 | assert snap.arms[0].source == T.low_state | Assertion | Checks snap.arms[0].source == T.low_state. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 97 | for hand in snap.hands: | Iteration | Binds hand for members of snap.hands. | Repeats the enclosed operations in test_booster_arm_state_is_its_arm_joints_and_hand_state_is_not_reported. | Loop body |
| 98 | assert hand.state == SensorState.NOT_REPORTED and hand.values is None and "booster_hand_data" in hand.reason | Assertion | Checks hand.state == SensorState.NOT_REPORTED and hand.values is None and ('booster_hand_data' in hand.reason). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 99 | assert snap.activity.state == SensorState.NOT_REPORTED and snap.activity.values is None | Assertion | Checks snap.activity.state == SensorState.NOT_REPORTED and snap.activity.values is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | def test_no_fake_joint_values(): | Function definition | Binds test_no_fake_joint_values with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_no_fake_joint_values |
| 103 | c, _ = client(live=False)  # no robot data | Assignment / annotation | Updates (c, _) from client(live=False). | Evaluated in test_no_fake_joint_values; state changes may affect later calls. | (c, _) |
| 104 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 105 | snap = manip(c) | Assignment / annotation | Updates snap from manip(c). | Evaluated in test_no_fake_joint_values; state changes may affect later calls. | snap |
| 106 | assert all(a.state == SensorState.NO_DATA and a.values is None and not a.available for a in snap.arms) | Assertion | Checks all((a.state == SensorState.NO_DATA and a.values is None and (not a.available) for a in snap.arms)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 107 | cache = full_cache()  # 3 motors: not the T2 layout, arm joints cannot be told apart | Assignment / annotation | Updates cache from full_cache(). | Evaluated in test_no_fake_joint_values; state changes may affect later calls. | cache |
| 108 | c, _ = client(cache=cache) | Assignment / annotation | Updates (c, _) from client(cache=cache). | Evaluated in test_no_fake_joint_values; state changes may affect later calls. | (c, _) |
| 109 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 110 | snap = manip(c) | Assignment / annotation | Updates snap from manip(c). | Evaluated in test_no_fake_joint_values; state changes may affect later calls. | snap |
| 111 | assert snap.arms == [] and "layout not recognised" in snap.arms_reason | Assertion | Checks snap.arms == [] and 'layout not recognised' in snap.arms_reason. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | def test_stale_arm_state_is_stale_and_keeps_its_values(): | Function definition | Binds test_stale_arm_state_is_stale_and_keeps_its_values with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_stale_arm_state_is_stale_and_keeps_its_values |
| 115 | c, _ = client(cache=t2_cache(age_s=5.0)) | Assignment / annotation | Updates (c, _) from client(cache=t2_cache(age_s=5.0)). | Evaluated in test_stale_arm_state_is_stale_and_keeps_its_values; state changes may affect later calls. | (c, _) |
| 116 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 117 | snap = manip(c) | Assignment / annotation | Updates snap from manip(c). | Evaluated in test_stale_arm_state_is_stale_and_keeps_its_values; state changes may affect later calls. | snap |
| 118 | assert all(a.state == SensorState.STALE and a.available and a.freshness.stale for a in snap.arms) | Assertion | Checks all((a.state == SensorState.STALE and a.available and a.freshness.stale for a in snap.arms)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | def test_booster_without_its_motion_path_is_unavailable_without_controls(): | Function definition | Binds test_booster_without_its_motion_path_is_unavailable_without_controls with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_without_its_motion_path_is_unavailable_without_controls |
| 122 | snap = BoosterT2Adapter().manipulation_snapshot()  # not attached in this backend | Assignment / annotation | Updates snap from BoosterT2Adapter().manipulation_snapshot(). | Evaluated in test_booster_without_its_motion_path_is_unavailable_without_controls; state changes may affect later calls. | snap |
| 123 | assert (snap.capability, snap.supported, snap.available) == ("unavailable", True, False) | Assertion | Checks (snap.capability, snap.supported, snap.available) == ('unavailable', True, False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 124 | assert snap.actions == [] and not snap.commands.supported and snap.execution is None | Assertion | Checks snap.actions == [] and (not snap.commands.supported) and (snap.execution is None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | # ---- Unitree: integration pending, nothing built --------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | def test_unitree_is_integration_pending_and_builds_nothing(): | Function definition | Binds test_unitree_is_integration_pending_and_builds_nothing with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_is_integration_pending_and_builds_nothing |
| 131 | factory = SpyFactory() | Assignment / annotation | Updates factory from SpyFactory(). | Evaluated in test_unitree_is_integration_pending_and_builds_nothing; state changes may affect later calls. | factory |
| 132 | c, feed = client(unitree=UnitreeR1Adapter(runtime_factory=factory)) | Assignment / annotation | Updates (c, feed) from client(unitree=UnitreeR1Adapter(runtime_factory=factory)). | Evaluated in test_unitree_is_integration_pending_and_builds_nothing; state changes may affect later calls. | (c, feed) |
| 133 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 134 | snap = manip(c, "unitree_r1") | Assignment / annotation | Updates snap from manip(c, 'unitree_r1'). | Evaluated in test_unitree_is_integration_pending_and_builds_nothing; state changes may affect later calls. | snap |
| 135 | assert code(request(c, "unitree_r1", action_id="shake_hand")) == (501, "CAPABILITY_UNSUPPORTED") | Assertion | Checks code(request(c, 'unitree_r1', action_id='shake_hand')) == (501, 'CAPABILITY_UNSUPPORTED'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 136 | assert code(request(c, "unitree_r1", action_id="wave_hand_continuous", mode="simulate")) == (501, "CAPABILITY_UNSUPPORTED") | Assertion | Checks code(request(c, 'unitree_r1', action_id='wave_hand_continuous', mode='simulate')) == (501, 'CAPABILITY_UNSUPPORTED'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 137 | assert motion_log(c, "unitree_r1") == [] | Assertion | Checks motion_log(c, 'unitree_r1') == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 138 | assert (snap.capability, snap.supported, snap.available) == ("integration_pending", False, False) | Assertion | Checks (snap.capability, snap.supported, snap.available) == ('integration_pending', False, False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 139 | assert snap.actions == [] and "GetActionList" in snap.actions_reason | Assertion | Checks snap.actions == [] and 'GetActionList' in snap.actions_reason. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 140 | assert snap.arms == [] and snap.hands == [] and not snap.commands.supported | Assertion | Checks snap.arms == [] and snap.hands == [] and (not snap.commands.supported). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 141 | assert snap.activity.state == SensorState.INTEGRATION_PENDING and "rt/arm/action/state" in snap.activity.reason | Assertion | Checks snap.activity.state == SensorState.INTEGRATION_PENDING and 'rt/arm/action/state' in snap.activity.reason. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 142 | assert snap.extensions["unitree_r1"]["hardware_tested"] is False | Assertion | Checks snap.extensions['unitree_r1']['hardware_tested'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 143 | assert factory.calls == 0 and feed.published == [] | Assertion | Checks factory.calls == 0 and feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | def test_the_two_robots_report_different_arm_capabilities(): | Function definition | Binds test_the_two_robots_report_different_arm_capabilities with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_two_robots_report_different_arm_capabilities |
| 147 | c, _ = client(cache=t2_cache()) | Assignment / annotation | Updates (c, _) from client(cache=t2_cache()). | Evaluated in test_the_two_robots_report_different_arm_capabilities; state changes may affect later calls. | (c, _) |
| 148 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 149 | booster, unitree = manip(c), manip(c, "unitree_r1") | Assignment / annotation | Updates (booster, unitree) from (manip(c), manip(c, 'unitree_r1')). | Evaluated in test_the_two_robots_report_different_arm_capabilities; state changes may affect later calls. | (booster, unitree) |
| 150 | assert len(booster.arms) == 2 and booster.commands.supported | Assertion | Checks len(booster.arms) == 2 and booster.commands.supported. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 151 | assert unitree.arms == [] and not unitree.commands.supported | Assertion | Checks unitree.arms == [] and (not unitree.commands.supported). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 152 | assert booster.robot_id == "booster_t2" and unitree.robot_id == "unitree_r1" | Assertion | Checks booster.robot_id == 'booster_t2' and unitree.robot_id == 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | # ---- requests: dry run, simulate, physical, identity --------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | def test_dry_run_is_validated_by_the_booster_motion_path_and_bound_to_it(): | Function definition | Binds test_dry_run_is_validated_by_the_booster_motion_path_and_bound_to_it with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_dry_run_is_validated_by_the_booster_motion_path_and_bound_to_it |
| 159 | c, feed = client() | Assignment / annotation | Updates (c, feed) from client(). | Evaluated in test_dry_run_is_validated_by_the_booster_motion_path_and_bound_to_it; state changes may affect later calls. | (c, feed) |
| 160 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 161 | record = request(c, request_id="m-1").json() | Assignment / annotation | Updates record from request(c, request_id='m-1').json(). | Evaluated in test_dry_run_is_validated_by_the_booster_motion_path_and_bound_to_it; state changes may affect later calls. | record |
| 162 | assert (record["robot_id"], record["state"], record["backend"], record["physical"]) == ("booster_t2", "VALIDATED", "validation", False) | Assertion | Checks (record['robot_id'], record['state'], record['backend'], record['physical']) == ('booster_t2', 'VALIDATED', 'validation', False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 163 | assert record["request_id"] == "m-1" and record["action_id"] == "hand_open_left" | Assertion | Checks record['request_id'] == 'm-1' and record['action_id'] == 'hand_open_left'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 164 | assert manip(c).last_request.request_id == "m-1" | Assertion | Checks manip(c).last_request.request_id == 'm-1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 165 | assert manip(c, "unitree_r1").last_request is None  # never shown for another robot | Assertion | Checks manip(c, 'unitree_r1').last_request is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 166 | grasp = request(c, action_id="hand_grasp_left", closure=1.7).json() | Assignment / annotation | Updates grasp from request(c, action_id='hand_grasp_left', closure=1.7).json(). | Evaluated in test_dry_run_is_validated_by_the_booster_motion_path_and_bound_to_it; state changes may affect later calls. | grasp |
| 167 | assert grasp["state"] == "REJECTED"  # the Booster path validates the closure | Assertion | Checks grasp['state'] == 'REJECTED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 168 | assert feed.published == [] | Assertion | Checks feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | def test_booster_simulate_is_not_offered(): | Function definition | Binds test_booster_simulate_is_not_offered with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_simulate_is_not_offered |
| 172 | c, _ = client() | Assignment / annotation | Updates (c, _) from client(). | Evaluated in test_booster_simulate_is_not_offered; state changes may affect later calls. | (c, _) |
| 173 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 174 | r = request(c, mode="simulate") | Assignment / annotation | Updates r from request(c, mode='simulate'). | Evaluated in test_booster_simulate_is_not_offered; state changes may affect later calls. | r |
| 175 | assert code(r) == (409, "COMMAND_DISABLED") and r.json()["detail"]["details"]["reason"] == "mode_not_offered" | Assertion | Checks code(r) == (409, 'COMMAND_DISABLED') and r.json()['detail']['details']['reason'] == 'mode_not_offered'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 176 | assert motion_log(c) == [] | Assertion | Checks motion_log(c) == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | def test_physical_is_refused_by_the_stage22_policy(): | Function definition | Binds test_physical_is_refused_by_the_stage22_policy with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_physical_is_refused_by_the_stage22_policy |
| 180 | c, feed = client() | Assignment / annotation | Updates (c, feed) from client(). | Evaluated in test_physical_is_refused_by_the_stage22_policy; state changes may affect later calls. | (c, feed) |
| 181 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 182 | r = request(c, mode="physical") | Assignment / annotation | Updates r from request(c, mode='physical'). | Evaluated in test_physical_is_refused_by_the_stage22_policy; state changes may affect later calls. | r |
| 183 | details = r.json()["detail"]["details"] | Assignment / annotation | Updates details from r.json()['detail']['details']. | Evaluated in test_physical_is_refused_by_the_stage22_policy; state changes may affect later calls. | details |
| 184 | assert code(r) == (409, "COMMAND_DISABLED") and details["reason"] == "physical_execution_disabled" | Assertion | Checks code(r) == (409, 'COMMAND_DISABLED') and details['reason'] == 'physical_execution_disabled'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 185 | # The policy's own refusal (not only the Booster action port's physical switch). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 186 | assert details["hardware_acceptance"] == "NOT_ACCEPTED" and "policy_enabled" in details["missing"] | Assertion | Checks details['hardware_acceptance'] == 'NOT_ACCEPTED' and 'policy_enabled' in details['missing']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 187 | assert motion_log(c) == [] | Assertion | Checks motion_log(c) == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 188 | assert feed.published == [] | Assertion | Checks feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 191 | def test_physical_on_an_offline_robot_is_refused_by_the_stage21_guard_first(): | Function definition | Binds test_physical_on_an_offline_robot_is_refused_by_the_stage21_guard_first with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_physical_on_an_offline_robot_is_refused_by_the_stage21_guard_first |
| 192 | c, _ = client(live=False) | Assignment / annotation | Updates (c, _) from client(live=False). | Evaluated in test_physical_on_an_offline_robot_is_refused_by_the_stage21_guard_first; state changes may affect later calls. | (c, _) |
| 193 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 194 | r = request(c, mode="physical") | Assignment / annotation | Updates r from request(c, mode='physical'). | Evaluated in test_physical_on_an_offline_robot_is_refused_by_the_stage21_guard_first; state changes may affect later calls. | r |
| 195 | assert code(r) == (503, "RUNTIME_UNAVAILABLE") and r.json()["detail"]["details"]["reason"] == "robot_offline" | Assertion | Checks code(r) == (503, 'RUNTIME_UNAVAILABLE') and r.json()['detail']['details']['reason'] == 'robot_offline'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | def test_active_is_refused_as_a_command_target(): | Function definition | Binds test_active_is_refused_as_a_command_target with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_active_is_refused_as_a_command_target |
| 199 | c, _ = client() | Assignment / annotation | Updates (c, _) from client(). | Evaluated in test_active_is_refused_as_a_command_target; state changes may affect later calls. | (c, _) |
| 200 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 201 | assert c.get("/api/robots/active/manipulation").json()["robot_id"] == "booster_t2"  # reads may use it | Assertion | Checks c.get('/api/robots/active/manipulation').json()['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 202 | assert code(c.post("/api/robots/active/manipulation/request", json=HAND)) == (400, "EXPLICIT_ROBOT_REQUIRED") | Assertion | Checks code(c.post('/api/robots/active/manipulation/request', json=HAND)) == (400, 'EXPLICIT_ROBOT_REQUIRED'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | @pytest.mark.parametrize("action_id", ["mode_damping", "wave_hand", "ControlDexterousHand", "LowCmd", "upper_body_custom_x"]) | Function or method call | Applies pytest.mark.parametrize to 'action_id', ['mode_damping', 'wave_hand', 'ControlDexterousHand', 'LowCmd', 'upper_body_custom_x']. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 206 | def test_only_catalog_actions_reach_the_robot_path(action_id): | Function definition | Binds test_only_catalog_actions_reach_the_robot_path with arguments action_id . | Defines the callable during module or class initialization; body runs on invocation. | test_only_catalog_actions_reach_the_robot_path |
| 207 | c, feed = client() | Assignment / annotation | Updates (c, feed) from client(). | Evaluated in test_only_catalog_actions_reach_the_robot_path; state changes may affect later calls. | (c, feed) |
| 208 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 209 | r = request(c, action_id=action_id) | Assignment / annotation | Updates r from request(c, action_id=action_id). | Evaluated in test_only_catalog_actions_reach_the_robot_path; state changes may affect later calls. | r |
| 210 | assert code(r) == (404, "NOT_FOUND") and r.json()["detail"]["details"]["reason"] == "not_in_manipulation_catalog" | Assertion | Checks code(r) == (404, 'NOT_FOUND') and r.json()['detail']['details']['reason'] == 'not_in_manipulation_catalog'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 211 | assert motion_log(c) == [] | Assertion | Checks motion_log(c) == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 212 | assert feed.published == [] | Assertion | Checks feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 | def test_unsupported_catalog_actions_are_not_requestable(): | Function definition | Binds test_unsupported_catalog_actions_are_not_requestable with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unsupported_catalog_actions_are_not_requestable |
| 216 | c, _ = client() | Assignment / annotation | Updates (c, _) from client(). | Evaluated in test_unsupported_catalog_actions_are_not_requestable; state changes may affect later calls. | (c, _) |
| 217 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 218 | for action_id in ("hand_ee_move", "upper_body_custom"): | Iteration | Binds action_id for members of ('hand_ee_move', 'upper_body_custom'). | Repeats the enclosed operations in test_unsupported_catalog_actions_are_not_requestable. | Loop body |
| 219 | r = request(c, action_id=action_id) | Assignment / annotation | Updates r from request(c, action_id=action_id). | Evaluated in test_unsupported_catalog_actions_are_not_requestable; state changes may affect later calls. | r |
| 220 | assert code(r) == (409, "COMMAND_DISABLED") and r.json()["detail"]["details"]["offered"] == [] | Assertion | Checks code(r) == (409, 'COMMAND_DISABLED') and r.json()['detail']['details']['offered'] == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 221 | assert motion_log(c) == [] | Assertion | Checks motion_log(c) == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | @pytest.mark.parametrize("body", [ | Function or method call | Applies pytest.mark.parametrize to 'body', [{'action_id': 'hand_open_left'}, {'action_id': 'hand_open_left', 'mode': 'dry_run', 'robot_id': 'unitree_r1'}, {'action_id': 'hand_open…. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 225 | {"action_id": "hand_open_left"},  # mode is explicit | Statement / continuation | Contributes {"action_id": "hand_open_left"}, # mode is explicit to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | {"action_id": "hand_open_left", "mode": "dry_run", "robot_id": "unitree_r1"},  # the robot is the URL | Statement / continuation | Contributes {"action_id": "hand_open_left", "mode": "dry_run", "robot_id": "unitree_r1"}, # the robot is the URL to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | {"action_id": "hand_open_left", "mode": "dry_run", "joints": [0.1, 0.2]},  # no joint command field | Statement / continuation | Contributes {"action_id": "hand_open_left", "mode": "dry_run", "joints": [0.1, 0.2]}, # no joint command field to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | {"action_id": "hand_open_left", "mode": "dry_run", "pose": {"frame": "base", "x": 0.3, "y": 0}},  # no Cartesian target | Statement / continuation | Contributes {"action_id": "hand_open_left", "mode": "dry_run", "pose": {"frame": "base", "x": 0.3, "y": 0}}, # no Cartesian target to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | {"action_id": "hand_open_left; rm -rf /", "mode": "dry_run"}, | Statement / continuation | Contributes {"action_id": "hand_open_left; rm -rf /", "mode": "dry_run"}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | {"action_id": "hand_open_left", "mode": "execute"}, | Statement / continuation | Contributes {"action_id": "hand_open_left", "mode": "execute"}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 231 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 232 | def test_request_body_is_strict(body): | Function definition | Binds test_request_body_is_strict with arguments body . | Defines the callable during module or class initialization; body runs on invocation. | test_request_body_is_strict |
| 233 | with pytest.raises(ValidationError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 234 | ManipulationRequest.model_validate(body) | Function or method call | Applies ManipulationRequest.model_validate to body. | Runs when test_request_body_is_strict reaches the expression. | ManipulationRequest.model_validate |
| 235 | c, _ = client() | Assignment / annotation | Updates (c, _) from client(). | Evaluated in test_request_body_is_strict; state changes may affect later calls. | (c, _) |
| 236 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 237 | assert c.post("/api/robots/booster_t2/manipulation/request", json=body).status_code == 422 | Assertion | Checks c.post('/api/robots/booster_t2/manipulation/request', json=body).status_code == 422. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | def test_a_request_for_a_robot_that_is_not_active_is_refused_by_the_guard(): | Function definition | Binds test_a_request_for_a_robot_that_is_not_active_is_refused_by_the_guard with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_request_for_a_robot_that_is_not_active_is_refused_by_the_guard |
| 241 | c, feed = client() | Assignment / annotation | Updates (c, feed) from client(). | Evaluated in test_a_request_for_a_robot_that_is_not_active_is_refused_by_the_guard; state changes may affect later calls. | (c, feed) |
| 242 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 243 | assert c.post("/api/robots/active/unitree_r1").status_code == 200 | Assertion | Checks c.post('/api/robots/active/unitree_r1').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 244 | assert code(request(c)) == (409, "ROBOT_COMMAND_TARGET_MISMATCH") | Assertion | Checks code(request(c)) == (409, 'ROBOT_COMMAND_TARGET_MISMATCH'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 245 | assert motion_log(c) == [] | Assertion | Checks motion_log(c) == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 246 | assert feed.published == [] | Assertion | Checks feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 | def test_a_robot_switch_sends_no_manipulation_request(): | Function definition | Binds test_a_robot_switch_sends_no_manipulation_request with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_robot_switch_sends_no_manipulation_request |
| 250 | c, feed = client() | Assignment / annotation | Updates (c, feed) from client(). | Evaluated in test_a_robot_switch_sends_no_manipulation_request; state changes may affect later calls. | (c, feed) |
| 251 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 252 | request(c, request_id="before") | Function or method call | Applies request to c. | Runs when test_a_robot_switch_sends_no_manipulation_request reaches the expression. | request |
| 253 | before = motion_log(c) | Assignment / annotation | Updates before from motion_log(c). | Evaluated in test_a_robot_switch_sends_no_manipulation_request; state changes may affect later calls. | before |
| 254 | assert c.post("/api/robots/active/unitree_r1").status_code == 200 | Assertion | Checks c.post('/api/robots/active/unitree_r1').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 255 | assert c.post("/api/robots/active/booster_t2").status_code == 200 | Assertion | Checks c.post('/api/robots/active/booster_t2').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 256 | assert motion_log(c) == before and motion_log(c, "unitree_r1") == [] | Assertion | Checks motion_log(c) == before and motion_log(c, 'unitree_r1') == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 257 | assert manip(c).last_request.request_id == "before"  # still the Booster's own | Assertion | Checks manip(c).last_request.request_id == 'before'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 258 | assert feed.published == [] | Assertion | Checks feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 | # ---- simulate through a software path double (no robot has one) ------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 262 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 | def test_simulate_through_a_path_that_offers_it(): | Function definition | Binds test_simulate_through_a_path_that_offers_it with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_simulate_through_a_path_that_offers_it |
| 265 | path = FakeManipulatorPath() | Assignment / annotation | Updates path from FakeManipulatorPath(). | Evaluated in test_simulate_through_a_path_that_offers_it; state changes may affect later calls. | path |
| 266 | c, _ = client(booster=ManipulatingBooster(path)) | Assignment / annotation | Updates (c, _) from client(booster=ManipulatingBooster(path)). | Evaluated in test_simulate_through_a_path_that_offers_it; state changes may affect later calls. | (c, _) |
| 267 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 268 | snap = manip(c) | Assignment / annotation | Updates snap from manip(c). | Evaluated in test_simulate_through_a_path_that_offers_it; state changes may affect later calls. | snap |
| 269 | assert {a.id for a in snap.actions} == {"hand_open_left", "hand_close_left", "hand_grasp_left"}  # not mode_damping | Assertion | Checks {a.id for a in snap.actions} == {'hand_open_left', 'hand_close_left', 'hand_grasp_left'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 270 | assert snap.commands.modes == [MotionMode.DRY_RUN, MotionMode.SIMULATE] and "no_simulation" not in {i.code for i in snap.issues} | Assertion | Checks snap.commands.modes == [MotionMode.DRY_RUN, MotionMode.SIMULATE] and 'no_simulation' not in {i.code for i in snap.issues}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 271 | record = request(c, mode="simulate", request_id="sim-1").json() | Assignment / annotation | Updates record from request(c, mode='simulate', request_id='sim-1').json(). | Evaluated in test_simulate_through_a_path_that_offers_it; state changes may affect later calls. | record |
| 272 | assert (record["state"], record["backend"], record["physical"]) == ("ACCEPTED", "simulation", False) | Assertion | Checks (record['state'], record['backend'], record['physical']) == ('ACCEPTED', 'simulation', False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 273 | assert path.dispatched == [("hand_open_left", MotionMode.SIMULATE)] | Assertion | Checks path.dispatched == [('hand_open_left', MotionMode.SIMULATE)]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 274 | # Same request id again: the same request, nothing dispatched twice (Stage 18 identity). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 275 | assert request(c, mode="simulate", request_id="sim-1").json()["seq"] == record["seq"] | Assertion | Checks request(c, mode='simulate', request_id='sim-1').json()['seq'] == record['seq']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 276 | assert code(request(c, mode="physical")) == (409, "COMMAND_DISABLED") | Assertion | Checks code(request(c, mode='physical')) == (409, 'COMMAND_DISABLED'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 277 | assert code(request(c, action_id="mode_damping")) == (404, "NOT_FOUND") | Assertion | Checks code(request(c, action_id='mode_damping')) == (404, 'NOT_FOUND'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 278 | assert path.dispatched == [("hand_open_left", MotionMode.SIMULATE)] | Assertion | Checks path.dispatched == [('hand_open_left', MotionMode.SIMULATE)]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 279 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 | def test_a_result_naming_another_robot_is_refused(): | Function definition | Binds test_a_result_naming_another_robot_is_refused with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_result_naming_another_robot_is_refused |
| 282 | path = FakeManipulatorPath() | Assignment / annotation | Updates path from FakeManipulatorPath(). | Evaluated in test_a_result_naming_another_robot_is_refused; state changes may affect later calls. | path |
| 283 | path.report_robot = "unitree_r1" | Assignment / annotation | Updates path.report_robot from 'unitree_r1'. | Evaluated in test_a_result_naming_another_robot_is_refused; state changes may affect later calls. | path.report_robot |
| 284 | c, _ = client(booster=ManipulatingBooster(path)) | Assignment / annotation | Updates (c, _) from client(booster=ManipulatingBooster(path)). | Evaluated in test_a_result_naming_another_robot_is_refused; state changes may affect later calls. | (c, _) |
| 285 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 286 | r = request(c, mode="simulate") | Assignment / annotation | Updates r from request(c, mode='simulate'). | Evaluated in test_a_result_naming_another_robot_is_refused; state changes may affect later calls. | r |
| 287 | assert code(r) == (503, "CAPABILITY_UNAVAILABLE") and r.json()["detail"]["details"]["served"] == "unitree_r1" | Assertion | Checks code(r) == (503, 'CAPABILITY_UNAVAILABLE') and r.json()['detail']['details']['served'] == 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 288 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 289 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 290 | # ---- perception dependency -------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 291 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 292 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 293 | def test_no_perception_source_means_no_targets(): | Function definition | Binds test_no_perception_source_means_no_targets with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_no_perception_source_means_no_targets |
| 294 | c, _ = client() | Assignment / annotation | Updates (c, _) from client(). | Evaluated in test_no_perception_source_means_no_targets; state changes may affect later calls. | (c, _) |
| 295 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 296 | booster, unitree = manip(c), manip(c, "unitree_r1") | Assignment / annotation | Updates (booster, unitree) from (manip(c), manip(c, 'unitree_r1')). | Evaluated in test_no_perception_source_means_no_targets; state changes may affect later calls. | (booster, unitree) |
| 297 | assert booster.targets.state == SensorState.NOT_REPORTED and booster.targets.values is None | Assertion | Checks booster.targets.state == SensorState.NOT_REPORTED and booster.targets.values is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 298 | assert not booster.perception.available and "No object source" in booster.targets.reason | Assertion | Checks not booster.perception.available and 'No object source' in booster.targets.reason. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 299 | assert unitree.targets.state == SensorState.UNSUPPORTED and unitree.targets.values is None | Assertion | Checks unitree.targets.state == SensorState.UNSUPPORTED and unitree.targets.values is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 300 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 301 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 302 | def test_targets_come_from_common_perception_detections(): | Function definition | Binds test_targets_come_from_common_perception_detections with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_targets_come_from_common_perception_detections |
| 303 | c, _ = client(booster=PerceivingBooster(perception_source=scenario("one_detection"))) | Assignment / annotation | Updates (c, _) from client(booster=PerceivingBooster(perception_source=scenario('one_detection'))). | Evaluated in test_targets_come_from_common_perception_detections; state changes may affect later calls. | (c, _) |
| 304 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 305 | snap = manip(c) | Assignment / annotation | Updates snap from manip(c). | Evaluated in test_targets_come_from_common_perception_detections; state changes may affect later calls. | snap |
| 306 | assert snap.perception.available and snap.targets.state == SensorState.LIVE and snap.targets.origin == SensorOrigin.MOCK | Assertion | Checks snap.perception.available and snap.targets.state == SensorState.LIVE and (snap.targets.origin == SensorOrigin.MOCK). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 307 | [target] = snap.targets.values.targets | Assignment / annotation | Updates [target] from snap.targets.values.targets. | Evaluated in test_targets_come_from_common_perception_detections; state changes may affect later calls. | [target] |
| 308 | assert (target.id, target.label, target.confidence, target.source) == ("1", "person", 0.5, "fixture:/perception/frame") | Assertion | Checks (target.id, target.label, target.confidence, target.source) == ('1', 'person', 0.5, 'fixture:/perception/frame'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 309 | assert target.pose is None and target.bbox is not None  # a 2D detection carries no pose: none invented | Assertion | Checks target.pose is None and target.bbox is not None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 310 | assert "class_id" not in target.model_dump_json()  # detector internals stay in perception | Assertion | Checks 'class_id' not in target.model_dump_json(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 311 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 312 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 313 | def test_stale_perception_gives_stale_targets(): | Function definition | Binds test_stale_perception_gives_stale_targets with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_stale_perception_gives_stale_targets |
| 314 | c, _ = client(booster=PerceivingBooster(perception_source=scenario("stale_frame"))) | Assignment / annotation | Updates (c, _) from client(booster=PerceivingBooster(perception_source=scenario('stale_frame'))). | Evaluated in test_stale_perception_gives_stale_targets; state changes may affect later calls. | (c, _) |
| 315 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 316 | snap = manip(c) | Assignment / annotation | Updates snap from manip(c). | Evaluated in test_stale_perception_gives_stale_targets; state changes may affect later calls. | snap |
| 317 | assert snap.targets.state == SensorState.STALE and snap.targets.freshness.stale | Assertion | Checks snap.targets.state == SensorState.STALE and snap.targets.freshness.stale. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 318 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 319 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 320 | # ---- model honesty --------------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 321 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 | def _base(**changes): | Function definition | Binds _base with arguments **changes . | Defines the callable during module or class initialization; body runs on invocation. | _base |
| 324 | return {**no_manipulation_snapshot("booster_t2", "unsupported", "none", None).model_dump(), **changes} | Return | Exits with {**no_manipulation_snapshot('booster_t2', 'unsupported', 'none', None).model_dump(), **changes}. | Control and any result return to the caller. | Caller |
| 325 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 326 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 327 | def test_unsupported_robot_cannot_offer_controls(): | Function definition | Binds test_unsupported_robot_cannot_offer_controls with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unsupported_robot_cannot_offer_controls |
| 328 | action = ManipulationAction(id="x", label="X", kind="open", effector="hand", availability="DRY_RUN", | Assignment / annotation | Updates action from ManipulationAction(id='x', label='X', kind='open', effector='hand', availability='DRY_RUN', availability_detail='', modes=[MotionMode.DRY_RUN]). | Evaluated in test_unsupported_robot_cannot_offer_controls; state changes may affect later calls. | action |
| 329 | availability_detail="", modes=[MotionMode.DRY_RUN]) | Statement / continuation | Contributes availability_detail="", modes=[MotionMode.DRY_RUN]) to the surrounding expression, declaration or configuration. | Interpreted in test_unsupported_robot_cannot_offer_controls; effects depend on adjacent lines. | Enclosing construct |
| 330 | with pytest.raises(ValidationError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 331 | ManipulationSnapshot.model_validate(_base(actions=[action.model_dump()])) | Function or method call | Applies ManipulationSnapshot.model_validate to _base(actions=[action.model_dump()]). | Runs when test_unsupported_robot_cannot_offer_controls reaches the expression. | ManipulationSnapshot.model_validate |
| 332 | with pytest.raises(ValidationError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 333 | ManipulationSnapshot.model_validate(_base(commands={"supported": True, "modes": ["dry_run"], "detail": ""})) | Function or method call | Applies ManipulationSnapshot.model_validate to _base(commands={'supported': True, 'modes': ['dry_run'], 'detail': ''}). | Runs when test_unsupported_robot_cannot_offer_controls reaches the expression. | ManipulationSnapshot.model_validate |
| 334 | with pytest.raises(ValidationError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 335 | ManipulationSnapshot.model_validate(_base(supported=True)) | Function or method call | Applies ManipulationSnapshot.model_validate to _base(supported=True). | Runs when test_unsupported_robot_cannot_offer_controls reaches the expression. | ManipulationSnapshot.model_validate |
| 336 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 337 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 338 | def test_common_action_model_has_no_robot_specific_fields(): | Function definition | Binds test_common_action_model_has_no_robot_specific_fields with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_common_action_model_has_no_robot_specific_fields |
| 339 | fields = set(ManipulationAction.model_fields) | Assignment / annotation | Updates fields from set(ManipulationAction.model_fields). | Evaluated in test_common_action_model_has_no_robot_specific_fields; state changes may affect later calls. | fields |
| 340 | assert not fields & {"sdk_call", "t2_support", "section", "fsm_id", "api_id", "task_id", "joint", "joints", "motor"} | Assertion | Checks not fields & {'sdk_call', 't2_support', 'section', 'fsm_id', 'api_id', 'task_id', 'joint', 'joints', 'motor'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 341 | c, _ = client() | Assignment / annotation | Updates (c, _) from client(). | Evaluated in test_common_action_model_has_no_robot_specific_fields; state changes may affect later calls. | (c, _) |
| 342 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 343 | action = next(a for a in manip(c).actions if a.id == "hand_open_left") | Assignment / annotation | Updates action from next((a for a in manip(c).actions if a.id == 'hand_open_left')). | Evaluated in test_common_action_model_has_no_robot_specific_fields; state changes may affect later calls. | action |
| 344 | assert action.extensions["sdk_call"].startswith("ControlDexterousHand")  # Booster facts stay in extensions | Assertion | Checks action.extensions['sdk_call'].startswith('ControlDexterousHand'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 345 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 346 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 347 | # ---- architecture -------------------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 348 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 349 | COMMON = ("models/manipulation.py", "robots/manipulation.py", "services/manipulation_service.py") | Assignment / annotation | Updates COMMON from ('models/manipulation.py', 'robots/manipulation.py', 'services/manipulation_service.py'). | Evaluated in module / file scope; state changes may affect later calls. | COMMON |
| 350 | ROBOT_SIDE = ("robots/booster_t2/manipulation.py", "robots/unitree_r1/manipulation.py") | Assignment / annotation | Updates ROBOT_SIDE from ('robots/booster_t2/manipulation.py', 'robots/unitree_r1/manipulation.py'). | Evaluated in module / file scope; state changes may affect later calls. | ROBOT_SIDE |
| 351 | VENDOR = ("booster_robotics_sdk", "unitree_sdk2py", "rclpy", "booster_interface", "unitree_r1.", "booster_t2_actions", "cyclonedds") | Assignment / annotation | Updates VENDOR from ('booster_robotics_sdk', 'unitree_sdk2py', 'rclpy', 'booster_interface', 'unitree_r1.', 'booster_t2_actions', 'cyclonedds'). | Evaluated in module / file scope; state changes may affect later calls. | VENDOR |
| 352 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 353 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 354 | def _imports(rel): | Function definition | Binds _imports with arguments rel . | Defines the callable during module or class initialization; body runs on invocation. | _imports |
| 355 | tree = ast.parse((APP / rel).read_text(encoding="utf-8")) | API call | Invokes (APP / rel).read_text with the resolved arguments. | encoding='utf-8'. Runs in _imports. | (APP / rel).read_text |
| 356 | for node in ast.walk(tree): | Iteration | Binds node for members of ast.walk(tree). | Repeats the enclosed operations in _imports. | Loop body |
| 357 | if isinstance(node, ast.Import): | Conditional | Checks isinstance(node, ast.Import). | Only the matching branch executes in _imports. | Branch body |
| 358 | yield from (a.name for a in node.names) | Statement / continuation | Contributes yield from (a.name for a in node.names) to the surrounding expression, declaration or configuration. | Interpreted in _imports; effects depend on adjacent lines. | Enclosing construct |
| 359 | elif isinstance(node, ast.ImportFrom) and node.module: | Conditional | Checks isinstance(node, ast.ImportFrom) and node.module. | Only the matching branch executes in _imports. | Branch body |
| 360 | yield node.module | Statement / continuation | Contributes yield node.module to the surrounding expression, declaration or configuration. | Interpreted in _imports; effects depend on adjacent lines. | Enclosing construct |
| 361 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 362 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 363 | def test_manipulation_code_imports_no_vendor_sdk_or_perception_implementation(): | Function definition | Binds test_manipulation_code_imports_no_vendor_sdk_or_perception_implementation with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_manipulation_code_imports_no_vendor_sdk_or_perception_implementation |
| 364 | for rel in COMMON + ROBOT_SIDE: | Iteration | Binds rel for members of COMMON + ROBOT_SIDE. | Repeats the enclosed operations in test_manipulation_code_imports_no_vendor_sdk_or_perception_implementation. | Loop body |
| 365 | for name in _imports(rel): | Iteration | Binds name for members of _imports(rel). | Repeats the enclosed operations in test_manipulation_code_imports_no_vendor_sdk_or_perception_implementation. | Loop body |
| 366 | assert not name.startswith(VENDOR), f"{rel} imports {name}" | Assertion | Checks not name.startswith(VENDOR). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 367 | assert name not in ("app.robots.perception", "app.robots.booster_t2.perception"), f"{rel} imports {name}" | Assertion | Checks name not in ('app.robots.perception', 'app.robots.booster_t2.perception'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 368 | for rel in COMMON: | Iteration | Binds rel for members of COMMON. | Repeats the enclosed operations in test_manipulation_code_imports_no_vendor_sdk_or_perception_implementation. | Loop body |
| 369 | assert not [n for n in _imports(rel) if n.startswith(("app.robots.booster_t2", "app.robots.unitree_r1"))], rel | Assertion | Checks not [n for n in _imports(rel) if n.startswith(('app.robots.booster_t2', 'app.robots.unitree_r1'))]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 370 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 371 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 372 | def test_no_low_level_arm_command_path(): | Function definition | Binds test_no_low_level_arm_command_path with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_no_low_level_arm_command_path |
| 373 | """No joint / motor / Cartesian / trajectory command, IK or controller in manipulation code.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 374 | banned = ("LowCmd", "lowcmd", "set_joint", "joint_command", "motor_cmd", "arm_sdk", "inverse_kinematics", "solve_ik", | Assignment / annotation | Updates banned from ('LowCmd', 'lowcmd', 'set_joint', 'joint_command', 'motor_cmd', 'arm_sdk', 'inverse_kinematics', 'solve_ik', 'trajectory_planner', 'servo', 'ExecuteAction', 'S…. | Evaluated in test_no_low_level_arm_command_path; state changes may affect later calls. | banned |
| 375 | "trajectory_planner", "servo", "ExecuteAction", "StopCustomAction", "MoveHandEndEffector(") | Statement / continuation | Contributes "trajectory_planner", "servo", "ExecuteAction", "StopCustomAction", "MoveHandEndEffector(") to the surrounding expression, declaration or configuration. | Interpreted in test_no_low_level_arm_command_path; effects depend on adjacent lines. | Enclosing construct |
| 376 | for rel in COMMON + ROBOT_SIDE: | Iteration | Binds rel for members of COMMON + ROBOT_SIDE. | Repeats the enclosed operations in test_no_low_level_arm_command_path. | Loop body |
| 377 | code_only = "\\n".join(line for line in (APP / rel).read_text(encoding="utf-8").splitlines() if not line.strip().startswith("#")) | API call | Invokes (APP / rel).read_text with the resolved arguments. | encoding='utf-8'. Runs in test_no_low_level_arm_command_path. | (APP / rel).read_text |
| 378 | tree = ast.parse(code_only) | Assignment / annotation | Updates tree from ast.parse(code_only). | Evaluated in test_no_low_level_arm_command_path; state changes may affect later calls. | tree |
| 379 | names = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)} \| {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)} | Assignment / annotation | Updates names from {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)} \| {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)}. | Evaluated in test_no_low_level_arm_command_path; state changes may affect later calls. | names |
| 380 | calls = {getattr(n.func, "attr", getattr(n.func, "id", "")) for n in ast.walk(tree) if isinstance(n, ast.Call)} | Assignment / annotation | Updates calls from {getattr(n.func, 'attr', getattr(n.func, 'id', '')) for n in ast.walk(tree) if isinstance(n, ast.Call)}. | Evaluated in test_no_low_level_arm_command_path; state changes may affect later calls. | calls |
| 381 | assert not [b for b in banned if b in names \| calls], rel | Assertion | Checks not [b for b in banned if b in names \| calls]. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-4aaa7e5f1b205e"></a>

#### 10.413 Booster_T2/dashboard/backend/tests/test_mapping_planning.py

- Package and format — · python · test/development. 155 lines.
- Role The T2 mapping node's decisions without ROS: kinematics from the URDF, the robot clock, the TF plan..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/mapping/kinematics.py](part_043.md#f-38f82adbfa38f9), [Booster_T2/dashboard/backend/mapping/planning.py](part_043.md#f-e4de8119e1876e).
- Referenced by No incoming static filename match.
- Definitions kin L24, close L28, test_the_project_urdf_is_the_t2 L32, test_head_camera_is_an_optical_frame_looking_35_degrees_down L36, test_head_joints_turn_and_tilt_the_camera L45, test_sdk_joint_layout L53, test_trunk_height_from_the_legs L63, test_ground_frame_is_gravity_aligned_under_the_trunk L72, test_transform_algebra L81, test_clock_map_follows_the_robot_clock L90, test_clock_map_ignores_a_single_outlier L101, test_plan_without_robot_tf_publishes_the_head_chain_and_names_the_camera_frame L111, test_plan_with_the_urdf_camera_frame_needs_no_bridge L118, test_plan_uses_the_robot_tf_when_it_places_the_camera L123, test_plan_completes_a_partial_robot_tree L130, test_plan_attaches_a_camera_driver_tree_by_its_root L136, test_plan_never_gives_the_trunk_a_second_parent L143, test_imu_frame L149.

**Original source with line numbers**

```python
    1  """The T2 mapping node's decisions without ROS: kinematics from the URDF, the robot clock, the TF plan."""
    2  
    3  import math
    4  
    5  import pytest
    6  
    7  from mapping.kinematics import (
    8      CAMERA_LINK,
    9      DEFAULT_URDF,
   10      STAND_HEIGHT_M,
   11      T2Kinematics,
   12      Transform,
   13      mat_mul,
   14      mat_vec,
   15      quaternion_matrix,
   16      rot_x,
   17      rot_y,
   18      rpy_matrix,
   19  )
   20  from mapping.planning import ClockMap, imu_frame_for, plan_tf
   21  
   22  
   23  @pytest.fixture(scope="module")
   24  def kin() -> T2Kinematics:
   25      return T2Kinematics()
   26  
   27  
   28  def close(a, b, tol=1e-3):
   29      return all(abs(x - y) <= tol for x, y in zip(a, b))
   30  
   31  
   32  def test_the_project_urdf_is_the_t2():
   33      assert DEFAULT_URDF.is_file() and DEFAULT_URDF.name == "T2_31dof.urdf"
   34  
   35  
   36  def test_head_camera_is_an_optical_frame_looking_35_degrees_down(kin):
   37      cam = kin.camera_in_body({})
   38      assert close(cam.translation, (0.1405, 0.0349, 0.3849))
   39      forward, right, down = ([cam.rotation[i][c] for i in range(3)] for c in (2, 0, 1))
   40      assert close(forward, (0.8206, 0.0, -0.5716)) and math.degrees(math.asin(-forward[2])) == pytest.approx(34.86, abs=0.01)
   41      assert close(right, (0.0, -1.0, 0.0))  # optical x = the trunk's right
   42      assert down[2] < -0.8  # optical y points down
   43  
   44  
   45  def test_head_joints_turn_and_tilt_the_camera(kin):
   46      yawed = kin.camera_in_body({kin.head_yaw.name: 0.5})
   47      forward = [yawed.rotation[i][2] for i in range(3)]
   48      assert math.atan2(forward[1], forward[0]) == pytest.approx(0.5, abs=1e-6)
   49      lowered = kin.camera_in_body({kin.head_pitch.name: 0.3})
   50      assert -lowered.rotation[2][2] > -kin.camera_in_body({}).rotation[2][2]  # looks further down
   51  
   52  
   53  def test_sdk_joint_layout(kin):
   54      q = [0.0] * 29
   55      q[0], q[1], q[16], q[20], q[26] = 0.1, -0.2, 0.3, 0.4, 0.5
   56      angles = kin.angles(q)
   57      assert angles["aa_head_yaw_joint"] == 0.1 and angles["head_pitch_joint"] == -0.2 and angles["waist_yaw_joint"] == 0.3
   58      assert angles["left_knee_pitch_joint"] == 0.4 and angles["right_knee_pitch_joint"] == 0.5
   59      assert kin.angles([0.0] * 23) == {}  # another layout: no names guessed
   60      assert "aa_head_yaw_joint" not in kin.angles([math.nan] + [0.0] * 28)
   61  
   62  
   63  def test_trunk_height_from_the_legs(kin):
   64      assert kin.height({}, 0.0, 0.0) == pytest.approx(STAND_HEIGHT_M)
   65      crouch = {f"{s}_{j}": a for s in ("left", "right") for j, a in (("hip_pitch_joint", -0.5), ("knee_pitch_joint", 1.0))}
   66      assert kin.height(crouch, 0.0, 0.0) < STAND_HEIGHT_M - 0.05
   67      lifted = {"right_hip_pitch_joint": -0.6, "right_knee_pitch_joint": 1.2}  # one foot up: the other one stands
   68      assert kin.height(lifted, 0.0, 0.0) == pytest.approx(STAND_HEIGHT_M, abs=1e-6)
   69  
   70  
   71  @pytest.mark.parametrize("roll,pitch", [(0.0, 0.0), (0.08, -0.05), (-0.1, 0.12)])
   72  def test_ground_frame_is_gravity_aligned_under_the_trunk(kin, roll, pitch):
   73      ground = kin.ground({}, roll, pitch)
   74      tilt = mat_mul(rot_y(pitch), rot_x(roll))  # trunk in a heading-aligned world frame
   75      in_world = mat_mul(tilt, ground.rotation)
   76      assert close([in_world[i][2] for i in range(3)], (0.0, 0.0, 1.0), 1e-9)  # ground z = up
   77      position = mat_vec(tilt, ground.translation)
   78      assert close(position, (0.0, 0.0, -kin.height({}, roll, pitch)), 1e-9)  # straight below the trunk
   79  
   80  
   81  def test_transform_algebra():
   82      t = Transform(rpy_matrix(0.3, -0.2, 1.1), (1.0, 2.0, 3.0))
   83      identity = t * t.inverse()
   84      assert close([v for row in identity.rotation for v in row], (1, 0, 0, 0, 1, 0, 0, 0, 1), 1e-9)
   85      assert close(identity.translation, (0, 0, 0), 1e-9)
   86      back = quaternion_matrix(*t.quaternion)
   87      assert close([v for row in back for v in row], [v for row in t.rotation for v in row], 1e-9)
   88  
   89  
   90  def test_clock_map_follows_the_robot_clock():
   91      clock = ClockMap()
   92      assert clock.offset_s is None and clock.robot_time(5.0) is None and clock.mode(0.0) == "unknown"
   93      for i in range(50):  # robot clock 1000 s behind, 20-60 ms latency
   94          clock.observe(stamp_s=100.0 + i * 0.1, arrival_s=1100.0 + i * 0.1 + 0.02 + (i % 5) * 0.01)
   95      assert clock.offset_s == pytest.approx(1000.02, abs=0.011)
   96      assert clock.robot_time(1105.0) == pytest.approx(105.0 - 0.02, abs=0.011)
   97      assert clock.mode(wall_minus_arrival_clock=0.0) == "offset"
   98      assert clock.mode(wall_minus_arrival_clock=-1000.0) == "synced"  # the wall clock agrees with the robot
   99  
  100  
  101  def test_clock_map_ignores_a_single_outlier():
  102      clock = ClockMap()
  103      for i in range(40):
  104          clock.observe(10.0 + i, 13.05 + i)
  105      clock.observe(60.0, 61.0)  # one message "2 s early" (e.g. a step of this computer's clock)
  106      assert clock.offset_s == pytest.approx(3.05)
  107      clock.observe(0.0, 50.0)  # unstamped: ignored
  108      assert clock.offset_s == pytest.approx(3.05)
  109  
  110  
  111  def test_plan_without_robot_tf_publishes_the_head_chain_and_names_the_camera_frame():
  112      plan = plan_tf({}, "head_camera_color_optical_frame")
  113      assert plan.ground_parent and plan.head_joints and plan.camera_mount
  114      assert (plan.bridge, plan.bridge_child) == ("identity", "head_camera_color_optical_frame")
  115      assert plan.warnings == []
  116  
  117  
  118  def test_plan_with_the_urdf_camera_frame_needs_no_bridge():
  119      plan = plan_tf({}, CAMERA_LINK)
  120      assert plan.head_joints and plan.camera_mount and plan.bridge is None
  121  
  122  
  123  def test_plan_uses_the_robot_tf_when_it_places_the_camera():
  124      robot = {"head_yaw_link": "trunk", "head_pitch_link": "head_yaw_link", CAMERA_LINK: "head_pitch_link", "cam_optical": CAMERA_LINK}
  125      plan = plan_tf(robot, "cam_optical")
  126      assert not (plan.head_joints or plan.camera_mount or plan.bridge)
  127      assert plan.ground_parent and "robot's /tf places" in plan.detail
  128  
  129  
  130  def test_plan_completes_a_partial_robot_tree():
  131      robot = {"head_yaw_link": "trunk", "head_pitch_link": "head_yaw_link"}  # head joints, no camera
  132      plan = plan_tf(robot, "cam_optical")
  133      assert not plan.head_joints and plan.camera_mount and plan.bridge == "identity"
  134  
  135  
  136  def test_plan_attaches_a_camera_driver_tree_by_its_root():
  137      driver = {"camera_color_frame": "camera_link", "camera_color_optical_frame": "camera_color_frame"}
  138      plan = plan_tf(driver, "camera_color_optical_frame")
  139      assert (plan.bridge, plan.bridge_child) == ("invert", "camera_link")
  140      assert plan.warnings and "camera_link" in plan.warnings[0]
  141  
  142  
  143  def test_plan_never_gives_the_trunk_a_second_parent():
  144      plan = plan_tf({"trunk": "odom", "head_yaw_link": "trunk", "head_pitch_link": "head_yaw_link"}, "cam")
  145      assert not plan.ground_parent
  146      assert any("gives the trunk a parent (odom)" in w for w in plan.warnings)
  147  
  148  
  149  def test_imu_frame():
  150      assert imu_frame_for({"imu_link": "trunk"}, "imu_link") == ("imu_link", None)
  151      assert imu_frame_for({}, "trunk") == ("trunk", None)
  152      frame, warning = imu_frame_for({}, "imu")
  153      assert frame == "trunk" and "not on the robot's /tf" in warning
  154      assert imu_frame_for({}, "")[0] == "trunk"
  155  
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """The T2 mapping node's decisions without ROS: kinematics from the URDF, the robot clock, the TF plan.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | from mapping.kinematics import ( | Python import | from mapping.kinematics import CAMERA_LINK, DEFAULT_URDF, STAND_HEIGHT_M, T2Kinematics, Transform, mat_mul, mat_vec, quaternion_matrix, rot_x, rot_y, rpy_matrix | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | CAMERA_LINK, | Statement / continuation | Contributes CAMERA_LINK, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | DEFAULT_URDF, | Statement / continuation | Contributes DEFAULT_URDF, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | STAND_HEIGHT_M, | Statement / continuation | Contributes STAND_HEIGHT_M, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | T2Kinematics, | Statement / continuation | Contributes T2Kinematics, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | Transform, | Statement / continuation | Contributes Transform, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | mat_mul, | Statement / continuation | Contributes mat_mul, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | mat_vec, | Statement / continuation | Contributes mat_vec, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | quaternion_matrix, | Statement / continuation | Contributes quaternion_matrix, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | rot_x, | Statement / continuation | Contributes rot_x, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | rot_y, | Statement / continuation | Contributes rot_y, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | rpy_matrix, | Statement / continuation | Contributes rpy_matrix, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | from mapping.planning import ClockMap, imu_frame_for, plan_tf | Python import | from mapping.planning import ClockMap, imu_frame_for, plan_tf | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | @pytest.fixture(scope="module") | Function or method call | Applies pytest.fixture to the configured arguments. | Runs when module / file scope reaches the expression. | pytest.fixture |
| 24 | def kin() -&gt; T2Kinematics: | Function definition | Binds kin with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | kin |
| 25 | return T2Kinematics() | Return | Exits with T2Kinematics(). | Control and any result return to the caller. | Caller |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | def close(a, b, tol=1e-3): | Function definition | Binds close with arguments a, b, tol=0.001 . | Defines the callable during module or class initialization; body runs on invocation. | close |
| 29 | return all(abs(x - y) &lt;= tol for x, y in zip(a, b)) | Return | Exits with all((abs(x - y) &lt;= tol for x, y in zip(a, b))). | Control and any result return to the caller. | Caller |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | def test_the_project_urdf_is_the_t2(): | Function definition | Binds test_the_project_urdf_is_the_t2 with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_project_urdf_is_the_t2 |
| 33 | assert DEFAULT_URDF.is_file() and DEFAULT_URDF.name == "T2_31dof.urdf" | Assertion | Checks DEFAULT_URDF.is_file() and DEFAULT_URDF.name == 'T2_31dof.urdf'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | def test_head_camera_is_an_optical_frame_looking_35_degrees_down(kin): | Function definition | Binds test_head_camera_is_an_optical_frame_looking_35_degrees_down with arguments kin . | Defines the callable during module or class initialization; body runs on invocation. | test_head_camera_is_an_optical_frame_looking_35_degrees_down |
| 37 | cam = kin.camera_in_body({}) | Assignment / annotation | Updates cam from kin.camera_in_body({}). | Evaluated in test_head_camera_is_an_optical_frame_looking_35_degrees_down; state changes may affect later calls. | cam |
| 38 | assert close(cam.translation, (0.1405, 0.0349, 0.3849)) | Assertion | Checks close(cam.translation, (0.1405, 0.0349, 0.3849)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 39 | forward, right, down = ([cam.rotation[i][c] for i in range(3)] for c in (2, 0, 1)) | Assignment / annotation | Updates (forward, right, down) from ([cam.rotation[i][c] for i in range(3)] for c in (2, 0, 1)). | Evaluated in test_head_camera_is_an_optical_frame_looking_35_degrees_down; state changes may affect later calls. | (forward, right, down) |
| 40 | assert close(forward, (0.8206, 0.0, -0.5716)) and math.degrees(math.asin(-forward[2])) == pytest.approx(34.86, abs=0.01) | Assertion | Checks close(forward, (0.8206, 0.0, -0.5716)) and math.degrees(math.asin(-forward[2])) == pytest.approx(34.86, abs=0.01). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 41 | assert close(right, (0.0, -1.0, 0.0))  # optical x = the trunk's right | Assertion | Checks close(right, (0.0, -1.0, 0.0)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 42 | assert down[2] &lt; -0.8  # optical y points down | Assertion | Checks down[2] &lt; -0.8. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | def test_head_joints_turn_and_tilt_the_camera(kin): | Function definition | Binds test_head_joints_turn_and_tilt_the_camera with arguments kin . | Defines the callable during module or class initialization; body runs on invocation. | test_head_joints_turn_and_tilt_the_camera |
| 46 | yawed = kin.camera_in_body({kin.head_yaw.name: 0.5}) | Assignment / annotation | Updates yawed from kin.camera_in_body({kin.head_yaw.name: 0.5}). | Evaluated in test_head_joints_turn_and_tilt_the_camera; state changes may affect later calls. | yawed |
| 47 | forward = [yawed.rotation[i][2] for i in range(3)] | Assignment / annotation | Updates forward from [yawed.rotation[i][2] for i in range(3)]. | Evaluated in test_head_joints_turn_and_tilt_the_camera; state changes may affect later calls. | forward |
| 48 | assert math.atan2(forward[1], forward[0]) == pytest.approx(0.5, abs=1e-6) | Assertion | Checks math.atan2(forward[1], forward[0]) == pytest.approx(0.5, abs=1e-06). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 49 | lowered = kin.camera_in_body({kin.head_pitch.name: 0.3}) | Assignment / annotation | Updates lowered from kin.camera_in_body({kin.head_pitch.name: 0.3}). | Evaluated in test_head_joints_turn_and_tilt_the_camera; state changes may affect later calls. | lowered |
| 50 | assert -lowered.rotation[2][2] &gt; -kin.camera_in_body({}).rotation[2][2]  # looks further down | Assertion | Checks -lowered.rotation[2][2] &gt; -kin.camera_in_body({}).rotation[2][2]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | def test_sdk_joint_layout(kin): | Function definition | Binds test_sdk_joint_layout with arguments kin . | Defines the callable during module or class initialization; body runs on invocation. | test_sdk_joint_layout |
| 54 | q = [0.0] * 29 | Assignment / annotation | Updates q from [0.0] * 29. | Evaluated in test_sdk_joint_layout; state changes may affect later calls. | q |
| 55 | q[0], q[1], q[16], q[20], q[26] = 0.1, -0.2, 0.3, 0.4, 0.5 | Assignment / annotation | Updates (q[0], q[1], q[16], q[20], q[26]) from (0.1, -0.2, 0.3, 0.4, 0.5). | Evaluated in test_sdk_joint_layout; state changes may affect later calls. | (q[0], q[1], q[16], q[20], q[26]) |
| 56 | angles = kin.angles(q) | Assignment / annotation | Updates angles from kin.angles(q). | Evaluated in test_sdk_joint_layout; state changes may affect later calls. | angles |
| 57 | assert angles["aa_head_yaw_joint"] == 0.1 and angles["head_pitch_joint"] == -0.2 and angles["waist_yaw_joint"] == 0.3 | Assertion | Checks angles['aa_head_yaw_joint'] == 0.1 and angles['head_pitch_joint'] == -0.2 and (angles['waist_yaw_joint'] == 0.3). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 58 | assert angles["left_knee_pitch_joint"] == 0.4 and angles["right_knee_pitch_joint"] == 0.5 | Assertion | Checks angles['left_knee_pitch_joint'] == 0.4 and angles['right_knee_pitch_joint'] == 0.5. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 59 | assert kin.angles([0.0] * 23) == {}  # another layout: no names guessed | Assertion | Checks kin.angles([0.0] * 23) == {}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 60 | assert "aa_head_yaw_joint" not in kin.angles([math.nan] + [0.0] * 28) | Assertion | Checks 'aa_head_yaw_joint' not in kin.angles([math.nan] + [0.0] * 28). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | def test_trunk_height_from_the_legs(kin): | Function definition | Binds test_trunk_height_from_the_legs with arguments kin . | Defines the callable during module or class initialization; body runs on invocation. | test_trunk_height_from_the_legs |
| 64 | assert kin.height({}, 0.0, 0.0) == pytest.approx(STAND_HEIGHT_M) | Assertion | Checks kin.height({}, 0.0, 0.0) == pytest.approx(STAND_HEIGHT_M). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 65 | crouch = {f"{s}_{j}": a for s in ("left", "right") for j, a in (("hip_pitch_joint", -0.5), ("knee_pitch_joint", 1.0))} | Assignment / annotation | Updates crouch from {f'{s}_{j}': a for s in ('left', 'right') for j, a in (('hip_pitch_joint', -0.5), ('knee_pitch_joint', 1.0))}. | Evaluated in test_trunk_height_from_the_legs; state changes may affect later calls. | crouch |
| 66 | assert kin.height(crouch, 0.0, 0.0) &lt; STAND_HEIGHT_M - 0.05 | Assertion | Checks kin.height(crouch, 0.0, 0.0) &lt; STAND_HEIGHT_M - 0.05. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 67 | lifted = {"right_hip_pitch_joint": -0.6, "right_knee_pitch_joint": 1.2}  # one foot up: the other one stands | Assignment / annotation | Updates lifted from {'right_hip_pitch_joint': -0.6, 'right_knee_pitch_joint': 1.2}. | Evaluated in test_trunk_height_from_the_legs; state changes may affect later calls. | lifted |
| 68 | assert kin.height(lifted, 0.0, 0.0) == pytest.approx(STAND_HEIGHT_M, abs=1e-6) | Assertion | Checks kin.height(lifted, 0.0, 0.0) == pytest.approx(STAND_HEIGHT_M, abs=1e-06). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | @pytest.mark.parametrize("roll,pitch", [(0.0, 0.0), (0.08, -0.05), (-0.1, 0.12)]) | Function or method call | Applies pytest.mark.parametrize to 'roll,pitch', [(0.0, 0.0), (0.08, -0.05), (-0.1, 0.12)]. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 72 | def test_ground_frame_is_gravity_aligned_under_the_trunk(kin, roll, pitch): | Function definition | Binds test_ground_frame_is_gravity_aligned_under_the_trunk with arguments kin, roll, pitch . | Defines the callable during module or class initialization; body runs on invocation. | test_ground_frame_is_gravity_aligned_under_the_trunk |
| 73 | ground = kin.ground({}, roll, pitch) | Assignment / annotation | Updates ground from kin.ground({}, roll, pitch). | Evaluated in test_ground_frame_is_gravity_aligned_under_the_trunk; state changes may affect later calls. | ground |
| 74 | tilt = mat_mul(rot_y(pitch), rot_x(roll))  # trunk in a heading-aligned world frame | Assignment / annotation | Updates tilt from mat_mul(rot_y(pitch), rot_x(roll)). | Evaluated in test_ground_frame_is_gravity_aligned_under_the_trunk; state changes may affect later calls. | tilt |
| 75 | in_world = mat_mul(tilt, ground.rotation) | Assignment / annotation | Updates in_world from mat_mul(tilt, ground.rotation). | Evaluated in test_ground_frame_is_gravity_aligned_under_the_trunk; state changes may affect later calls. | in_world |
| 76 | assert close([in_world[i][2] for i in range(3)], (0.0, 0.0, 1.0), 1e-9)  # ground z = up | Assertion | Checks close([in_world[i][2] for i in range(3)], (0.0, 0.0, 1.0), 1e-09). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 77 | position = mat_vec(tilt, ground.translation) | Assignment / annotation | Updates position from mat_vec(tilt, ground.translation). | Evaluated in test_ground_frame_is_gravity_aligned_under_the_trunk; state changes may affect later calls. | position |
| 78 | assert close(position, (0.0, 0.0, -kin.height({}, roll, pitch)), 1e-9)  # straight below the trunk | Assertion | Checks close(position, (0.0, 0.0, -kin.height({}, roll, pitch)), 1e-09). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | def test_transform_algebra(): | Function definition | Binds test_transform_algebra with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_transform_algebra |
| 82 | t = Transform(rpy_matrix(0.3, -0.2, 1.1), (1.0, 2.0, 3.0)) | Assignment / annotation | Updates t from Transform(rpy_matrix(0.3, -0.2, 1.1), (1.0, 2.0, 3.0)). | Evaluated in test_transform_algebra; state changes may affect later calls. | t |
| 83 | identity = t * t.inverse() | Assignment / annotation | Updates identity from t * t.inverse(). | Evaluated in test_transform_algebra; state changes may affect later calls. | identity |
| 84 | assert close([v for row in identity.rotation for v in row], (1, 0, 0, 0, 1, 0, 0, 0, 1), 1e-9) | Assertion | Checks close([v for row in identity.rotation for v in row], (1, 0, 0, 0, 1, 0, 0, 0, 1), 1e-09). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 85 | assert close(identity.translation, (0, 0, 0), 1e-9) | Assertion | Checks close(identity.translation, (0, 0, 0), 1e-09). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 86 | back = quaternion_matrix(*t.quaternion) | Assignment / annotation | Updates back from quaternion_matrix(*t.quaternion). | Evaluated in test_transform_algebra; state changes may affect later calls. | back |
| 87 | assert close([v for row in back for v in row], [v for row in t.rotation for v in row], 1e-9) | Assertion | Checks close([v for row in back for v in row], [v for row in t.rotation for v in row], 1e-09). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | def test_clock_map_follows_the_robot_clock(): | Function definition | Binds test_clock_map_follows_the_robot_clock with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_clock_map_follows_the_robot_clock |
| 91 | clock = ClockMap() | Assignment / annotation | Updates clock from ClockMap(). | Evaluated in test_clock_map_follows_the_robot_clock; state changes may affect later calls. | clock |
| 92 | assert clock.offset_s is None and clock.robot_time(5.0) is None and clock.mode(0.0) == "unknown" | Assertion | Checks clock.offset_s is None and clock.robot_time(5.0) is None and (clock.mode(0.0) == 'unknown'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 93 | for i in range(50):  # robot clock 1000 s behind, 20-60 ms latency | Iteration | Binds i for members of range(50). | Repeats the enclosed operations in test_clock_map_follows_the_robot_clock. | Loop body |
| 94 | clock.observe(stamp_s=100.0 + i * 0.1, arrival_s=1100.0 + i * 0.1 + 0.02 + (i % 5) * 0.01) | Function or method call | Applies clock.observe to the configured arguments. | Runs when test_clock_map_follows_the_robot_clock reaches the expression. | clock.observe |
| 95 | assert clock.offset_s == pytest.approx(1000.02, abs=0.011) | Assertion | Checks clock.offset_s == pytest.approx(1000.02, abs=0.011). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 96 | assert clock.robot_time(1105.0) == pytest.approx(105.0 - 0.02, abs=0.011) | Assertion | Checks clock.robot_time(1105.0) == pytest.approx(105.0 - 0.02, abs=0.011). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 97 | assert clock.mode(wall_minus_arrival_clock=0.0) == "offset" | Assertion | Checks clock.mode(wall_minus_arrival_clock=0.0) == 'offset'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 98 | assert clock.mode(wall_minus_arrival_clock=-1000.0) == "synced"  # the wall clock agrees with the robot | Assertion | Checks clock.mode(wall_minus_arrival_clock=-1000.0) == 'synced'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | def test_clock_map_ignores_a_single_outlier(): | Function definition | Binds test_clock_map_ignores_a_single_outlier with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_clock_map_ignores_a_single_outlier |
| 102 | clock = ClockMap() | Assignment / annotation | Updates clock from ClockMap(). | Evaluated in test_clock_map_ignores_a_single_outlier; state changes may affect later calls. | clock |
| 103 | for i in range(40): | Iteration | Binds i for members of range(40). | Repeats the enclosed operations in test_clock_map_ignores_a_single_outlier. | Loop body |
| 104 | clock.observe(10.0 + i, 13.05 + i) | Function or method call | Applies clock.observe to 10.0 + i, 13.05 + i. | Runs when test_clock_map_ignores_a_single_outlier reaches the expression. | clock.observe |
| 105 | clock.observe(60.0, 61.0)  # one message "2 s early" (e.g. a step of this computer's clock) | Function or method call | Applies clock.observe to 60.0, 61.0. | Runs when test_clock_map_ignores_a_single_outlier reaches the expression. | clock.observe |
| 106 | assert clock.offset_s == pytest.approx(3.05) | Assertion | Checks clock.offset_s == pytest.approx(3.05). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 107 | clock.observe(0.0, 50.0)  # unstamped: ignored | Function or method call | Applies clock.observe to 0.0, 50.0. | Runs when test_clock_map_ignores_a_single_outlier reaches the expression. | clock.observe |
| 108 | assert clock.offset_s == pytest.approx(3.05) | Assertion | Checks clock.offset_s == pytest.approx(3.05). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | def test_plan_without_robot_tf_publishes_the_head_chain_and_names_the_camera_frame(): | Function definition | Binds test_plan_without_robot_tf_publishes_the_head_chain_and_names_the_camera_frame with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_plan_without_robot_tf_publishes_the_head_chain_and_names_the_camera_frame |
| 112 | plan = plan_tf({}, "head_camera_color_optical_frame") | Assignment / annotation | Updates plan from plan_tf({}, 'head_camera_color_optical_frame'). | Evaluated in test_plan_without_robot_tf_publishes_the_head_chain_and_names_the_camera_frame; state changes may affect later calls. | plan |
| 113 | assert plan.ground_parent and plan.head_joints and plan.camera_mount | Assertion | Checks plan.ground_parent and plan.head_joints and plan.camera_mount. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 114 | assert (plan.bridge, plan.bridge_child) == ("identity", "head_camera_color_optical_frame") | Assertion | Checks (plan.bridge, plan.bridge_child) == ('identity', 'head_camera_color_optical_frame'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 115 | assert plan.warnings == [] | Assertion | Checks plan.warnings == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | def test_plan_with_the_urdf_camera_frame_needs_no_bridge(): | Function definition | Binds test_plan_with_the_urdf_camera_frame_needs_no_bridge with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_plan_with_the_urdf_camera_frame_needs_no_bridge |
| 119 | plan = plan_tf({}, CAMERA_LINK) | Assignment / annotation | Updates plan from plan_tf({}, CAMERA_LINK). | Evaluated in test_plan_with_the_urdf_camera_frame_needs_no_bridge; state changes may affect later calls. | plan |
| 120 | assert plan.head_joints and plan.camera_mount and plan.bridge is None | Assertion | Checks plan.head_joints and plan.camera_mount and (plan.bridge is None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | def test_plan_uses_the_robot_tf_when_it_places_the_camera(): | Function definition | Binds test_plan_uses_the_robot_tf_when_it_places_the_camera with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_plan_uses_the_robot_tf_when_it_places_the_camera |
| 124 | robot = {"head_yaw_link": "trunk", "head_pitch_link": "head_yaw_link", CAMERA_LINK: "head_pitch_link", "cam_optical": CAMERA_LINK} | Assignment / annotation | Updates robot from {'head_yaw_link': 'trunk', 'head_pitch_link': 'head_yaw_link', CAMERA_LINK: 'head_pitch_link', 'cam_optical': CAMERA_LINK}. | Evaluated in test_plan_uses_the_robot_tf_when_it_places_the_camera; state changes may affect later calls. | robot |
| 125 | plan = plan_tf(robot, "cam_optical") | Assignment / annotation | Updates plan from plan_tf(robot, 'cam_optical'). | Evaluated in test_plan_uses_the_robot_tf_when_it_places_the_camera; state changes may affect later calls. | plan |
| 126 | assert not (plan.head_joints or plan.camera_mount or plan.bridge) | Assertion | Checks not (plan.head_joints or plan.camera_mount or plan.bridge). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 127 | assert plan.ground_parent and "robot's /tf places" in plan.detail | Assertion | Checks plan.ground_parent and "robot's /tf places" in plan.detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | def test_plan_completes_a_partial_robot_tree(): | Function definition | Binds test_plan_completes_a_partial_robot_tree with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_plan_completes_a_partial_robot_tree |
| 131 | robot = {"head_yaw_link": "trunk", "head_pitch_link": "head_yaw_link"}  # head joints, no camera | Assignment / annotation | Updates robot from {'head_yaw_link': 'trunk', 'head_pitch_link': 'head_yaw_link'}. | Evaluated in test_plan_completes_a_partial_robot_tree; state changes may affect later calls. | robot |
| 132 | plan = plan_tf(robot, "cam_optical") | Assignment / annotation | Updates plan from plan_tf(robot, 'cam_optical'). | Evaluated in test_plan_completes_a_partial_robot_tree; state changes may affect later calls. | plan |
| 133 | assert not plan.head_joints and plan.camera_mount and plan.bridge == "identity" | Assertion | Checks not plan.head_joints and plan.camera_mount and (plan.bridge == 'identity'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | def test_plan_attaches_a_camera_driver_tree_by_its_root(): | Function definition | Binds test_plan_attaches_a_camera_driver_tree_by_its_root with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_plan_attaches_a_camera_driver_tree_by_its_root |
| 137 | driver = {"camera_color_frame": "camera_link", "camera_color_optical_frame": "camera_color_frame"} | Assignment / annotation | Updates driver from {'camera_color_frame': 'camera_link', 'camera_color_optical_frame': 'camera_color_frame'}. | Evaluated in test_plan_attaches_a_camera_driver_tree_by_its_root; state changes may affect later calls. | driver |
| 138 | plan = plan_tf(driver, "camera_color_optical_frame") | Assignment / annotation | Updates plan from plan_tf(driver, 'camera_color_optical_frame'). | Evaluated in test_plan_attaches_a_camera_driver_tree_by_its_root; state changes may affect later calls. | plan |
| 139 | assert (plan.bridge, plan.bridge_child) == ("invert", "camera_link") | Assertion | Checks (plan.bridge, plan.bridge_child) == ('invert', 'camera_link'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 140 | assert plan.warnings and "camera_link" in plan.warnings[0] | Assertion | Checks plan.warnings and 'camera_link' in plan.warnings[0]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | def test_plan_never_gives_the_trunk_a_second_parent(): | Function definition | Binds test_plan_never_gives_the_trunk_a_second_parent with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_plan_never_gives_the_trunk_a_second_parent |
| 144 | plan = plan_tf({"trunk": "odom", "head_yaw_link": "trunk", "head_pitch_link": "head_yaw_link"}, "cam") | Assignment / annotation | Updates plan from plan_tf({'trunk': 'odom', 'head_yaw_link': 'trunk', 'head_pitch_link': 'head_yaw_link'}, 'cam'). | Evaluated in test_plan_never_gives_the_trunk_a_second_parent; state changes may affect later calls. | plan |
| 145 | assert not plan.ground_parent | Assertion | Checks not plan.ground_parent. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 146 | assert any("gives the trunk a parent (odom)" in w for w in plan.warnings) | Assertion | Checks any(('gives the trunk a parent (odom)' in w for w in plan.warnings)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | def test_imu_frame(): | Function definition | Binds test_imu_frame with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_imu_frame |
| 150 | assert imu_frame_for({"imu_link": "trunk"}, "imu_link") == ("imu_link", None) | Assertion | Checks imu_frame_for({'imu_link': 'trunk'}, 'imu_link') == ('imu_link', None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 151 | assert imu_frame_for({}, "trunk") == ("trunk", None) | Assertion | Checks imu_frame_for({}, 'trunk') == ('trunk', None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 152 | frame, warning = imu_frame_for({}, "imu") | Assignment / annotation | Updates (frame, warning) from imu_frame_for({}, 'imu'). | Evaluated in test_imu_frame; state changes may affect later calls. | (frame, warning) |
| 153 | assert frame == "trunk" and "not on the robot's /tf" in warning | Assertion | Checks frame == 'trunk' and "not on the robot's /tf" in warning. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 154 | assert imu_frame_for({}, "")[0] == "trunk" | Assertion | Checks imu_frame_for({}, '')[0] == 'trunk'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |

