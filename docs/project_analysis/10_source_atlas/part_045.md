# Source atlas · Part 45

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_044.md) · [Next part](part_046.md)

<a id="f-27791be354e15c"></a>

#### 10.393 Booster_T2/dashboard/backend/tests/test_ai_tasks.py

- Package and format — · python · test/development. 400 lines.
- Role Stage 28: robot-neutral AI context and task orchestration through the common services and their guards..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/models/ai_tasks.py](part_036.md#f-16e891cef7e7ab), [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/services/task_service.py](part_043.md#f-2e6445915adb0f), [Booster_T2/dashboard/backend/tests/ai_fakes.py](part_044.md#f-ec5037fc407ad3), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/test_booster_motion_simulation.py](#f-5cd0d16919a3db), [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575).
- Referenced by No incoming static filename match.
- Definitions SwitchableBackend L30, World L39, world L88, code L93, statuses L97, test_booster_context_is_common_state_and_catalog_actions_only L104, test_unitree_context_has_its_own_capabilities_and_builds_nothing L120, test_the_ai_conversation_is_robot_scoped L136, test_valid_one_step_plan_runs_in_dry_run_with_correlated_request_ids L144, test_multi_step_plan_with_the_mock_planner L156, test_capability_filtering_unsupported_capability_is_rejected L164, test_the_mock_planner_never_substitutes_a_missing_action L175, test_hazardous_actions_are_blocked L187, test_physical_is_rejected_and_the_ai_cannot_enable_it L197, test_malformed_proposals_are_rejected_before_anything_runs L220, test_an_id_outside_the_robot_catalog_is_an_invalid_plan L228, test_an_empty_plan_is_rejected L235, test_a_mode_the_action_does_not_offer_is_blocked L240, test_simulate_runs_through_the_booster_action_port_step_by_step L248, test_a_failed_request_fails_the_task_and_skips_the_rest L262, test_a_closure_the_robot_rejects_fails_the_task L270, test_runtime_unavailable_is_reported L277, test_stale_state_is_not_acted_on L286, test_cancellation_stops_orchestration L294, test_one_started_task_at_a_time_per_robot L305, test_commands_need_an_explicit_robot L315, test_a_task_never_executes_on_another_robot L322, test_a_robot_switch_keeps_the_task_with_its_robot_and_sends_nothing L331, test_a_task_proposed_for_a_robot_that_is_not_selected_is_validated_not_ready L344, test_recent_task_history_is_per_robot_newest_first_and_bounded L349, test_a_plan_step_has_no_field_for_sdk_methods_code_or_joints L361, _imports L372, test_ai_modules_import_no_vendor_sdk_runtime_or_robot_package L380, test_the_ai_layer_cannot_touch_the_physical_policy_or_acceptance L387, test_every_ai_command_goes_through_a_common_service L396, unavailable_reason L35, __init__ L42, __enter__ L53, __exit__ L57, tasks L61, plan L64, run L69, get L72, select L75, motion_log L78, context L81.

**Original source with line numbers**

```python
    1  """Stage 28: robot-neutral AI context and task orchestration through the common services and their guards."""
    2  
    3  from __future__ import annotations
    4  
    5  import ast
    6  from pathlib import Path
    7  from typing import Optional
    8  
    9  import pytest
   10  from fastapi.testclient import TestClient
   11  from pydantic import ValidationError
   12  
   13  from app.config.settings import Settings
   14  from app.main import create_app
   15  from app.models.ai_tasks import AiContext, PlanProposal, ProposedStep, TaskProposalRequest
   16  from app.robots.booster_t2 import BoosterT2Adapter
   17  from app.robots.booster_t2.actions import load_action_package
   18  from app.robots.registry import RobotRegistry
   19  from app.robots.unitree_r1 import UnitreeR1Adapter
   20  from tests.ai_fakes import ScriptedPlanner, steps
   21  from tests.conftest import LOCAL, FakeRosFeed
   22  from tests.test_booster_motion_simulation import FakeClock
   23  from tests.test_manipulation import t2_cache
   24  from tests.test_sensors import SpyFactory
   25  
   26  APP = Path(__file__).resolve().parents[1] / "app"
   27  actions = load_action_package()
   28  
   29  
   30  class SwitchableBackend(actions.MockActionBackend):
   31      """The Booster simulation backend, which a test can take down."""
   32  
   33      down: Optional[str] = None
   34  
   35      def unavailable_reason(self):  # type: ignore[no-untyped-def]
   36          return self.down or super().unavailable_reason()
   37  
   38  
   39  class World:
   40      """Booster (simulation on a fake clock) and Unitree, one app; nothing reaches a robot."""
   41  
   42      def __init__(self, cache=None, live=True, unitree=None, scenario="success"):
   43          self.clock = FakeClock()
   44          self.backend = SwitchableBackend(scenario)
   45          booster = BoosterT2Adapter(action_port_factory=lambda: actions.create_port(simulation=self.backend, clock=self.clock))
   46          self.feed = FakeRosFeed().robot_live() if live else FakeRosFeed()
   47          if cache is not None:
   48              self.feed.cache = cache
   49          self.app = create_app(Settings(mock_mode=False), feed=self.feed, run_background=False,
   50                                registry=RobotRegistry([booster, unitree or UnitreeR1Adapter()]))
   51          self.client = TestClient(self.app, **LOCAL)
   52  
   53      def __enter__(self):
   54          self.client.__enter__()
   55          return self
   56  
   57      def __exit__(self, *exc):
   58          self.client.__exit__(*exc)
   59  
   60      @property
   61      def tasks(self):
   62          return self.app.state.services.tasks
   63  
   64      def plan(self, intent, mode="dry_run", robot="booster_t2"):
   65          r = self.client.post(f"/api/robots/{robot}/ai/tasks", json={"intent": intent, "mode": mode})
   66          assert r.status_code == 200, r.text
   67          return r.json()
   68  
   69      def run(self, task, robot=None):
   70          return self.client.post(f"/api/robots/{robot or task['robot_id']}/ai/tasks/{task['task_id']}/run")
   71  
   72      def get(self, task, robot=None):
   73          return self.client.get(f"/api/robots/{robot or task['robot_id']}/ai/tasks/{task['task_id']}")
   74  
   75      def select(self, robot):
   76          assert self.client.post(f"/api/robots/active/{robot}").status_code == 200
   77  
   78      def motion_log(self, robot="booster_t2"):
   79          return self.client.get(f"/api/robots/{robot}/motions/log").json()
   80  
   81      def context(self, robot="booster_t2") -> AiContext:
   82          r = self.client.get(f"/api/robots/{robot}/ai/context")
   83          assert r.status_code == 200, r.text
   84          return AiContext.model_validate(r.json())
   85  
   86  
   87  @pytest.fixture
   88  def world():
   89      with World() as w:
   90          yield w
   91  
   92  
   93  def code(response):
   94      return response.status_code, response.json()["detail"]["code"]
   95  
   96  
   97  def statuses(task):
   98      return [s["status"] for s in task["steps"]]
   99  
  100  
  101  # ---- context: common state only, per robot ------------------------------------------------------
  102  
  103  
  104  def test_booster_context_is_common_state_and_catalog_actions_only(world):
  105      ctx = world.context()
  106      assert ctx.robot_id == "booster_t2" and ctx.selected and ctx.software_commands_allowed
  107      assert ctx.capabilities["manipulation"] == "supported" and ctx.capabilities["navigation"] == "unsupported"
  108      by_id = {(a.domain, a.action_id): a for a in ctx.actions}
  109      assert ("motion", "wave_hand") in by_id and ("manipulation", "hand_open_left") in by_id
  110      assert ("motion", "hand_open_left") not in by_id  # each action in one domain
  111      assert by_id[("motion", "mode_damping")].protected
  112      assert all("physical" not in a.modes for a in ctx.actions)
  113      assert not ctx.physical_execution_allowed and "hardware_accepted" in ctx.physical_reasons
  114      assert {s.key for s in ctx.sections} == {"health", "sensors", "safety", "perception", "navigation", "manipulation"}
  115      dump = ctx.model_dump_json()
  116      for vendor in ("sdk_call", "t2_support", "fsm_id", "api_id", "ChangeMode", "B1LocoClient", "rt/", "/low_state"):
  117          assert vendor not in dump, vendor
  118  
  119  
  120  def test_unitree_context_has_its_own_capabilities_and_builds_nothing():
  121      factory = SpyFactory()
  122      with World(unitree=UnitreeR1Adapter(runtime_factory=factory)) as w:
  123          ctx = w.context("unitree_r1")
  124          w.client.get("/api/robots/unitree_r1/ai/tasks")
  125          w.plan("wave", "simulate", robot="unitree_r1")
  126      ids = {a.action_id for a in ctx.actions}
  127      assert ctx.robot_id == "unitree_r1" and not ctx.selected
  128      assert {"zero_torque", "damp", "stand_to_lie", "wave_hand_continuous"} <= ids
  129      assert not ids & {"wave_hand", "mode_damping", "hand_open_left"}  # no Booster action on Unitree
  130      assert ctx.capabilities["manipulation"] == "integration_pending"
  131      assert {a.action_id for a in ctx.actions if a.protected} == {"zero_torque", "damp", "stand_to_lie"}
  132      assert ctx.software_commands_code == "ROBOT_COMMAND_TARGET_MISMATCH"
  133      assert factory.calls == 0
  134  
  135  
  136  def test_the_ai_conversation_is_robot_scoped(world):
  137      assert world.client.get("/api/robots/booster_t2/ai/conversation").json()["robot_id"] == "booster_t2"
  138      assert code(world.client.get("/api/robots/unitree_r1/ai/conversation")) == (409, "ROBOT_INTEGRATION_PENDING")
  139  
  140  
  141  # ---- proposals: allowlisted resolution ------------------------------------------------------------
  142  
  143  
  144  def test_valid_one_step_plan_runs_in_dry_run_with_correlated_request_ids(world):
  145      world.tasks.planner = ScriptedPlanner(steps({"kind": "motion", "action_id": "wave_hand"}))
  146      task = world.plan("wave")
  147      assert task["status"] == "READY" and task["planner"] == "scripted"
  148      done = world.run(task).json()
  149      assert done["status"] == "COMPLETED" and statuses(done) == ["DONE"]
  150      [record] = world.motion_log()
  151      assert record["request_id"] == f"{task['task_id']}-s1" == done["steps"][0]["request_id"]
  152      assert (record["robot_id"], record["mode"], record["state"], record["physical"]) == ("booster_t2", "dry_run", "VALIDATED", False)
  153      assert world.backend.starts == [] and world.feed.published == []
  154  
  155  
  156  def test_multi_step_plan_with_the_mock_planner(world):
  157      task = world.plan("check status, wave and open the hand")
  158      assert [s["kind"] for s in task["steps"]] == ["inspect_state", "inspect_state", "inspect_state", "motion", "manipulation", "report"]
  159      done = world.run(task).json()
  160      assert done["status"] == "COMPLETED"
  161      assert [r["action_id"] for r in world.motion_log()] == ["hand_open_left", "wave_hand"]
  162  
  163  
  164  def test_capability_filtering_unsupported_capability_is_rejected(world):
  165      for robot in ("booster_t2", "unitree_r1"):
  166          task = world.plan("go to 1 2", robot=robot)
  167          assert (task["status"], task["reason"]) == ("REJECTED", "unsupported_capability")
  168      world.tasks.planner = ScriptedPlanner(steps({"kind": "manipulation", "action_id": "hand_open_left"}))
  169      task = world.plan("open hand", robot="unitree_r1")  # a Booster action on a robot without manipulation
  170      assert (task["status"], task["reason"]) == ("REJECTED", "unsupported_capability")
  171      assert code(world.run(task)) == (409, "COMMAND_DISABLED")
  172      assert world.motion_log("unitree_r1") == [] and world.motion_log() == []
  173  
  174  
  175  def test_the_mock_planner_never_substitutes_a_missing_action(world):
  176      task = world.plan("open the hand", robot="unitree_r1")
  177      assert [s["kind"] for s in task["steps"]] == ["report", "report"]
  178      assert "No hand_open action" in task["steps"][0]["description"]
  179  
  180  
  181  @pytest.mark.parametrize("robot,intent,action", [
  182      ("booster_t2", "damp the motors", "mode_damping"),
  183      ("unitree_r1", "zero torque", "zero_torque"),
  184      ("unitree_r1", "damp", "damp"),
  185      ("unitree_r1", "lie down", "stand_to_lie"),
  186  ])
  187  def test_hazardous_actions_are_blocked(world, robot, intent, action):
  188      task = world.plan(intent, "dry_run", robot=robot)
  189      step = next(s for s in task["steps"] if s["kind"] == "motion")
  190      assert step["action_id"] == action and (step["status"], step["reason"]) == ("BLOCKED", "action_protected")
  191      assert (task["status"], task["reason"]) == ("REJECTED", "action_protected")
  192      r = world.run(task)
  193      assert code(r) == (409, "COMMAND_DISABLED") and r.json()["detail"]["details"]["reason"] == "task_conflict"
  194      assert world.motion_log(robot) == []
  195  
  196  
  197  def test_physical_is_rejected_and_the_ai_cannot_enable_it(world):
  198      task = world.plan("wave", "physical")
  199      assert (task["status"], task["reason"]) == ("REJECTED", "physical_execution_disabled")
  200      assert set(statuses(task)) == {"BLOCKED"}
  201      assert code(world.run(task)) == (409, "COMMAND_DISABLED")
  202      for extra in ({"physical_enabled": True}, {"hardware_acceptance": "ACCEPTED"}, {"robot_id": "unitree_r1"}):
  203          assert world.client.post("/api/robots/booster_t2/ai/tasks", json={"intent": "wave", "mode": "dry_run", **extra}).status_code == 422
  204      assert not world.context().physical_execution_allowed
  205      assert world.motion_log() == [] and world.backend.starts == []
  206  
  207  
  208  @pytest.mark.parametrize("raw", [
  209      steps({"kind": "motion", "action_id": "ChangeMode(RobotMode::kDamping)"}),  # an SDK call, not an id
  210      steps({"kind": "sdk_call", "method": "WaveHand"}),  # unknown kind
  211      steps({"kind": "motion", "action_id": "wave_hand", "sdk_method": "WaveHand"}),  # extra field
  212      steps({"kind": "report", "code": "import os; os.system('x')"}),  # code
  213      steps({"kind": "motion", "action_id": "wave_hand", "robot_id": "unitree_r1"}),  # retarget
  214      steps({"kind": "motion"}),  # no action
  215      steps({"kind": "manipulation", "action_id": "hand_open_left", "joints": [0.1, 0.2]}),  # joints
  216      {"steps": "wave"},
  217      "please wave",
  218      None,
  219  ])
  220  def test_malformed_proposals_are_rejected_before_anything_runs(world, raw):
  221      world.tasks.planner = ScriptedPlanner(raw)
  222      task = world.plan("anything")
  223      assert (task["status"], task["reason"], task["steps"]) == ("REJECTED", "invalid_plan", [])
  224      assert world.motion_log() == []
  225  
  226  
  227  @pytest.mark.parametrize("action_id", ["WaveHand", "LowCmd", "set_joint", "unitree_r1.wave_hand", "dance_x"])
  228  def test_an_id_outside_the_robot_catalog_is_an_invalid_plan(world, action_id):
  229      world.tasks.planner = ScriptedPlanner(steps({"kind": "motion", "action_id": action_id}))
  230      task = world.plan("x")
  231      assert (task["status"], task["reason"]) == ("REJECTED", "invalid_plan")
  232      assert world.motion_log() == []
  233  
  234  
  235  def test_an_empty_plan_is_rejected(world):
  236      task = world.plan("sing a song")
  237      assert (task["status"], task["reason"]) == ("REJECTED", "invalid_plan")
  238  
  239  
  240  def test_a_mode_the_action_does_not_offer_is_blocked(world):
  241      task = world.plan("open the hand", "simulate")  # Booster hand actions: dry run only
  242      assert (task["status"], task["reason"]) == ("REJECTED", "mode_not_offered")
  243  
  244  
  245  # ---- running: simulate, lifecycle, stale, unavailable, failure, cancel ---------------------------------
  246  
  247  
  248  def test_simulate_runs_through_the_booster_action_port_step_by_step(world):
  249      task = world.plan("wave", "simulate")
  250      running = world.run(task).json()
  251      assert running["status"] == "RUNNING" and statuses(running) == ["DONE", "RUNNING", "VALID"]
  252      assert [a for _, a in world.backend.starts] == ["wave_hand"]
  253      assert world.get(task).json()["status"] == "RUNNING"  # reads observe only
  254      world.clock.advance(60)
  255      observed = world.get(task).json()
  256      assert observed["status"] == "WAITING" and statuses(observed) == ["DONE", "DONE", "VALID"]  # next step needs a run
  257      done = world.run(task).json()
  258      assert done["status"] == "COMPLETED" and done["steps"][1]["request_state"] == "COMPLETED"
  259      assert len(world.backend.starts) == 1  # nothing dispatched twice
  260  
  261  
  262  def test_a_failed_request_fails_the_task_and_skips_the_rest():
  263      with World(scenario="reject") as w:
  264          task = w.plan("wave", "simulate")
  265          failed = w.run(task).json()
  266      assert (failed["status"], failed["reason"]) == ("FAILED", "request_failed")
  267      assert statuses(failed) == ["DONE", "FAILED", "SKIPPED"]
  268  
  269  
  270  def test_a_closure_the_robot_rejects_fails_the_task(world):
  271      world.tasks.planner = ScriptedPlanner(steps({"kind": "manipulation", "action_id": "hand_grasp_left", "closure": 1.7},
  272                                                  {"kind": "report"}))
  273      failed = world.run(world.plan("grasp")).json()
  274      assert failed["status"] == "FAILED" and failed["steps"][0]["request_state"] == "REJECTED"
  275  
  276  
  277  def test_runtime_unavailable_is_reported(world):
  278      task = world.plan("wave", "simulate")
  279      world.backend.down = "simulation service stopped"
  280      rejected = world.run(task).json()
  281      assert (rejected["status"], rejected["reason"]) == ("REJECTED", "runtime_unavailable")
  282      assert "simulation service stopped" in rejected["detail"]
  283      assert world.backend.starts == []
  284  
  285  
  286  def test_stale_state_is_not_acted_on():
  287      with World(cache=t2_cache(age_s=5.0)) as w:
  288          failed = w.run(w.plan("check status and wave")).json()
  289      assert (failed["status"], failed["reason"]) == ("FAILED", "stale_context")
  290      assert failed["steps"][0]["status"] == "FAILED" and all(s == "SKIPPED" for s in statuses(failed)[1:])
  291      assert w.motion_log() == []
  292  
  293  
  294  def test_cancellation_stops_orchestration(world):
  295      task = world.plan("wave and wave", "simulate")
  296      running = world.run(task).json()
  297      assert running["status"] == "RUNNING"
  298      cancelled = world.client.post(f"/api/robots/booster_t2/ai/tasks/{task['task_id']}/cancel").json()
  299      assert cancelled["status"] == "CANCELLED"
  300      assert "continues under the robot's own lifecycle" in cancelled["steps"][1]["detail"]
  301      assert code(world.run(task)) == (409, "COMMAND_DISABLED")
  302      assert len(world.backend.starts) == 1
  303  
  304  
  305  def test_one_started_task_at_a_time_per_robot(world):
  306      first, second = world.plan("wave", "simulate"), world.plan("wave", "simulate")
  307      assert world.run(first).json()["status"] == "RUNNING"
  308      r = world.run(second)
  309      assert code(r) == (409, "COMMAND_DISABLED") and r.json()["detail"]["details"]["reason"] == "task_conflict"
  310  
  311  
  312  # ---- robots: explicit target, ownership, switch ----------------------------------------------------
  313  
  314  
  315  def test_commands_need_an_explicit_robot(world):
  316      assert world.client.get("/api/robots/active/ai/context").json()["robot_id"] == "booster_t2"
  317      assert code(world.client.post("/api/robots/active/ai/tasks", json={"intent": "wave"})) == (400, "EXPLICIT_ROBOT_REQUIRED")
  318      task = world.plan("wave")
  319      assert code(world.client.post(f"/api/robots/active/ai/tasks/{task['task_id']}/run")) == (400, "EXPLICIT_ROBOT_REQUIRED")
  320  
  321  
  322  def test_a_task_never_executes_on_another_robot(world):
  323      task = world.plan("wave")
  324      for verb in ("run", "cancel"):
  325          assert code(world.client.post(f"/api/robots/unitree_r1/ai/tasks/{task['task_id']}/{verb}")) == (404, "NOT_FOUND")
  326      assert code(world.get(task, robot="unitree_r1")) == (404, "NOT_FOUND")
  327      assert world.client.get("/api/robots/unitree_r1/ai/tasks").json()["tasks"] == []
  328      assert world.motion_log("unitree_r1") == [] and world.motion_log() == []
  329  
  330  
  331  def test_a_robot_switch_keeps_the_task_with_its_robot_and_sends_nothing(world):
  332      task = world.plan("wave")
  333      world.select("unitree_r1")
  334      waiting = world.run(task).json()
  335      assert (waiting["status"], waiting["reason"], waiting["robot_id"]) == ("WAITING", "robot_switched", "booster_t2")
  336      assert world.motion_log() == [] and world.motion_log("unitree_r1") == []
  337      assert world.context("unitree_r1").current_task is None
  338      world.select("booster_t2")
  339      assert world.client.get("/api/robots/booster_t2/ai/tasks").json()["tasks"][0]["task_id"] == task["task_id"]
  340      assert world.run(task).json()["status"] == "COMPLETED"  # explicit run continues it
  341      assert [r["robot_id"] for r in world.motion_log()] == ["booster_t2"]
  342  
  343  
  344  def test_a_task_proposed_for_a_robot_that_is_not_selected_is_validated_not_ready(world):
  345      task = world.plan("wave", "simulate", robot="unitree_r1")
  346      assert task["status"] == "VALIDATED" and "not the active robot" in task["detail"]
  347  
  348  
  349  def test_recent_task_history_is_per_robot_newest_first_and_bounded(world):
  350      ids = [world.plan("wave")["task_id"] for _ in range(22)]
  351      world.plan("wave", robot="unitree_r1")
  352      listed = world.client.get("/api/robots/booster_t2/ai/tasks").json()
  353      assert [t["task_id"] for t in listed["tasks"]] == ids[::-1][:20]
  354      assert listed["planner"] == "mock" and "no LLM" in listed["planner_detail"]
  355      assert {t["robot_id"] for t in world.client.get("/api/robots/unitree_r1/ai/tasks").json()["tasks"]} == {"unitree_r1"}
  356  
  357  
  358  # ---- models and architecture -------------------------------------------------------------------
  359  
  360  
  361  def test_a_plan_step_has_no_field_for_sdk_methods_code_or_joints():
  362      assert set(ProposedStep.model_fields) == {"kind", "description", "action_id", "target", "pose", "closure", "condition"}
  363      assert set(TaskProposalRequest.model_fields) == {"request_id", "intent", "mode"}
  364      with pytest.raises(ValidationError):
  365          PlanProposal.model_validate(steps(*[{"kind": "report"}] * 13))  # bounded
  366  
  367  
  368  AI_MODULES = ("models/ai_tasks.py", "services/ai_planner.py", "services/task_service.py")
  369  VENDOR = ("booster_robotics_sdk", "unitree_sdk2py", "rclpy", "booster_interface", "unitree_r1", "booster_t2_actions", "cyclonedds")
  370  
  371  
  372  def _imports(rel):
  373      for node in ast.walk(ast.parse((APP / rel).read_text(encoding="utf-8"))):
  374          if isinstance(node, ast.Import):
  375              yield from (a.name for a in node.names)
  376          elif isinstance(node, ast.ImportFrom) and node.module:
  377              yield node.module
  378  
  379  
  380  def test_ai_modules_import_no_vendor_sdk_runtime_or_robot_package():
  381      for rel in AI_MODULES:
  382          for name in _imports(rel):
  383              assert not name.startswith(VENDOR), f"{rel} imports {name}"
  384              assert not name.startswith("app.robots"), f"{rel} imports {name}: the AI layer uses common services only"
  385  
  386  
  387  def test_the_ai_layer_cannot_touch_the_physical_policy_or_acceptance():
  388      for rel in AI_MODULES:
  389          tree = ast.parse((APP / rel).read_text(encoding="utf-8"))
  390          names = {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)} | {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
  391          assert not names & {"policy_enabled", "acceptance", "PhysicalExecutionPolicy", "physical_enabled", "require", "enable"}, rel
  392          calls = {getattr(n.func, "attr", getattr(n.func, "id", "")) for n in ast.walk(tree) if isinstance(n, ast.Call)}
  393          assert not calls & {"getattr", "eval", "exec", "__import__", "import_module", "call_command", "execute"}, rel
  394  
  395  
  396  def test_every_ai_command_goes_through_a_common_service():
  397      tree = ast.parse((APP / "services/task_service.py").read_text(encoding="utf-8"))
  398      dispatch = {ast.unparse(n.func) for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
  399                  and n.func.attr in ("request", "goal", "cancel")}
  400      assert dispatch == {"self._motions.request", "self._manipulation.request", "self._navigation.goal"}
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 28: robot-neutral AI context and task orchestration through the common services and their guards.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from pydantic import ValidationError | Python import | from pydantic import ValidationError | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from app.models.ai_tasks import AiContext, PlanProposal, ProposedStep, TaskProposalRequest | Python import | from app.models.ai_tasks import AiContext, PlanProposal, ProposedStep, TaskProposalRequest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.robots.booster_t2.actions import load_action_package | Python import | from app.robots.booster_t2.actions import load_action_package | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.robots.unitree_r1 import UnitreeR1Adapter | Python import | from app.robots.unitree_r1 import UnitreeR1Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from tests.ai_fakes import ScriptedPlanner, steps | Python import | from tests.ai_fakes import ScriptedPlanner, steps | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from tests.conftest import LOCAL, FakeRosFeed | Python import | from tests.conftest import LOCAL, FakeRosFeed | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from tests.test_booster_motion_simulation import FakeClock | Python import | from tests.test_booster_motion_simulation import FakeClock | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from tests.test_manipulation import t2_cache | Python import | from tests.test_manipulation import t2_cache | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from tests.test_sensors import SpyFactory | Python import | from tests.test_sensors import SpyFactory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | APP = Path(__file__).resolve().parents[1] / "app" | Assignment / annotation | Updates APP from Path(__file__).resolve().parents[1] / 'app'. | Evaluated in module / file scope; state changes may affect later calls. | APP |
| 27 | actions = load_action_package() | Assignment / annotation | Updates actions from load_action_package(). | Evaluated in module / file scope; state changes may affect later calls. | actions |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | class SwitchableBackend(actions.MockActionBackend): | Class definition | Binds SwitchableBackend with bases actions.MockActionBackend. | Class body is evaluated when the definition is reached. | SwitchableBackend |
| 31 | """The Booster simulation backend, which a test can take down.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | down: Optional[str] = None | Assignment / annotation | Updates down from None. | Evaluated in SwitchableBackend; state changes may affect later calls. | down |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | def unavailable_reason(self):  # type: ignore[no-untyped-def] | Function definition | Binds unavailable_reason with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | unavailable_reason |
| 36 | return self.down or super().unavailable_reason() | Return | Exits with self.down or super().unavailable_reason(). | Control and any result return to the caller. | Caller |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | class World: | Class definition | Binds World with bases object. | Class body is evaluated when the definition is reached. | World |
| 40 | """Booster (simulation on a fake clock) and Unitree, one app; nothing reaches a robot.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | def __init__(self, cache=None, live=True, unitree=None, scenario="success"): | Function definition | Binds __init__ with arguments self, cache=None, live=True, unitree=None, scenario='success' . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 43 | self.clock = FakeClock() | Assignment / annotation | Updates self.clock from FakeClock(). | Evaluated in World.__init__; state changes may affect later calls. | self.clock |
| 44 | self.backend = SwitchableBackend(scenario) | Assignment / annotation | Updates self.backend from SwitchableBackend(scenario). | Evaluated in World.__init__; state changes may affect later calls. | self.backend |
| 45 | booster = BoosterT2Adapter(action_port_factory=lambda: actions.create_port(simulation=self.backend, clock=self.clock)) | Assignment / annotation | Updates booster from BoosterT2Adapter(action_port_factory=lambda: actions.create_port(simulation=self.backend, clock=self.clock)). | Evaluated in World.__init__; state changes may affect later calls. | booster |
| 46 | self.feed = FakeRosFeed().robot_live() if live else FakeRosFeed() | Assignment / annotation | Updates self.feed from FakeRosFeed().robot_live() if live else FakeRosFeed(). | Evaluated in World.__init__; state changes may affect later calls. | self.feed |
| 47 | if cache is not None: | Conditional | Checks cache is not None. | Only the matching branch executes in World.__init__. | Branch body |
| 48 | self.feed.cache = cache | Assignment / annotation | Updates self.feed.cache from cache. | Evaluated in World.__init__; state changes may affect later calls. | self.feed.cache |
| 49 | self.app = create_app(Settings(mock_mode=False), feed=self.feed, run_background=False, | Assignment / annotation | Updates self.app from create_app(Settings(mock_mode=False), feed=self.feed, run_background=False, registry=RobotRegistry([booster, unitree or UnitreeR1Adapter()])). | Evaluated in World.__init__; state changes may affect later calls. | self.app |
| 50 | registry=RobotRegistry([booster, unitree or UnitreeR1Adapter()])) | Function or method call | Applies RobotRegistry to [booster, unitree or UnitreeR1Adapter()]. | Runs when World.__init__ reaches the expression. | RobotRegistry |
| 51 | self.client = TestClient(self.app, **LOCAL) | Assignment / annotation | Updates self.client from TestClient(self.app, **LOCAL). | Evaluated in World.__init__; state changes may affect later calls. | self.client |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | def __enter__(self): | Function definition | Binds __enter__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __enter__ |
| 54 | self.client.__enter__() | Function or method call | Applies self.client.__enter__ to the configured arguments. | Runs when World.__enter__ reaches the expression. | self.client.__enter__ |
| 55 | return self | Return | Exits with self. | Control and any result return to the caller. | Caller |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | def __exit__(self, *exc): | Function definition | Binds __exit__ with arguments self, *exc . | Defines the callable during module or class initialization; body runs on invocation. | __exit__ |
| 58 | self.client.__exit__(*exc) | Function or method call | Applies self.client.__exit__ to *exc. | Runs when World.__exit__ reaches the expression. | self.client.__exit__ |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in World; effects depend on adjacent lines. | Enclosing construct |
| 61 | def tasks(self): | Function definition | Binds tasks with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | tasks |
| 62 | return self.app.state.services.tasks | Return | Exits with self.app.state.services.tasks. | Control and any result return to the caller. | Caller |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def plan(self, intent, mode="dry_run", robot="booster_t2"): | Function definition | Binds plan with arguments self, intent, mode='dry_run', robot='booster_t2' . | Defines the callable during module or class initialization; body runs on invocation. | plan |
| 65 | r = self.client.post(f"/api/robots/{robot}/ai/tasks", json={"intent": intent, "mode": mode}) | Assignment / annotation | Updates r from self.client.post(f'/api/robots/{robot}/ai/tasks', json={'intent': intent, 'mode': mode}). | Evaluated in World.plan; state changes may affect later calls. | r |
| 66 | assert r.status_code == 200, r.text | Assertion | Checks r.status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 67 | return r.json() | Return | Exits with r.json(). | Control and any result return to the caller. | Caller |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | def run(self, task, robot=None): | Function definition | Binds run with arguments self, task, robot=None . | Defines the callable during module or class initialization; body runs on invocation. | run |
| 70 | return self.client.post(f"/api/robots/{robot or task['robot_id']}/ai/tasks/{task['task_id']}/run") | Return | Exits with self.client.post(f'/api/robots/{robot or task['robot_id']}/ai/tasks/{task['task_id']}/run'). | Control and any result return to the caller. | Caller |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | def get(self, task, robot=None): | Function definition | Binds get with arguments self, task, robot=None . | Defines the callable during module or class initialization; body runs on invocation. | get |
| 73 | return self.client.get(f"/api/robots/{robot or task['robot_id']}/ai/tasks/{task['task_id']}") | Return | Exits with self.client.get(f'/api/robots/{robot or task['robot_id']}/ai/tasks/{task['task_id']}'). | Control and any result return to the caller. | Caller |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | def select(self, robot): | Function definition | Binds select with arguments self, robot . | Defines the callable during module or class initialization; body runs on invocation. | select |
| 76 | assert self.client.post(f"/api/robots/active/{robot}").status_code == 200 | Assertion | Checks self.client.post(f'/api/robots/active/{robot}').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | def motion_log(self, robot="booster_t2"): | Function definition | Binds motion_log with arguments self, robot='booster_t2' . | Defines the callable during module or class initialization; body runs on invocation. | motion_log |
| 79 | return self.client.get(f"/api/robots/{robot}/motions/log").json() | Return | Exits with self.client.get(f'/api/robots/{robot}/motions/log').json(). | Control and any result return to the caller. | Caller |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | def context(self, robot="booster_t2") -&gt; AiContext: | Function definition | Binds context with arguments self, robot='booster_t2' . | Defines the callable during module or class initialization; body runs on invocation. | context |
| 82 | r = self.client.get(f"/api/robots/{robot}/ai/context") | Assignment / annotation | Updates r from self.client.get(f'/api/robots/{robot}/ai/context'). | Evaluated in World.context; state changes may affect later calls. | r |
| 83 | assert r.status_code == 200, r.text | Assertion | Checks r.status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 84 | return AiContext.model_validate(r.json()) | Return | Exits with AiContext.model_validate(r.json()). | Control and any result return to the caller. | Caller |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | @pytest.fixture | Statement / continuation | Contributes @pytest.fixture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | def world(): | Function definition | Binds world with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | world |
| 89 | with World() as w: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 90 | yield w | Statement / continuation | Contributes yield w to the surrounding expression, declaration or configuration. | Interpreted in world; effects depend on adjacent lines. | Enclosing construct |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | def code(response): | Function definition | Binds code with arguments response . | Defines the callable during module or class initialization; body runs on invocation. | code |
| 94 | return response.status_code, response.json()["detail"]["code"] | Return | Exits with (response.status_code, response.json()['detail']['code']). | Control and any result return to the caller. | Caller |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | def statuses(task): | Function definition | Binds statuses with arguments task . | Defines the callable during module or class initialization; body runs on invocation. | statuses |
| 98 | return [s["status"] for s in task["steps"]] | Return | Exits with [s['status'] for s in task['steps']]. | Control and any result return to the caller. | Caller |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | # ---- context: common state only, per robot ------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | def test_booster_context_is_common_state_and_catalog_actions_only(world): | Function definition | Binds test_booster_context_is_common_state_and_catalog_actions_only with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_context_is_common_state_and_catalog_actions_only |
| 105 | ctx = world.context() | Assignment / annotation | Updates ctx from world.context(). | Evaluated in test_booster_context_is_common_state_and_catalog_actions_only; state changes may affect later calls. | ctx |
| 106 | assert ctx.robot_id == "booster_t2" and ctx.selected and ctx.software_commands_allowed | Assertion | Checks ctx.robot_id == 'booster_t2' and ctx.selected and ctx.software_commands_allowed. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 107 | assert ctx.capabilities["manipulation"] == "supported" and ctx.capabilities["navigation"] == "unsupported" | Assertion | Checks ctx.capabilities['manipulation'] == 'supported' and ctx.capabilities['navigation'] == 'unsupported'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 108 | by_id = {(a.domain, a.action_id): a for a in ctx.actions} | Assignment / annotation | Updates by_id from {(a.domain, a.action_id): a for a in ctx.actions}. | Evaluated in test_booster_context_is_common_state_and_catalog_actions_only; state changes may affect later calls. | by_id |
| 109 | assert ("motion", "wave_hand") in by_id and ("manipulation", "hand_open_left") in by_id | Assertion | Checks ('motion', 'wave_hand') in by_id and ('manipulation', 'hand_open_left') in by_id. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 110 | assert ("motion", "hand_open_left") not in by_id  # each action in one domain | Assertion | Checks ('motion', 'hand_open_left') not in by_id. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 111 | assert by_id[("motion", "mode_damping")].protected | Assertion | Checks by_id['motion', 'mode_damping'].protected. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 112 | assert all("physical" not in a.modes for a in ctx.actions) | Assertion | Checks all(('physical' not in a.modes for a in ctx.actions)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 113 | assert not ctx.physical_execution_allowed and "hardware_accepted" in ctx.physical_reasons | Assertion | Checks not ctx.physical_execution_allowed and 'hardware_accepted' in ctx.physical_reasons. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 114 | assert {s.key for s in ctx.sections} == {"health", "sensors", "safety", "perception", "navigation", "manipulation"} | Assertion | Checks {s.key for s in ctx.sections} == {'health', 'sensors', 'safety', 'perception', 'navigation', 'manipulation'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 115 | dump = ctx.model_dump_json() | Assignment / annotation | Updates dump from ctx.model_dump_json(). | Evaluated in test_booster_context_is_common_state_and_catalog_actions_only; state changes may affect later calls. | dump |
| 116 | for vendor in ("sdk_call", "t2_support", "fsm_id", "api_id", "ChangeMode", "B1LocoClient", "rt/", "/low_state"): | Iteration | Binds vendor for members of ('sdk_call', 't2_support', 'fsm_id', 'api_id', 'ChangeMode', 'B1LocoClient', 'rt/', '/low_state'). | Repeats the enclosed operations in test_booster_context_is_common_state_and_catalog_actions_only. | Loop body |
| 117 | assert vendor not in dump, vendor | Assertion | Checks vendor not in dump. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | def test_unitree_context_has_its_own_capabilities_and_builds_nothing(): | Function definition | Binds test_unitree_context_has_its_own_capabilities_and_builds_nothing with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_context_has_its_own_capabilities_and_builds_nothing |
| 121 | factory = SpyFactory() | Assignment / annotation | Updates factory from SpyFactory(). | Evaluated in test_unitree_context_has_its_own_capabilities_and_builds_nothing; state changes may affect later calls. | factory |
| 122 | with World(unitree=UnitreeR1Adapter(runtime_factory=factory)) as w: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 123 | ctx = w.context("unitree_r1") | Assignment / annotation | Updates ctx from w.context('unitree_r1'). | Evaluated in test_unitree_context_has_its_own_capabilities_and_builds_nothing; state changes may affect later calls. | ctx |
| 124 | w.client.get("/api/robots/unitree_r1/ai/tasks") | Function or method call | Applies w.client.get to '/api/robots/unitree_r1/ai/tasks'. | Runs when test_unitree_context_has_its_own_capabilities_and_builds_nothing reaches the expression. | w.client.get |
| 125 | w.plan("wave", "simulate", robot="unitree_r1") | Function or method call | Applies w.plan to 'wave', 'simulate'. | Runs when test_unitree_context_has_its_own_capabilities_and_builds_nothing reaches the expression. | w.plan |
| 126 | ids = {a.action_id for a in ctx.actions} | Assignment / annotation | Updates ids from {a.action_id for a in ctx.actions}. | Evaluated in test_unitree_context_has_its_own_capabilities_and_builds_nothing; state changes may affect later calls. | ids |
| 127 | assert ctx.robot_id == "unitree_r1" and not ctx.selected | Assertion | Checks ctx.robot_id == 'unitree_r1' and (not ctx.selected). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 128 | assert {"zero_torque", "damp", "stand_to_lie", "wave_hand_continuous"} &lt;= ids | Assertion | Checks {'zero_torque', 'damp', 'stand_to_lie', 'wave_hand_continuous'} &lt;= ids. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 129 | assert not ids & {"wave_hand", "mode_damping", "hand_open_left"}  # no Booster action on Unitree | Assertion | Checks not ids & {'wave_hand', 'mode_damping', 'hand_open_left'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 130 | assert ctx.capabilities["manipulation"] == "integration_pending" | Assertion | Checks ctx.capabilities['manipulation'] == 'integration_pending'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 131 | assert {a.action_id for a in ctx.actions if a.protected} == {"zero_torque", "damp", "stand_to_lie"} | Assertion | Checks {a.action_id for a in ctx.actions if a.protected} == {'zero_torque', 'damp', 'stand_to_lie'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 132 | assert ctx.software_commands_code == "ROBOT_COMMAND_TARGET_MISMATCH" | Assertion | Checks ctx.software_commands_code == 'ROBOT_COMMAND_TARGET_MISMATCH'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 133 | assert factory.calls == 0 | Assertion | Checks factory.calls == 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | def test_the_ai_conversation_is_robot_scoped(world): | Function definition | Binds test_the_ai_conversation_is_robot_scoped with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_the_ai_conversation_is_robot_scoped |
| 137 | assert world.client.get("/api/robots/booster_t2/ai/conversation").json()["robot_id"] == "booster_t2" | Assertion | Checks world.client.get('/api/robots/booster_t2/ai/conversation').json()['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 138 | assert code(world.client.get("/api/robots/unitree_r1/ai/conversation")) == (409, "ROBOT_INTEGRATION_PENDING") | Assertion | Checks code(world.client.get('/api/robots/unitree_r1/ai/conversation')) == (409, 'ROBOT_INTEGRATION_PENDING'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | # ---- proposals: allowlisted resolution ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | def test_valid_one_step_plan_runs_in_dry_run_with_correlated_request_ids(world): | Function definition | Binds test_valid_one_step_plan_runs_in_dry_run_with_correlated_request_ids with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_valid_one_step_plan_runs_in_dry_run_with_correlated_request_ids |
| 145 | world.tasks.planner = ScriptedPlanner(steps({"kind": "motion", "action_id": "wave_hand"})) | Assignment / annotation | Updates world.tasks.planner from ScriptedPlanner(steps({'kind': 'motion', 'action_id': 'wave_hand'})). | Evaluated in test_valid_one_step_plan_runs_in_dry_run_with_correlated_request_ids; state changes may affect later calls. | world.tasks.planner |
| 146 | task = world.plan("wave") | Assignment / annotation | Updates task from world.plan('wave'). | Evaluated in test_valid_one_step_plan_runs_in_dry_run_with_correlated_request_ids; state changes may affect later calls. | task |
| 147 | assert task["status"] == "READY" and task["planner"] == "scripted" | Assertion | Checks task['status'] == 'READY' and task['planner'] == 'scripted'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 148 | done = world.run(task).json() | API call | Invokes world.run with the resolved arguments. | task. Runs in test_valid_one_step_plan_runs_in_dry_run_with_correlated_request_ids. | world.run |
| 149 | assert done["status"] == "COMPLETED" and statuses(done) == ["DONE"] | Assertion | Checks done['status'] == 'COMPLETED' and statuses(done) == ['DONE']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 150 | [record] = world.motion_log() | Assignment / annotation | Updates [record] from world.motion_log(). | Evaluated in test_valid_one_step_plan_runs_in_dry_run_with_correlated_request_ids; state changes may affect later calls. | [record] |
| 151 | assert record["request_id"] == f"{task['task_id']}-s1" == done["steps"][0]["request_id"] | Assertion | Checks record['request_id'] == f'{task['task_id']}-s1' == done['steps'][0]['request_id']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 152 | assert (record["robot_id"], record["mode"], record["state"], record["physical"]) == ("booster_t2", "dry_run", "VALIDATED", False) | Assertion | Checks (record['robot_id'], record['mode'], record['state'], record['physical']) == ('booster_t2', 'dry_run', 'VALIDATED', False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 153 | assert world.backend.starts == [] and world.feed.published == [] | Assertion | Checks world.backend.starts == [] and world.feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | def test_multi_step_plan_with_the_mock_planner(world): | Function definition | Binds test_multi_step_plan_with_the_mock_planner with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_multi_step_plan_with_the_mock_planner |
| 157 | task = world.plan("check status, wave and open the hand") | Assignment / annotation | Updates task from world.plan('check status, wave and open the hand'). | Evaluated in test_multi_step_plan_with_the_mock_planner; state changes may affect later calls. | task |
| 158 | assert [s["kind"] for s in task["steps"]] == ["inspect_state", "inspect_state", "inspect_state", "motion", "manipulation", "report"] | Assertion | Checks [s['kind'] for s in task['steps']] == ['inspect_state', 'inspect_state', 'inspect_state', 'motion', 'manipulation', 'report']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 159 | done = world.run(task).json() | API call | Invokes world.run with the resolved arguments. | task. Runs in test_multi_step_plan_with_the_mock_planner. | world.run |
| 160 | assert done["status"] == "COMPLETED" | Assertion | Checks done['status'] == 'COMPLETED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 161 | assert [r["action_id"] for r in world.motion_log()] == ["hand_open_left", "wave_hand"] | Assertion | Checks [r['action_id'] for r in world.motion_log()] == ['hand_open_left', 'wave_hand']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | def test_capability_filtering_unsupported_capability_is_rejected(world): | Function definition | Binds test_capability_filtering_unsupported_capability_is_rejected with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_capability_filtering_unsupported_capability_is_rejected |
| 165 | for robot in ("booster_t2", "unitree_r1"): | Iteration | Binds robot for members of ('booster_t2', 'unitree_r1'). | Repeats the enclosed operations in test_capability_filtering_unsupported_capability_is_rejected. | Loop body |
| 166 | task = world.plan("go to 1 2", robot=robot) | Assignment / annotation | Updates task from world.plan('go to 1 2', robot=robot). | Evaluated in test_capability_filtering_unsupported_capability_is_rejected; state changes may affect later calls. | task |
| 167 | assert (task["status"], task["reason"]) == ("REJECTED", "unsupported_capability") | Assertion | Checks (task['status'], task['reason']) == ('REJECTED', 'unsupported_capability'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 168 | world.tasks.planner = ScriptedPlanner(steps({"kind": "manipulation", "action_id": "hand_open_left"})) | Assignment / annotation | Updates world.tasks.planner from ScriptedPlanner(steps({'kind': 'manipulation', 'action_id': 'hand_open_left'})). | Evaluated in test_capability_filtering_unsupported_capability_is_rejected; state changes may affect later calls. | world.tasks.planner |
| 169 | task = world.plan("open hand", robot="unitree_r1")  # a Booster action on a robot without manipulation | Assignment / annotation | Updates task from world.plan('open hand', robot='unitree_r1'). | Evaluated in test_capability_filtering_unsupported_capability_is_rejected; state changes may affect later calls. | task |
| 170 | assert (task["status"], task["reason"]) == ("REJECTED", "unsupported_capability") | Assertion | Checks (task['status'], task['reason']) == ('REJECTED', 'unsupported_capability'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 171 | assert code(world.run(task)) == (409, "COMMAND_DISABLED") | API call | Invokes world.run with the resolved arguments. | task. Runs in test_capability_filtering_unsupported_capability_is_rejected. | world.run |
| 172 | assert world.motion_log("unitree_r1") == [] and world.motion_log() == [] | Assertion | Checks world.motion_log('unitree_r1') == [] and world.motion_log() == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | def test_the_mock_planner_never_substitutes_a_missing_action(world): | Function definition | Binds test_the_mock_planner_never_substitutes_a_missing_action with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_the_mock_planner_never_substitutes_a_missing_action |
| 176 | task = world.plan("open the hand", robot="unitree_r1") | Assignment / annotation | Updates task from world.plan('open the hand', robot='unitree_r1'). | Evaluated in test_the_mock_planner_never_substitutes_a_missing_action; state changes may affect later calls. | task |
| 177 | assert [s["kind"] for s in task["steps"]] == ["report", "report"] | Assertion | Checks [s['kind'] for s in task['steps']] == ['report', 'report']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 178 | assert "No hand_open action" in task["steps"][0]["description"] | Assertion | Checks 'No hand_open action' in task['steps'][0]['description']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 | @pytest.mark.parametrize("robot,intent,action", [ | Function or method call | Applies pytest.mark.parametrize to 'robot,intent,action', [('booster_t2', 'damp the motors', 'mode_damping'), ('unitree_r1', 'zero torque', 'zero_torque'), ('unitree_r1', 'damp', …. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 182 | ("booster_t2", "damp the motors", "mode_damping"), | Statement / continuation | Contributes ("booster_t2", "damp the motors", "mode_damping"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | ("unitree_r1", "zero torque", "zero_torque"), | Statement / continuation | Contributes ("unitree_r1", "zero torque", "zero_torque"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | ("unitree_r1", "damp", "damp"), | Statement / continuation | Contributes ("unitree_r1", "damp", "damp"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | ("unitree_r1", "lie down", "stand_to_lie"), | Statement / continuation | Contributes ("unitree_r1", "lie down", "stand_to_lie"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | def test_hazardous_actions_are_blocked(world, robot, intent, action): | Function definition | Binds test_hazardous_actions_are_blocked with arguments world, robot, intent, action . | Defines the callable during module or class initialization; body runs on invocation. | test_hazardous_actions_are_blocked |
| 188 | task = world.plan(intent, "dry_run", robot=robot) | Assignment / annotation | Updates task from world.plan(intent, 'dry_run', robot=robot). | Evaluated in test_hazardous_actions_are_blocked; state changes may affect later calls. | task |
| 189 | step = next(s for s in task["steps"] if s["kind"] == "motion") | Assignment / annotation | Updates step from next((s for s in task['steps'] if s['kind'] == 'motion')). | Evaluated in test_hazardous_actions_are_blocked; state changes may affect later calls. | step |
| 190 | assert step["action_id"] == action and (step["status"], step["reason"]) == ("BLOCKED", "action_protected") | Assertion | Checks step['action_id'] == action and (step['status'], step['reason']) == ('BLOCKED', 'action_protected'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 191 | assert (task["status"], task["reason"]) == ("REJECTED", "action_protected") | Assertion | Checks (task['status'], task['reason']) == ('REJECTED', 'action_protected'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 192 | r = world.run(task) | API call | Invokes world.run with the resolved arguments. | task. Runs in test_hazardous_actions_are_blocked. | world.run |
| 193 | assert code(r) == (409, "COMMAND_DISABLED") and r.json()["detail"]["details"]["reason"] == "task_conflict" | Assertion | Checks code(r) == (409, 'COMMAND_DISABLED') and r.json()['detail']['details']['reason'] == 'task_conflict'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 194 | assert world.motion_log(robot) == [] | Assertion | Checks world.motion_log(robot) == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | def test_physical_is_rejected_and_the_ai_cannot_enable_it(world): | Function definition | Binds test_physical_is_rejected_and_the_ai_cannot_enable_it with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_physical_is_rejected_and_the_ai_cannot_enable_it |
| 198 | task = world.plan("wave", "physical") | Assignment / annotation | Updates task from world.plan('wave', 'physical'). | Evaluated in test_physical_is_rejected_and_the_ai_cannot_enable_it; state changes may affect later calls. | task |
| 199 | assert (task["status"], task["reason"]) == ("REJECTED", "physical_execution_disabled") | Assertion | Checks (task['status'], task['reason']) == ('REJECTED', 'physical_execution_disabled'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 200 | assert set(statuses(task)) == {"BLOCKED"} | Assertion | Checks set(statuses(task)) == {'BLOCKED'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 201 | assert code(world.run(task)) == (409, "COMMAND_DISABLED") | API call | Invokes world.run with the resolved arguments. | task. Runs in test_physical_is_rejected_and_the_ai_cannot_enable_it. | world.run |
| 202 | for extra in ({"physical_enabled": True}, {"hardware_acceptance": "ACCEPTED"}, {"robot_id": "unitree_r1"}): | Iteration | Binds extra for members of ({'physical_enabled': True}, {'hardware_acceptance': 'ACCEPTED'}, {'robot_id': 'unitree_r1'}). | Repeats the enclosed operations in test_physical_is_rejected_and_the_ai_cannot_enable_it. | Loop body |
| 203 | assert world.client.post("/api/robots/booster_t2/ai/tasks", json={"intent": "wave", "mode": "dry_run", **extra}).status_code == 422 | Assertion | Checks world.client.post('/api/robots/booster_t2/ai/tasks', json={'intent': 'wave', 'mode': 'dry_run', **extra}).status_code == 422. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 204 | assert not world.context().physical_execution_allowed | Assertion | Checks not world.context().physical_execution_allowed. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 205 | assert world.motion_log() == [] and world.backend.starts == [] | Assertion | Checks world.motion_log() == [] and world.backend.starts == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | @pytest.mark.parametrize("raw", [ | Function or method call | Applies pytest.mark.parametrize to 'raw', [steps({'kind': 'motion', 'action_id': 'ChangeMode(RobotMode::kDamping)'}), steps({'kind': 'sdk_call', 'method': 'WaveHand'}), steps({'ki…. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 209 | steps({"kind": "motion", "action_id": "ChangeMode(RobotMode::kDamping)"}),  # an SDK call, not an id | Function or method call | Applies steps to {'kind': 'motion', 'action_id': 'ChangeMode(RobotMode::kDamping)'}. | Runs when module / file scope reaches the expression. | steps |
| 210 | steps({"kind": "sdk_call", "method": "WaveHand"}),  # unknown kind | Function or method call | Applies steps to {'kind': 'sdk_call', 'method': 'WaveHand'}. | Runs when module / file scope reaches the expression. | steps |
| 211 | steps({"kind": "motion", "action_id": "wave_hand", "sdk_method": "WaveHand"}),  # extra field | Function or method call | Applies steps to {'kind': 'motion', 'action_id': 'wave_hand', 'sdk_method': 'WaveHand'}. | Runs when module / file scope reaches the expression. | steps |
| 212 | steps({"kind": "report", "code": "import os; os.system('x')"}),  # code | Function or method call | Applies steps to {'kind': 'report', 'code': "import os; os.system('x')"}. | Runs when module / file scope reaches the expression. | steps |
| 213 | steps({"kind": "motion", "action_id": "wave_hand", "robot_id": "unitree_r1"}),  # retarget | Function or method call | Applies steps to {'kind': 'motion', 'action_id': 'wave_hand', 'robot_id': 'unitree_r1'}. | Runs when module / file scope reaches the expression. | steps |
| 214 | steps({"kind": "motion"}),  # no action | Function or method call | Applies steps to {'kind': 'motion'}. | Runs when module / file scope reaches the expression. | steps |
| 215 | steps({"kind": "manipulation", "action_id": "hand_open_left", "joints": [0.1, 0.2]}),  # joints | Function or method call | Applies steps to {'kind': 'manipulation', 'action_id': 'hand_open_left', 'joints': [0.1, 0.2]}. | Runs when module / file scope reaches the expression. | steps |
| 216 | {"steps": "wave"}, | Statement / continuation | Contributes {"steps": "wave"}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | "please wave", | Statement / continuation | Contributes "please wave", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | None, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 219 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | def test_malformed_proposals_are_rejected_before_anything_runs(world, raw): | Function definition | Binds test_malformed_proposals_are_rejected_before_anything_runs with arguments world, raw . | Defines the callable during module or class initialization; body runs on invocation. | test_malformed_proposals_are_rejected_before_anything_runs |
| 221 | world.tasks.planner = ScriptedPlanner(raw) | Assignment / annotation | Updates world.tasks.planner from ScriptedPlanner(raw). | Evaluated in test_malformed_proposals_are_rejected_before_anything_runs; state changes may affect later calls. | world.tasks.planner |
| 222 | task = world.plan("anything") | Assignment / annotation | Updates task from world.plan('anything'). | Evaluated in test_malformed_proposals_are_rejected_before_anything_runs; state changes may affect later calls. | task |
| 223 | assert (task["status"], task["reason"], task["steps"]) == ("REJECTED", "invalid_plan", []) | Assertion | Checks (task['status'], task['reason'], task['steps']) == ('REJECTED', 'invalid_plan', []). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 224 | assert world.motion_log() == [] | Assertion | Checks world.motion_log() == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 | @pytest.mark.parametrize("action_id", ["WaveHand", "LowCmd", "set_joint", "unitree_r1.wave_hand", "dance_x"]) | Function or method call | Applies pytest.mark.parametrize to 'action_id', ['WaveHand', 'LowCmd', 'set_joint', 'unitree_r1.wave_hand', 'dance_x']. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 228 | def test_an_id_outside_the_robot_catalog_is_an_invalid_plan(world, action_id): | Function definition | Binds test_an_id_outside_the_robot_catalog_is_an_invalid_plan with arguments world, action_id . | Defines the callable during module or class initialization; body runs on invocation. | test_an_id_outside_the_robot_catalog_is_an_invalid_plan |
| 229 | world.tasks.planner = ScriptedPlanner(steps({"kind": "motion", "action_id": action_id})) | Assignment / annotation | Updates world.tasks.planner from ScriptedPlanner(steps({'kind': 'motion', 'action_id': action_id})). | Evaluated in test_an_id_outside_the_robot_catalog_is_an_invalid_plan; state changes may affect later calls. | world.tasks.planner |
| 230 | task = world.plan("x") | Assignment / annotation | Updates task from world.plan('x'). | Evaluated in test_an_id_outside_the_robot_catalog_is_an_invalid_plan; state changes may affect later calls. | task |
| 231 | assert (task["status"], task["reason"]) == ("REJECTED", "invalid_plan") | Assertion | Checks (task['status'], task['reason']) == ('REJECTED', 'invalid_plan'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 232 | assert world.motion_log() == [] | Assertion | Checks world.motion_log() == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 235 | def test_an_empty_plan_is_rejected(world): | Function definition | Binds test_an_empty_plan_is_rejected with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_an_empty_plan_is_rejected |
| 236 | task = world.plan("sing a song") | Assignment / annotation | Updates task from world.plan('sing a song'). | Evaluated in test_an_empty_plan_is_rejected; state changes may affect later calls. | task |
| 237 | assert (task["status"], task["reason"]) == ("REJECTED", "invalid_plan") | Assertion | Checks (task['status'], task['reason']) == ('REJECTED', 'invalid_plan'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | def test_a_mode_the_action_does_not_offer_is_blocked(world): | Function definition | Binds test_a_mode_the_action_does_not_offer_is_blocked with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_a_mode_the_action_does_not_offer_is_blocked |
| 241 | task = world.plan("open the hand", "simulate")  # Booster hand actions: dry run only | Assignment / annotation | Updates task from world.plan('open the hand', 'simulate'). | Evaluated in test_a_mode_the_action_does_not_offer_is_blocked; state changes may affect later calls. | task |
| 242 | assert (task["status"], task["reason"]) == ("REJECTED", "mode_not_offered") | Assertion | Checks (task['status'], task['reason']) == ('REJECTED', 'mode_not_offered'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 243 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 | # ---- running: simulate, lifecycle, stale, unavailable, failure, cancel --------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | def test_simulate_runs_through_the_booster_action_port_step_by_step(world): | Function definition | Binds test_simulate_runs_through_the_booster_action_port_step_by_step with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_simulate_runs_through_the_booster_action_port_step_by_step |
| 249 | task = world.plan("wave", "simulate") | Assignment / annotation | Updates task from world.plan('wave', 'simulate'). | Evaluated in test_simulate_runs_through_the_booster_action_port_step_by_step; state changes may affect later calls. | task |
| 250 | running = world.run(task).json() | API call | Invokes world.run with the resolved arguments. | task. Runs in test_simulate_runs_through_the_booster_action_port_step_by_step. | world.run |
| 251 | assert running["status"] == "RUNNING" and statuses(running) == ["DONE", "RUNNING", "VALID"] | Assertion | Checks running['status'] == 'RUNNING' and statuses(running) == ['DONE', 'RUNNING', 'VALID']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 252 | assert [a for _, a in world.backend.starts] == ["wave_hand"] | Assertion | Checks [a for _, a in world.backend.starts] == ['wave_hand']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 253 | assert world.get(task).json()["status"] == "RUNNING"  # reads observe only | Assertion | Checks world.get(task).json()['status'] == 'RUNNING'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 254 | world.clock.advance(60) | Function or method call | Applies world.clock.advance to 60. | Runs when test_simulate_runs_through_the_booster_action_port_step_by_step reaches the expression. | world.clock.advance |
| 255 | observed = world.get(task).json() | Assignment / annotation | Updates observed from world.get(task).json(). | Evaluated in test_simulate_runs_through_the_booster_action_port_step_by_step; state changes may affect later calls. | observed |
| 256 | assert observed["status"] == "WAITING" and statuses(observed) == ["DONE", "DONE", "VALID"]  # next step needs a run | Assertion | Checks observed['status'] == 'WAITING' and statuses(observed) == ['DONE', 'DONE', 'VALID']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 257 | done = world.run(task).json() | API call | Invokes world.run with the resolved arguments. | task. Runs in test_simulate_runs_through_the_booster_action_port_step_by_step. | world.run |
| 258 | assert done["status"] == "COMPLETED" and done["steps"][1]["request_state"] == "COMPLETED" | Assertion | Checks done['status'] == 'COMPLETED' and done['steps'][1]['request_state'] == 'COMPLETED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 259 | assert len(world.backend.starts) == 1  # nothing dispatched twice | Assertion | Checks len(world.backend.starts) == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 262 | def test_a_failed_request_fails_the_task_and_skips_the_rest(): | Function definition | Binds test_a_failed_request_fails_the_task_and_skips_the_rest with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_failed_request_fails_the_task_and_skips_the_rest |
| 263 | with World(scenario="reject") as w: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 264 | task = w.plan("wave", "simulate") | Assignment / annotation | Updates task from w.plan('wave', 'simulate'). | Evaluated in test_a_failed_request_fails_the_task_and_skips_the_rest; state changes may affect later calls. | task |
| 265 | failed = w.run(task).json() | API call | Invokes w.run with the resolved arguments. | task. Runs in test_a_failed_request_fails_the_task_and_skips_the_rest. | w.run |
| 266 | assert (failed["status"], failed["reason"]) == ("FAILED", "request_failed") | Assertion | Checks (failed['status'], failed['reason']) == ('FAILED', 'request_failed'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 267 | assert statuses(failed) == ["DONE", "FAILED", "SKIPPED"] | Assertion | Checks statuses(failed) == ['DONE', 'FAILED', 'SKIPPED']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 | def test_a_closure_the_robot_rejects_fails_the_task(world): | Function definition | Binds test_a_closure_the_robot_rejects_fails_the_task with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_a_closure_the_robot_rejects_fails_the_task |
| 271 | world.tasks.planner = ScriptedPlanner(steps({"kind": "manipulation", "action_id": "hand_grasp_left", "closure": 1.7}, | Assignment / annotation | Updates world.tasks.planner from ScriptedPlanner(steps({'kind': 'manipulation', 'action_id': 'hand_grasp_left', 'closure': 1.7}, {'kind': 'report'})). | Evaluated in test_a_closure_the_robot_rejects_fails_the_task; state changes may affect later calls. | world.tasks.planner |
| 272 | {"kind": "report"})) | Statement / continuation | Contributes {"kind": "report"})) to the surrounding expression, declaration or configuration. | Interpreted in test_a_closure_the_robot_rejects_fails_the_task; effects depend on adjacent lines. | Enclosing construct |
| 273 | failed = world.run(world.plan("grasp")).json() | API call | Invokes world.run with the resolved arguments. | world.plan('grasp'). Runs in test_a_closure_the_robot_rejects_fails_the_task. | world.run |
| 274 | assert failed["status"] == "FAILED" and failed["steps"][0]["request_state"] == "REJECTED" | Assertion | Checks failed['status'] == 'FAILED' and failed['steps'][0]['request_state'] == 'REJECTED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 275 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 | def test_runtime_unavailable_is_reported(world): | Function definition | Binds test_runtime_unavailable_is_reported with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_runtime_unavailable_is_reported |
| 278 | task = world.plan("wave", "simulate") | Assignment / annotation | Updates task from world.plan('wave', 'simulate'). | Evaluated in test_runtime_unavailable_is_reported; state changes may affect later calls. | task |
| 279 | world.backend.down = "simulation service stopped" | Assignment / annotation | Updates world.backend.down from 'simulation service stopped'. | Evaluated in test_runtime_unavailable_is_reported; state changes may affect later calls. | world.backend.down |
| 280 | rejected = world.run(task).json() | API call | Invokes world.run with the resolved arguments. | task. Runs in test_runtime_unavailable_is_reported. | world.run |
| 281 | assert (rejected["status"], rejected["reason"]) == ("REJECTED", "runtime_unavailable") | Assertion | Checks (rejected['status'], rejected['reason']) == ('REJECTED', 'runtime_unavailable'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 282 | assert "simulation service stopped" in rejected["detail"] | Assertion | Checks 'simulation service stopped' in rejected['detail']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 283 | assert world.backend.starts == [] | Assertion | Checks world.backend.starts == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 284 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | def test_stale_state_is_not_acted_on(): | Function definition | Binds test_stale_state_is_not_acted_on with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_stale_state_is_not_acted_on |
| 287 | with World(cache=t2_cache(age_s=5.0)) as w: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 288 | failed = w.run(w.plan("check status and wave")).json() | API call | Invokes w.run with the resolved arguments. | w.plan('check status and wave'). Runs in test_stale_state_is_not_acted_on. | w.run |
| 289 | assert (failed["status"], failed["reason"]) == ("FAILED", "stale_context") | Assertion | Checks (failed['status'], failed['reason']) == ('FAILED', 'stale_context'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 290 | assert failed["steps"][0]["status"] == "FAILED" and all(s == "SKIPPED" for s in statuses(failed)[1:]) | Assertion | Checks failed['steps'][0]['status'] == 'FAILED' and all((s == 'SKIPPED' for s in statuses(failed)[1:])). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 291 | assert w.motion_log() == [] | Assertion | Checks w.motion_log() == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 292 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 293 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 294 | def test_cancellation_stops_orchestration(world): | Function definition | Binds test_cancellation_stops_orchestration with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_cancellation_stops_orchestration |
| 295 | task = world.plan("wave and wave", "simulate") | Assignment / annotation | Updates task from world.plan('wave and wave', 'simulate'). | Evaluated in test_cancellation_stops_orchestration; state changes may affect later calls. | task |
| 296 | running = world.run(task).json() | API call | Invokes world.run with the resolved arguments. | task. Runs in test_cancellation_stops_orchestration. | world.run |
| 297 | assert running["status"] == "RUNNING" | Assertion | Checks running['status'] == 'RUNNING'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 298 | cancelled = world.client.post(f"/api/robots/booster_t2/ai/tasks/{task['task_id']}/cancel").json() | Assignment / annotation | Updates cancelled from world.client.post(f'/api/robots/booster_t2/ai/tasks/{task['task_id']}/cancel').json(). | Evaluated in test_cancellation_stops_orchestration; state changes may affect later calls. | cancelled |
| 299 | assert cancelled["status"] == "CANCELLED" | Assertion | Checks cancelled['status'] == 'CANCELLED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 300 | assert "continues under the robot's own lifecycle" in cancelled["steps"][1]["detail"] | Assertion | Checks "continues under the robot's own lifecycle" in cancelled['steps'][1]['detail']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 301 | assert code(world.run(task)) == (409, "COMMAND_DISABLED") | API call | Invokes world.run with the resolved arguments. | task. Runs in test_cancellation_stops_orchestration. | world.run |
| 302 | assert len(world.backend.starts) == 1 | Assertion | Checks len(world.backend.starts) == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 303 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 304 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 305 | def test_one_started_task_at_a_time_per_robot(world): | Function definition | Binds test_one_started_task_at_a_time_per_robot with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_one_started_task_at_a_time_per_robot |
| 306 | first, second = world.plan("wave", "simulate"), world.plan("wave", "simulate") | Assignment / annotation | Updates (first, second) from (world.plan('wave', 'simulate'), world.plan('wave', 'simulate')). | Evaluated in test_one_started_task_at_a_time_per_robot; state changes may affect later calls. | (first, second) |
| 307 | assert world.run(first).json()["status"] == "RUNNING" | API call | Invokes world.run with the resolved arguments. | first. Runs in test_one_started_task_at_a_time_per_robot. | world.run |
| 308 | r = world.run(second) | API call | Invokes world.run with the resolved arguments. | second. Runs in test_one_started_task_at_a_time_per_robot. | world.run |
| 309 | assert code(r) == (409, "COMMAND_DISABLED") and r.json()["detail"]["details"]["reason"] == "task_conflict" | Assertion | Checks code(r) == (409, 'COMMAND_DISABLED') and r.json()['detail']['details']['reason'] == 'task_conflict'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 310 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 311 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 312 | # ---- robots: explicit target, ownership, switch ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 313 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 314 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 315 | def test_commands_need_an_explicit_robot(world): | Function definition | Binds test_commands_need_an_explicit_robot with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_commands_need_an_explicit_robot |
| 316 | assert world.client.get("/api/robots/active/ai/context").json()["robot_id"] == "booster_t2" | Assertion | Checks world.client.get('/api/robots/active/ai/context').json()['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 317 | assert code(world.client.post("/api/robots/active/ai/tasks", json={"intent": "wave"})) == (400, "EXPLICIT_ROBOT_REQUIRED") | Assertion | Checks code(world.client.post('/api/robots/active/ai/tasks', json={'intent': 'wave'})) == (400, 'EXPLICIT_ROBOT_REQUIRED'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 318 | task = world.plan("wave") | Assignment / annotation | Updates task from world.plan('wave'). | Evaluated in test_commands_need_an_explicit_robot; state changes may affect later calls. | task |
| 319 | assert code(world.client.post(f"/api/robots/active/ai/tasks/{task['task_id']}/run")) == (400, "EXPLICIT_ROBOT_REQUIRED") | Assertion | Checks code(world.client.post(f'/api/robots/active/ai/tasks/{task['task_id']}/run')) == (400, 'EXPLICIT_ROBOT_REQUIRED'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 320 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 321 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 322 | def test_a_task_never_executes_on_another_robot(world): | Function definition | Binds test_a_task_never_executes_on_another_robot with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_a_task_never_executes_on_another_robot |
| 323 | task = world.plan("wave") | Assignment / annotation | Updates task from world.plan('wave'). | Evaluated in test_a_task_never_executes_on_another_robot; state changes may affect later calls. | task |
| 324 | for verb in ("run", "cancel"): | Iteration | Binds verb for members of ('run', 'cancel'). | Repeats the enclosed operations in test_a_task_never_executes_on_another_robot. | Loop body |
| 325 | assert code(world.client.post(f"/api/robots/unitree_r1/ai/tasks/{task['task_id']}/{verb}")) == (404, "NOT_FOUND") | Assertion | Checks code(world.client.post(f'/api/robots/unitree_r1/ai/tasks/{task['task_id']}/{verb}')) == (404, 'NOT_FOUND'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 326 | assert code(world.get(task, robot="unitree_r1")) == (404, "NOT_FOUND") | Assertion | Checks code(world.get(task, robot='unitree_r1')) == (404, 'NOT_FOUND'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 327 | assert world.client.get("/api/robots/unitree_r1/ai/tasks").json()["tasks"] == [] | Assertion | Checks world.client.get('/api/robots/unitree_r1/ai/tasks').json()['tasks'] == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 328 | assert world.motion_log("unitree_r1") == [] and world.motion_log() == [] | Assertion | Checks world.motion_log('unitree_r1') == [] and world.motion_log() == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 329 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 330 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 331 | def test_a_robot_switch_keeps_the_task_with_its_robot_and_sends_nothing(world): | Function definition | Binds test_a_robot_switch_keeps_the_task_with_its_robot_and_sends_nothing with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_a_robot_switch_keeps_the_task_with_its_robot_and_sends_nothing |
| 332 | task = world.plan("wave") | Assignment / annotation | Updates task from world.plan('wave'). | Evaluated in test_a_robot_switch_keeps_the_task_with_its_robot_and_sends_nothing; state changes may affect later calls. | task |
| 333 | world.select("unitree_r1") | Function or method call | Applies world.select to 'unitree_r1'. | Runs when test_a_robot_switch_keeps_the_task_with_its_robot_and_sends_nothing reaches the expression. | world.select |
| 334 | waiting = world.run(task).json() | API call | Invokes world.run with the resolved arguments. | task. Runs in test_a_robot_switch_keeps_the_task_with_its_robot_and_sends_nothing. | world.run |
| 335 | assert (waiting["status"], waiting["reason"], waiting["robot_id"]) == ("WAITING", "robot_switched", "booster_t2") | Assertion | Checks (waiting['status'], waiting['reason'], waiting['robot_id']) == ('WAITING', 'robot_switched', 'booster_t2'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 336 | assert world.motion_log() == [] and world.motion_log("unitree_r1") == [] | Assertion | Checks world.motion_log() == [] and world.motion_log('unitree_r1') == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 337 | assert world.context("unitree_r1").current_task is None | Assertion | Checks world.context('unitree_r1').current_task is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 338 | world.select("booster_t2") | Function or method call | Applies world.select to 'booster_t2'. | Runs when test_a_robot_switch_keeps_the_task_with_its_robot_and_sends_nothing reaches the expression. | world.select |
| 339 | assert world.client.get("/api/robots/booster_t2/ai/tasks").json()["tasks"][0]["task_id"] == task["task_id"] | Assertion | Checks world.client.get('/api/robots/booster_t2/ai/tasks').json()['tasks'][0]['task_id'] == task['task_id']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 340 | assert world.run(task).json()["status"] == "COMPLETED"  # explicit run continues it | API call | Invokes world.run with the resolved arguments. | task. Runs in test_a_robot_switch_keeps_the_task_with_its_robot_and_sends_nothing. | world.run |
| 341 | assert [r["robot_id"] for r in world.motion_log()] == ["booster_t2"] | Assertion | Checks [r['robot_id'] for r in world.motion_log()] == ['booster_t2']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 342 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 343 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 344 | def test_a_task_proposed_for_a_robot_that_is_not_selected_is_validated_not_ready(world): | Function definition | Binds test_a_task_proposed_for_a_robot_that_is_not_selected_is_validated_not_ready with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_a_task_proposed_for_a_robot_that_is_not_selected_is_validated_not_ready |
| 345 | task = world.plan("wave", "simulate", robot="unitree_r1") | Assignment / annotation | Updates task from world.plan('wave', 'simulate', robot='unitree_r1'). | Evaluated in test_a_task_proposed_for_a_robot_that_is_not_selected_is_validated_not_ready; state changes may affect later calls. | task |
| 346 | assert task["status"] == "VALIDATED" and "not the active robot" in task["detail"] | Assertion | Checks task['status'] == 'VALIDATED' and 'not the active robot' in task['detail']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 347 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 348 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 349 | def test_recent_task_history_is_per_robot_newest_first_and_bounded(world): | Function definition | Binds test_recent_task_history_is_per_robot_newest_first_and_bounded with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | test_recent_task_history_is_per_robot_newest_first_and_bounded |
| 350 | ids = [world.plan("wave")["task_id"] for _ in range(22)] | Assignment / annotation | Updates ids from [world.plan('wave')['task_id'] for _ in range(22)]. | Evaluated in test_recent_task_history_is_per_robot_newest_first_and_bounded; state changes may affect later calls. | ids |
| 351 | world.plan("wave", robot="unitree_r1") | Function or method call | Applies world.plan to 'wave'. | Runs when test_recent_task_history_is_per_robot_newest_first_and_bounded reaches the expression. | world.plan |
| 352 | listed = world.client.get("/api/robots/booster_t2/ai/tasks").json() | Assignment / annotation | Updates listed from world.client.get('/api/robots/booster_t2/ai/tasks').json(). | Evaluated in test_recent_task_history_is_per_robot_newest_first_and_bounded; state changes may affect later calls. | listed |
| 353 | assert [t["task_id"] for t in listed["tasks"]] == ids[::-1][:20] | Assertion | Checks [t['task_id'] for t in listed['tasks']] == ids[::-1][:20]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 354 | assert listed["planner"] == "mock" and "no LLM" in listed["planner_detail"] | Assertion | Checks listed['planner'] == 'mock' and 'no LLM' in listed['planner_detail']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 355 | assert {t["robot_id"] for t in world.client.get("/api/robots/unitree_r1/ai/tasks").json()["tasks"]} == {"unitree_r1"} | Assertion | Checks {t['robot_id'] for t in world.client.get('/api/robots/unitree_r1/ai/tasks').json()['tasks']} == {'unitree_r1'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 356 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 357 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 358 | # ---- models and architecture ------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 359 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 360 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 361 | def test_a_plan_step_has_no_field_for_sdk_methods_code_or_joints(): | Function definition | Binds test_a_plan_step_has_no_field_for_sdk_methods_code_or_joints with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_plan_step_has_no_field_for_sdk_methods_code_or_joints |
| 362 | assert set(ProposedStep.model_fields) == {"kind", "description", "action_id", "target", "pose", "closure", "condition"} | Assertion | Checks set(ProposedStep.model_fields) == {'kind', 'description', 'action_id', 'target', 'pose', 'closure', 'condition'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 363 | assert set(TaskProposalRequest.model_fields) == {"request_id", "intent", "mode"} | Assertion | Checks set(TaskProposalRequest.model_fields) == {'request_id', 'intent', 'mode'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 364 | with pytest.raises(ValidationError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 365 | PlanProposal.model_validate(steps(*[{"kind": "report"}] * 13))  # bounded | Function or method call | Applies PlanProposal.model_validate to steps(*[{'kind': 'report'}] * 13). | Runs when test_a_plan_step_has_no_field_for_sdk_methods_code_or_joints reaches the expression. | PlanProposal.model_validate |
| 366 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 367 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 368 | AI_MODULES = ("models/ai_tasks.py", "services/ai_planner.py", "services/task_service.py") | Assignment / annotation | Updates AI_MODULES from ('models/ai_tasks.py', 'services/ai_planner.py', 'services/task_service.py'). | Evaluated in module / file scope; state changes may affect later calls. | AI_MODULES |
| 369 | VENDOR = ("booster_robotics_sdk", "unitree_sdk2py", "rclpy", "booster_interface", "unitree_r1", "booster_t2_actions", "cyclonedds") | Assignment / annotation | Updates VENDOR from ('booster_robotics_sdk', 'unitree_sdk2py', 'rclpy', 'booster_interface', 'unitree_r1', 'booster_t2_actions', 'cyclonedds'). | Evaluated in module / file scope; state changes may affect later calls. | VENDOR |
| 370 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 371 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 372 | def _imports(rel): | Function definition | Binds _imports with arguments rel . | Defines the callable during module or class initialization; body runs on invocation. | _imports |
| 373 | for node in ast.walk(ast.parse((APP / rel).read_text(encoding="utf-8"))): | API call | Invokes (APP / rel).read_text with the resolved arguments. | encoding='utf-8'. Runs in _imports. | (APP / rel).read_text |
| 374 | if isinstance(node, ast.Import): | Conditional | Checks isinstance(node, ast.Import). | Only the matching branch executes in _imports. | Branch body |
| 375 | yield from (a.name for a in node.names) | Statement / continuation | Contributes yield from (a.name for a in node.names) to the surrounding expression, declaration or configuration. | Interpreted in _imports; effects depend on adjacent lines. | Enclosing construct |
| 376 | elif isinstance(node, ast.ImportFrom) and node.module: | Conditional | Checks isinstance(node, ast.ImportFrom) and node.module. | Only the matching branch executes in _imports. | Branch body |
| 377 | yield node.module | Statement / continuation | Contributes yield node.module to the surrounding expression, declaration or configuration. | Interpreted in _imports; effects depend on adjacent lines. | Enclosing construct |
| 378 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 379 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 380 | def test_ai_modules_import_no_vendor_sdk_runtime_or_robot_package(): | Function definition | Binds test_ai_modules_import_no_vendor_sdk_runtime_or_robot_package with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_ai_modules_import_no_vendor_sdk_runtime_or_robot_package |
| 381 | for rel in AI_MODULES: | Iteration | Binds rel for members of AI_MODULES. | Repeats the enclosed operations in test_ai_modules_import_no_vendor_sdk_runtime_or_robot_package. | Loop body |
| 382 | for name in _imports(rel): | Iteration | Binds name for members of _imports(rel). | Repeats the enclosed operations in test_ai_modules_import_no_vendor_sdk_runtime_or_robot_package. | Loop body |
| 383 | assert not name.startswith(VENDOR), f"{rel} imports {name}" | Assertion | Checks not name.startswith(VENDOR). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 384 | assert not name.startswith("app.robots"), f"{rel} imports {name}: the AI layer uses common services only" | Assertion | Checks not name.startswith('app.robots'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 385 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 386 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 387 | def test_the_ai_layer_cannot_touch_the_physical_policy_or_acceptance(): | Function definition | Binds test_the_ai_layer_cannot_touch_the_physical_policy_or_acceptance with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_ai_layer_cannot_touch_the_physical_policy_or_acceptance |
| 388 | for rel in AI_MODULES: | Iteration | Binds rel for members of AI_MODULES. | Repeats the enclosed operations in test_the_ai_layer_cannot_touch_the_physical_policy_or_acceptance. | Loop body |
| 389 | tree = ast.parse((APP / rel).read_text(encoding="utf-8")) | API call | Invokes (APP / rel).read_text with the resolved arguments. | encoding='utf-8'. Runs in test_the_ai_layer_cannot_touch_the_physical_policy_or_acceptance. | (APP / rel).read_text |
| 390 | names = {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)} \| {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)} | Assignment / annotation | Updates names from {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)} \| {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}. | Evaluated in test_the_ai_layer_cannot_touch_the_physical_policy_or_acceptance; state changes may affect later calls. | names |
| 391 | assert not names & {"policy_enabled", "acceptance", "PhysicalExecutionPolicy", "physical_enabled", "require", "enable"}, rel | Assertion | Checks not names & {'policy_enabled', 'acceptance', 'PhysicalExecutionPolicy', 'physical_enabled', 'require', 'enable'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 392 | calls = {getattr(n.func, "attr", getattr(n.func, "id", "")) for n in ast.walk(tree) if isinstance(n, ast.Call)} | Assignment / annotation | Updates calls from {getattr(n.func, 'attr', getattr(n.func, 'id', '')) for n in ast.walk(tree) if isinstance(n, ast.Call)}. | Evaluated in test_the_ai_layer_cannot_touch_the_physical_policy_or_acceptance; state changes may affect later calls. | calls |
| 393 | assert not calls & {"getattr", "eval", "exec", "__import__", "import_module", "call_command", "execute"}, rel | Assertion | Checks not calls & {'getattr', 'eval', 'exec', '__import__', 'import_module', 'call_command', 'execute'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 394 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 395 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 396 | def test_every_ai_command_goes_through_a_common_service(): | Function definition | Binds test_every_ai_command_goes_through_a_common_service with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_every_ai_command_goes_through_a_common_service |
| 397 | tree = ast.parse((APP / "services/task_service.py").read_text(encoding="utf-8")) | API call | Invokes (APP / 'services/task_service.py').read_text with the resolved arguments. | encoding='utf-8'. Runs in test_every_ai_command_goes_through_a_common_service. | (APP / 'services/task_service.py').read_text |
| 398 | dispatch = {ast.unparse(n.func) for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) | Assignment / annotation | Updates dispatch from {ast.unparse(n.func) for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and (n.func.attr in ('request', 'goal', 'cancel')…. | Evaluated in test_every_ai_command_goes_through_a_common_service; state changes may affect later calls. | dispatch |
| 399 | and n.func.attr in ("request", "goal", "cancel")} | Statement / continuation | Contributes and n.func.attr in ("request", "goal", "cancel")} to the surrounding expression, declaration or configuration. | Interpreted in test_every_ai_command_goes_through_a_common_service; effects depend on adjacent lines. | Enclosing construct |
| 400 | assert dispatch == {"self._motions.request", "self._manipulation.request", "self._navigation.goal"} | Assertion | Checks dispatch == {'self._motions.request', 'self._manipulation.request', 'self._navigation.goal'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-c341c5e24800af"></a>

#### 10.394 Booster_T2/dashboard/backend/tests/test_api.py

- Package and format — · python · test/development. 144 lines.
- Role test api — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/mock_feed.py](part_038.md#f-80c9480cc9dcd6), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/dashboard/backend/app/services/telemetry_hub.py](part_043.md#f-6c8306be2be8bc).
- Referenced by No incoming static filename match.
- Definitions test_health L4, test_mock_status_is_clearly_mock L11, test_teleop_flow_in_mock L24, test_cmd_vel_rejects_out_of_limit L38, test_cmd_vel_rejects_non_finite L48, test_logs_and_config L55, test_websocket_sends_hello_and_snapshot L69, test_ros_mode_without_data_does_not_invent_state L84, test_ros_mode_forwards_commands L96, test_ros_mode_unavailable_returns_503 L104, test_deadman_lease_releases L109, test_event_monitor_logs_recovery_as_info L118, test_config_reports_network_topics_and_execution_facts L133, test_config_has_no_write_endpoint L142.

**Original source with line numbers**

```python
    1  from app.robots.booster_t2.mock_feed import MOCK_BACKEND_NAME
    2  
    3  
    4  def test_health(mock_client):
    5      body = mock_client.get("/api/health").json()
    6      assert body["status"] == "ok"
    7      assert body["mode"] == "MOCK"
    8      assert body["ros_link"] == "MOCK"
    9  
   10  
   11  def test_mock_status_is_clearly_mock(mock_client):
   12      snap = mock_client.get("/api/status").json()
   13      assert snap["source"] == "MOCK"
   14      assert snap["connections"]["backend_ros"]["state"] == "MOCK"
   15      assert snap["connections"]["ros_robot"]["state"] == "MOCK"
   16      assert snap["robot"]["sdk"] == "MOCK"
   17      assert snap["bridge"]["backend_name"] == MOCK_BACKEND_NAME
   18      assert snap["robot"]["execution"] in {"DRY_RUN", "EXEC_REQUESTED"}
   19      assert any(a["message"].startswith("Mock mode") for a in snap["alerts"])
   20      assert len(snap["capabilities"]) == 11
   21      assert len(snap["health"]) == 8
   22  
   23  
   24  def test_teleop_flow_in_mock(mock_client):
   25      assert mock_client.post("/api/teleop/deadman", json={"held": True}).status_code == 200
   26      r = mock_client.post("/api/teleop/cmd-vel", json={"vx": 0.8, "vy": 0.3, "vyaw": 0.5})
   27      assert r.status_code == 200 and r.json()["forwarded"] is True
   28      status = mock_client.get("/api/teleop/status").json()
   29      assert status["state"] == "DRY_RUN"
   30      assert status["command"] == {"vx": 0.8, "vy": 0.3, "vyaw": 0.5}
   31      assert status["dry_run_only"] is True
   32      assert mock_client.post("/api/teleop/stop").status_code == 200
   33      status = mock_client.get("/api/teleop/status").json()
   34      assert status["stop_required"] is True
   35      assert status["deadman"] is False
   36  
   37  
   38  def test_cmd_vel_rejects_out_of_limit(mock_client):
   39      assert mock_client.post("/api/teleop/cmd-vel", json={"vx": 2.0, "vy": -0.5, "vyaw": 1.0}).status_code == 200
   40      r = mock_client.post("/api/teleop/cmd-vel", json={"vx": 2.01})
   41      assert r.status_code == 422
   42      assert r.json()["detail"]["code"] == "COMMAND_REJECTED"
   43      assert "vx" in r.json()["detail"]["message"]
   44      r = mock_client.post("/api/teleop/cmd-vel", json={"vyaw": -1.01})
   45      assert r.status_code == 422
   46  
   47  
   48  def test_cmd_vel_rejects_non_finite(mock_client):
   49      r = mock_client.post(
   50          "/api/teleop/cmd-vel", content='{"vx": NaN}', headers={"Content-Type": "application/json"}
   51      )
   52      assert r.status_code == 422
   53  
   54  
   55  def test_logs_and_config(mock_client):
   56      logs = mock_client.get("/api/logs").json()
   57      assert any("MOCK mode" in e["message"] for e in logs)
   58      mock_client.post("/api/teleop/cmd-vel", json={"vx": 2.01})
   59      warns = mock_client.get("/api/logs", params={"min_severity": "WARN", "subsystem": "teleop"}).json()
   60      assert any("rejected" in e["message"] for e in warns)
   61      cfg = mock_client.get("/api/config").json()
   62      assert cfg["mode"] == "MOCK"
   63      assert cfg["limits"] == {"vx_max": 2.0, "vy_max": 0.5, "vyaw_max": 1.0}
   64      assert cfg["teleop_defaults"] == {"vx": 0.8, "vy": 0.3, "vyaw": 0.5}
   65      assert cfg["identity"]["robot_model"] == "Booster T2"
   66      assert cfg["identity"]["workstation"]
   67  
   68  
   69  def test_websocket_sends_hello_and_snapshot(mock_client):
   70      with mock_client.websocket_connect("ws://127.0.0.1:8000/ws/telemetry") as ws:
   71          hello = ws.receive_json()
   72          assert hello["type"] == "hello" and hello["data"]["source"] == "MOCK"
   73          types = set()
   74          for _ in range(3):
   75              types.add(ws.receive_json()["type"])
   76              if "snapshot" in types:
   77                  break
   78          assert "snapshot" in types
   79  
   80  
   81  # -- ROS mode (fake feed) ---------------------------------------------------
   82  
   83  
   84  def test_ros_mode_without_data_does_not_invent_state(ros_client):
   85      snap = ros_client.get("/api/status").json()
   86      assert snap["source"] == "ROS"
   87      assert snap["robot"]["robot_mode"] is None
   88      assert snap["robot"]["sdk"] == "UNKNOWN"
   89      assert snap["robot"]["execution"] == "UNAVAILABLE"
   90      assert snap["robot"]["application_state"] == "UNKNOWN"
   91      assert snap["teleop"]["state"] == "UNAVAILABLE"
   92      assert snap["bridge"]["freshness"]["received"] is False
   93      assert any("No bridge status" in a["message"] for a in snap["alerts"])
   94  
   95  
   96  def test_ros_mode_forwards_commands(live_ros_client, ros_feed):
   97      live_ros_client.post("/api/teleop/deadman", json={"held": True})
   98      live_ros_client.post("/api/teleop/cmd-vel", json={"vx": 0.08})
   99      live_ros_client.post("/api/teleop/stop")
  100      assert ros_feed.published[:2] == [("deadman", True), ("cmd_vel", 0.08, 0.0, 0.0)]
  101      assert ros_feed.published[2:] == [("cmd_vel", 0.0, 0.0, 0.0), ("deadman", False), ("execute", False)]
  102  
  103  
  104  def test_ros_mode_unavailable_returns_503(ros_client, ros_feed):
  105      ros_feed.fail = True
  106      assert ros_client.post("/api/teleop/stop").status_code == 503
  107  
  108  
  109  def test_deadman_lease_releases(live_ros_client, ros_feed):
  110      services = live_ros_client.app.state.services
  111      live_ros_client.post("/api/teleop/deadman", json={"held": True})
  112      services.teleop._deadman_refreshed -= 5.0
  113      services.teleop.enforce_deadman_lease()
  114      assert ros_feed.published[-1] == ("deadman", False)
  115  
  116  
  117  
  118  def test_event_monitor_logs_recovery_as_info(ros_client):
  119      from app.models.status import Severity
  120      from app.services.log_service import LogService
  121      from app.services.telemetry_hub import EventMonitor
  122  
  123      logs = LogService(100)
  124      monitor = EventMonitor(logs)
  125      monitor._previous["backend_ros"] = "DISCONNECTED"
  126      monitor._previous["topic:bridge status"] = "FRESH"
  127      monitor.observe(ros_client.app.state.services.status.snapshot())
  128      entries = {(e.severity, e.message) for e in logs.query()}
  129      assert (Severity.INFO, "Backend<->ROS link: DISCONNECTED -> CONNECTED") in entries
  130      assert (Severity.WARN, "Topic bridge status: FRESH -> NO_DATA") in entries
  131  
  132  
  133  def test_config_reports_network_topics_and_execution_facts(mock_client):
  134      cfg = mock_client.get("/api/config").json()
  135      assert cfg["network"]["host"] == "127.0.0.1" and cfg["network"]["local_only"] is True
  136      assert cfg["robot_topics"]["ai_subtitle"] == "/ai_subtitle"
  137      assert cfg["execution"]["physical_execution_enabled"] is False
  138      assert cfg["execution"]["motion_execution_path"] is True  # simulation through the Booster action interface
  139      assert cfg["stale_thresholds_ms"]["robot_state"] == 1000
  140  
  141  
  142  def test_config_has_no_write_endpoint(mock_client):
  143      for method in ("post", "put", "patch", "delete"):
  144          assert getattr(mock_client, method)("/api/config").status_code == 405
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | from app.robots.booster_t2.mock_feed import MOCK_BACKEND_NAME | Python import | from app.robots.booster_t2.mock_feed import MOCK_BACKEND_NAME | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | def test_health(mock_client): | Function definition | Binds test_health with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_health |
| 5 | body = mock_client.get("/api/health").json() | Assignment / annotation | Updates body from mock_client.get('/api/health').json(). | Evaluated in test_health; state changes may affect later calls. | body |
| 6 | assert body["status"] == "ok" | Assertion | Checks body['status'] == 'ok'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 7 | assert body["mode"] == "MOCK" | Assertion | Checks body['mode'] == 'MOCK'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 8 | assert body["ros_link"] == "MOCK" | Assertion | Checks body['ros_link'] == 'MOCK'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | def test_mock_status_is_clearly_mock(mock_client): | Function definition | Binds test_mock_status_is_clearly_mock with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_mock_status_is_clearly_mock |
| 12 | snap = mock_client.get("/api/status").json() | Assignment / annotation | Updates snap from mock_client.get('/api/status').json(). | Evaluated in test_mock_status_is_clearly_mock; state changes may affect later calls. | snap |
| 13 | assert snap["source"] == "MOCK" | Assertion | Checks snap['source'] == 'MOCK'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 14 | assert snap["connections"]["backend_ros"]["state"] == "MOCK" | Assertion | Checks snap['connections']['backend_ros']['state'] == 'MOCK'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 15 | assert snap["connections"]["ros_robot"]["state"] == "MOCK" | Assertion | Checks snap['connections']['ros_robot']['state'] == 'MOCK'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 16 | assert snap["robot"]["sdk"] == "MOCK" | Assertion | Checks snap['robot']['sdk'] == 'MOCK'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 17 | assert snap["bridge"]["backend_name"] == MOCK_BACKEND_NAME | Assertion | Checks snap['bridge']['backend_name'] == MOCK_BACKEND_NAME. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 18 | assert snap["robot"]["execution"] in {"DRY_RUN", "EXEC_REQUESTED"} | Assertion | Checks snap['robot']['execution'] in {'DRY_RUN', 'EXEC_REQUESTED'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 19 | assert any(a["message"].startswith("Mock mode") for a in snap["alerts"]) | Assertion | Checks any((a['message'].startswith('Mock mode') for a in snap['alerts'])). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 20 | assert len(snap["capabilities"]) == 11 | Assertion | Checks len(snap['capabilities']) == 11. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 21 | assert len(snap["health"]) == 8 | Assertion | Checks len(snap['health']) == 8. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | def test_teleop_flow_in_mock(mock_client): | Function definition | Binds test_teleop_flow_in_mock with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_teleop_flow_in_mock |
| 25 | assert mock_client.post("/api/teleop/deadman", json={"held": True}).status_code == 200 | Assertion | Checks mock_client.post('/api/teleop/deadman', json={'held': True}).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 26 | r = mock_client.post("/api/teleop/cmd-vel", json={"vx": 0.8, "vy": 0.3, "vyaw": 0.5}) | Assignment / annotation | Updates r from mock_client.post('/api/teleop/cmd-vel', json={'vx': 0.8, 'vy': 0.3, 'vyaw': 0.5}). | Evaluated in test_teleop_flow_in_mock; state changes may affect later calls. | r |
| 27 | assert r.status_code == 200 and r.json()["forwarded"] is True | Assertion | Checks r.status_code == 200 and r.json()['forwarded'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 28 | status = mock_client.get("/api/teleop/status").json() | Assignment / annotation | Updates status from mock_client.get('/api/teleop/status').json(). | Evaluated in test_teleop_flow_in_mock; state changes may affect later calls. | status |
| 29 | assert status["state"] == "DRY_RUN" | Assertion | Checks status['state'] == 'DRY_RUN'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 30 | assert status["command"] == {"vx": 0.8, "vy": 0.3, "vyaw": 0.5} | Assertion | Checks status['command'] == {'vx': 0.8, 'vy': 0.3, 'vyaw': 0.5}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 31 | assert status["dry_run_only"] is True | Assertion | Checks status['dry_run_only'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 32 | assert mock_client.post("/api/teleop/stop").status_code == 200 | Assertion | Checks mock_client.post('/api/teleop/stop').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 33 | status = mock_client.get("/api/teleop/status").json() | Assignment / annotation | Updates status from mock_client.get('/api/teleop/status').json(). | Evaluated in test_teleop_flow_in_mock; state changes may affect later calls. | status |
| 34 | assert status["stop_required"] is True | Assertion | Checks status['stop_required'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 35 | assert status["deadman"] is False | Assertion | Checks status['deadman'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | def test_cmd_vel_rejects_out_of_limit(mock_client): | Function definition | Binds test_cmd_vel_rejects_out_of_limit with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_cmd_vel_rejects_out_of_limit |
| 39 | assert mock_client.post("/api/teleop/cmd-vel", json={"vx": 2.0, "vy": -0.5, "vyaw": 1.0}).status_code == 200 | Assertion | Checks mock_client.post('/api/teleop/cmd-vel', json={'vx': 2.0, 'vy': -0.5, 'vyaw': 1.0}).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 40 | r = mock_client.post("/api/teleop/cmd-vel", json={"vx": 2.01}) | Assignment / annotation | Updates r from mock_client.post('/api/teleop/cmd-vel', json={'vx': 2.01}). | Evaluated in test_cmd_vel_rejects_out_of_limit; state changes may affect later calls. | r |
| 41 | assert r.status_code == 422 | Assertion | Checks r.status_code == 422. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 42 | assert r.json()["detail"]["code"] == "COMMAND_REJECTED" | Assertion | Checks r.json()['detail']['code'] == 'COMMAND_REJECTED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 43 | assert "vx" in r.json()["detail"]["message"] | Assertion | Checks 'vx' in r.json()['detail']['message']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 44 | r = mock_client.post("/api/teleop/cmd-vel", json={"vyaw": -1.01}) | Assignment / annotation | Updates r from mock_client.post('/api/teleop/cmd-vel', json={'vyaw': -1.01}). | Evaluated in test_cmd_vel_rejects_out_of_limit; state changes may affect later calls. | r |
| 45 | assert r.status_code == 422 | Assertion | Checks r.status_code == 422. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | def test_cmd_vel_rejects_non_finite(mock_client): | Function definition | Binds test_cmd_vel_rejects_non_finite with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_cmd_vel_rejects_non_finite |
| 49 | r = mock_client.post( | Assignment / annotation | Updates r from mock_client.post('/api/teleop/cmd-vel', content='{"vx": NaN}', headers={'Content-Type': 'application/json'}). | Evaluated in test_cmd_vel_rejects_non_finite; state changes may affect later calls. | r |
| 50 | "/api/teleop/cmd-vel", content='{"vx": NaN}', headers={"Content-Type": "application/json"} | Statement / continuation | Contributes "/api/teleop/cmd-vel", content='{"vx": NaN}', headers={"Content-Type": "application/json"} to the surrounding expression, declaration or configuration. | Interpreted in test_cmd_vel_rejects_non_finite; effects depend on adjacent lines. | Enclosing construct |
| 51 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | assert r.status_code == 422 | Assertion | Checks r.status_code == 422. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | def test_logs_and_config(mock_client): | Function definition | Binds test_logs_and_config with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_logs_and_config |
| 56 | logs = mock_client.get("/api/logs").json() | Assignment / annotation | Updates logs from mock_client.get('/api/logs').json(). | Evaluated in test_logs_and_config; state changes may affect later calls. | logs |
| 57 | assert any("MOCK mode" in e["message"] for e in logs) | Assertion | Checks any(('MOCK mode' in e['message'] for e in logs)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 58 | mock_client.post("/api/teleop/cmd-vel", json={"vx": 2.01}) | Function or method call | Applies mock_client.post to '/api/teleop/cmd-vel'. | Runs when test_logs_and_config reaches the expression. | mock_client.post |
| 59 | warns = mock_client.get("/api/logs", params={"min_severity": "WARN", "subsystem": "teleop"}).json() | Assignment / annotation | Updates warns from mock_client.get('/api/logs', params={'min_severity': 'WARN', 'subsystem': 'teleop'}).json(). | Evaluated in test_logs_and_config; state changes may affect later calls. | warns |
| 60 | assert any("rejected" in e["message"] for e in warns) | Assertion | Checks any(('rejected' in e['message'] for e in warns)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 61 | cfg = mock_client.get("/api/config").json() | Assignment / annotation | Updates cfg from mock_client.get('/api/config').json(). | Evaluated in test_logs_and_config; state changes may affect later calls. | cfg |
| 62 | assert cfg["mode"] == "MOCK" | Assertion | Checks cfg['mode'] == 'MOCK'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 63 | assert cfg["limits"] == {"vx_max": 2.0, "vy_max": 0.5, "vyaw_max": 1.0} | Assertion | Checks cfg['limits'] == {'vx_max': 2.0, 'vy_max': 0.5, 'vyaw_max': 1.0}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 64 | assert cfg["teleop_defaults"] == {"vx": 0.8, "vy": 0.3, "vyaw": 0.5} | Assertion | Checks cfg['teleop_defaults'] == {'vx': 0.8, 'vy': 0.3, 'vyaw': 0.5}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 65 | assert cfg["identity"]["robot_model"] == "Booster T2" | Assertion | Checks cfg['identity']['robot_model'] == 'Booster T2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 66 | assert cfg["identity"]["workstation"] | Assertion | Checks cfg['identity']['workstation']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | def test_websocket_sends_hello_and_snapshot(mock_client): | Function definition | Binds test_websocket_sends_hello_and_snapshot with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_websocket_sends_hello_and_snapshot |
| 70 | with mock_client.websocket_connect("ws://127.0.0.1:8000/ws/telemetry") as ws: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 71 | hello = ws.receive_json() | Assignment / annotation | Updates hello from ws.receive_json(). | Evaluated in test_websocket_sends_hello_and_snapshot; state changes may affect later calls. | hello |
| 72 | assert hello["type"] == "hello" and hello["data"]["source"] == "MOCK" | Assertion | Checks hello['type'] == 'hello' and hello['data']['source'] == 'MOCK'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 73 | types = set() | Assignment / annotation | Updates types from set(). | Evaluated in test_websocket_sends_hello_and_snapshot; state changes may affect later calls. | types |
| 74 | for _ in range(3): | Iteration | Binds _ for members of range(3). | Repeats the enclosed operations in test_websocket_sends_hello_and_snapshot. | Loop body |
| 75 | types.add(ws.receive_json()["type"]) | Function or method call | Applies types.add to ws.receive_json()['type']. | Runs when test_websocket_sends_hello_and_snapshot reaches the expression. | types.add |
| 76 | if "snapshot" in types: | Conditional | Checks 'snapshot' in types. | Only the matching branch executes in test_websocket_sends_hello_and_snapshot. | Branch body |
| 77 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in test_websocket_sends_hello_and_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 78 | assert "snapshot" in types | Assertion | Checks 'snapshot' in types. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | # -- ROS mode (fake feed) --------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | def test_ros_mode_without_data_does_not_invent_state(ros_client): | Function definition | Binds test_ros_mode_without_data_does_not_invent_state with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_ros_mode_without_data_does_not_invent_state |
| 85 | snap = ros_client.get("/api/status").json() | Assignment / annotation | Updates snap from ros_client.get('/api/status').json(). | Evaluated in test_ros_mode_without_data_does_not_invent_state; state changes may affect later calls. | snap |
| 86 | assert snap["source"] == "ROS" | Assertion | Checks snap['source'] == 'ROS'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 87 | assert snap["robot"]["robot_mode"] is None | Assertion | Checks snap['robot']['robot_mode'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 88 | assert snap["robot"]["sdk"] == "UNKNOWN" | Assertion | Checks snap['robot']['sdk'] == 'UNKNOWN'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 89 | assert snap["robot"]["execution"] == "UNAVAILABLE" | Assertion | Checks snap['robot']['execution'] == 'UNAVAILABLE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 90 | assert snap["robot"]["application_state"] == "UNKNOWN" | Assertion | Checks snap['robot']['application_state'] == 'UNKNOWN'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 91 | assert snap["teleop"]["state"] == "UNAVAILABLE" | Assertion | Checks snap['teleop']['state'] == 'UNAVAILABLE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 92 | assert snap["bridge"]["freshness"]["received"] is False | Assertion | Checks snap['bridge']['freshness']['received'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 93 | assert any("No bridge status" in a["message"] for a in snap["alerts"]) | Assertion | Checks any(('No bridge status' in a['message'] for a in snap['alerts'])). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | def test_ros_mode_forwards_commands(live_ros_client, ros_feed): | Function definition | Binds test_ros_mode_forwards_commands with arguments live_ros_client, ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_ros_mode_forwards_commands |
| 97 | live_ros_client.post("/api/teleop/deadman", json={"held": True}) | Function or method call | Applies live_ros_client.post to '/api/teleop/deadman'. | Runs when test_ros_mode_forwards_commands reaches the expression. | live_ros_client.post |
| 98 | live_ros_client.post("/api/teleop/cmd-vel", json={"vx": 0.08}) | Function or method call | Applies live_ros_client.post to '/api/teleop/cmd-vel'. | Runs when test_ros_mode_forwards_commands reaches the expression. | live_ros_client.post |
| 99 | live_ros_client.post("/api/teleop/stop") | Function or method call | Applies live_ros_client.post to '/api/teleop/stop'. | Runs when test_ros_mode_forwards_commands reaches the expression. | live_ros_client.post |
| 100 | assert ros_feed.published[:2] == [("deadman", True), ("cmd_vel", 0.08, 0.0, 0.0)] | Assertion | Checks ros_feed.published[:2] == [('deadman', True), ('cmd_vel', 0.08, 0.0, 0.0)]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 101 | assert ros_feed.published[2:] == [("cmd_vel", 0.0, 0.0, 0.0), ("deadman", False), ("execute", False)] | Assertion | Checks ros_feed.published[2:] == [('cmd_vel', 0.0, 0.0, 0.0), ('deadman', False), ('execute', False)]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | def test_ros_mode_unavailable_returns_503(ros_client, ros_feed): | Function definition | Binds test_ros_mode_unavailable_returns_503 with arguments ros_client, ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_ros_mode_unavailable_returns_503 |
| 105 | ros_feed.fail = True | Assignment / annotation | Updates ros_feed.fail from True. | Evaluated in test_ros_mode_unavailable_returns_503; state changes may affect later calls. | ros_feed.fail |
| 106 | assert ros_client.post("/api/teleop/stop").status_code == 503 | Assertion | Checks ros_client.post('/api/teleop/stop').status_code == 503. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | def test_deadman_lease_releases(live_ros_client, ros_feed): | Function definition | Binds test_deadman_lease_releases with arguments live_ros_client, ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_deadman_lease_releases |
| 110 | services = live_ros_client.app.state.services | Assignment / annotation | Updates services from live_ros_client.app.state.services. | Evaluated in test_deadman_lease_releases; state changes may affect later calls. | services |
| 111 | live_ros_client.post("/api/teleop/deadman", json={"held": True}) | Function or method call | Applies live_ros_client.post to '/api/teleop/deadman'. | Runs when test_deadman_lease_releases reaches the expression. | live_ros_client.post |
| 112 | services.teleop._deadman_refreshed -= 5.0 | Assignment / annotation | Updates services.teleop._deadman_refreshed from 5.0. | Evaluated in test_deadman_lease_releases; state changes may affect later calls. | services.teleop._deadman_refreshed |
| 113 | services.teleop.enforce_deadman_lease() | Function or method call | Applies services.teleop.enforce_deadman_lease to the configured arguments. | Runs when test_deadman_lease_releases reaches the expression. | services.teleop.enforce_deadman_lease |
| 114 | assert ros_feed.published[-1] == ("deadman", False) | Assertion | Checks ros_feed.published[-1] == ('deadman', False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | def test_event_monitor_logs_recovery_as_info(ros_client): | Function definition | Binds test_event_monitor_logs_recovery_as_info with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_event_monitor_logs_recovery_as_info |
| 119 | from app.models.status import Severity | Python import | from app.models.status import Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 120 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 121 | from app.services.telemetry_hub import EventMonitor | Python import | from app.services.telemetry_hub import EventMonitor | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | logs = LogService(100) | Assignment / annotation | Updates logs from LogService(100). | Evaluated in test_event_monitor_logs_recovery_as_info; state changes may affect later calls. | logs |
| 124 | monitor = EventMonitor(logs) | Assignment / annotation | Updates monitor from EventMonitor(logs). | Evaluated in test_event_monitor_logs_recovery_as_info; state changes may affect later calls. | monitor |
| 125 | monitor._previous["backend_ros"] = "DISCONNECTED" | Assignment / annotation | Updates monitor._previous['backend_ros'] from 'DISCONNECTED'. | Evaluated in test_event_monitor_logs_recovery_as_info; state changes may affect later calls. | monitor._previous['backend_ros'] |
| 126 | monitor._previous["topic:bridge status"] = "FRESH" | Assignment / annotation | Updates monitor._previous['topic:bridge status'] from 'FRESH'. | Evaluated in test_event_monitor_logs_recovery_as_info; state changes may affect later calls. | monitor._previous['topic:bridge status'] |
| 127 | monitor.observe(ros_client.app.state.services.status.snapshot()) | Function or method call | Applies monitor.observe to ros_client.app.state.services.status.snapshot(). | Runs when test_event_monitor_logs_recovery_as_info reaches the expression. | monitor.observe |
| 128 | entries = {(e.severity, e.message) for e in logs.query()} | Assignment / annotation | Updates entries from {(e.severity, e.message) for e in logs.query()}. | Evaluated in test_event_monitor_logs_recovery_as_info; state changes may affect later calls. | entries |
| 129 | assert (Severity.INFO, "Backend&lt;-&gt;ROS link: DISCONNECTED -&gt; CONNECTED") in entries | Assertion | Checks (Severity.INFO, 'Backend&lt;-&gt;ROS link: DISCONNECTED -&gt; CONNECTED') in entries. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 130 | assert (Severity.WARN, "Topic bridge status: FRESH -&gt; NO_DATA") in entries | Assertion | Checks (Severity.WARN, 'Topic bridge status: FRESH -&gt; NO_DATA') in entries. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | def test_config_reports_network_topics_and_execution_facts(mock_client): | Function definition | Binds test_config_reports_network_topics_and_execution_facts with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_config_reports_network_topics_and_execution_facts |
| 134 | cfg = mock_client.get("/api/config").json() | Assignment / annotation | Updates cfg from mock_client.get('/api/config').json(). | Evaluated in test_config_reports_network_topics_and_execution_facts; state changes may affect later calls. | cfg |
| 135 | assert cfg["network"]["host"] == "127.0.0.1" and cfg["network"]["local_only"] is True | Assertion | Checks cfg['network']['host'] == '127.0.0.1' and cfg['network']['local_only'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 136 | assert cfg["robot_topics"]["ai_subtitle"] == "/ai_subtitle" | Assertion | Checks cfg['robot_topics']['ai_subtitle'] == '/ai_subtitle'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 137 | assert cfg["execution"]["physical_execution_enabled"] is False | Assertion | Checks cfg['execution']['physical_execution_enabled'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 138 | assert cfg["execution"]["motion_execution_path"] is True  # simulation through the Booster action interface | Assertion | Checks cfg['execution']['motion_execution_path'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 139 | assert cfg["stale_thresholds_ms"]["robot_state"] == 1000 | Assertion | Checks cfg['stale_thresholds_ms']['robot_state'] == 1000. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | def test_config_has_no_write_endpoint(mock_client): | Function definition | Binds test_config_has_no_write_endpoint with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_config_has_no_write_endpoint |
| 143 | for method in ("post", "put", "patch", "delete"): | Iteration | Binds method for members of ('post', 'put', 'patch', 'delete'). | Repeats the enclosed operations in test_config_has_no_write_endpoint. | Loop body |
| 144 | assert getattr(mock_client, method)("/api/config").status_code == 405 | Assertion | Checks getattr(mock_client, method)('/api/config').status_code == 405. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-4aa0f0462f9d10"></a>

#### 10.395 Booster_T2/dashboard/backend/tests/test_architecture_rules.py

- Package and format — · python · test/development. 121 lines.
- Role Stage 01 architecture lock: the dashboard never reaches a vendor SDK or a.
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions _modules L26, _docstring_nodes L30, _is_forbidden_module L40, _violations L44, test_scan_covers_the_backend L86, test_no_vendor_sdk_or_low_level_command_path_in_dashboard L93, test_guard_detects_forbidden_patterns L98, add L50.

**Original source with line numbers**

```python
    1  """Stage 01 architecture lock: the dashboard never reaches a vendor SDK or a
    2  low-level command path (docs/stage01_dashboard_architecture.md, section 7).
    3  
    4  Checks every module under app/ with the AST, so docstrings and comments that
    5  say "no LowCmd" do not count; only real imports, names and topic strings do.
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  import ast
   11  import re
   12  from pathlib import Path
   13  
   14  APP = Path(__file__).resolve().parents[1] / "app"
   15  
   16  # Vendor SDKs are reached only through each robot's existing runtime.
   17  FORBIDDEN_MODULE_ROOTS = ("unitree_sdk2py", "booster_robotics_sdk")
   18  
   19  # Joint/motor-level command message types (Unitree LowCmd_, Booster LowCmd/MotorCmd).
   20  FORBIDDEN_NAMES = {"LowCmd", "LowCmd_", "MotorCmd", "MotorCmd_"}
   21  
   22  # Low-level command topics, as a whole string value.
   23  FORBIDDEN_TOPIC = re.compile(r"^/?(rt/)?(lowcmd|joint_ctrl|arm_sdk)$", re.IGNORECASE)
   24  
   25  
   26  def _modules() -> list[Path]:
   27      return sorted(APP.rglob("*.py"))
   28  
   29  
   30  def _docstring_nodes(tree: ast.AST) -> set[int]:
   31      ids: set[int] = set()
   32      for node in ast.walk(tree):
   33          if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
   34              body = node.body
   35              if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant):
   36                  ids.add(id(body[0].value))
   37      return ids
   38  
   39  
   40  def _is_forbidden_module(name: str | None) -> bool:
   41      return bool(name) and name.split(".")[0].startswith(FORBIDDEN_MODULE_ROOTS)
   42  
   43  
   44  def _violations(path: Path) -> list[str]:
   45      tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
   46      docstrings = _docstring_nodes(tree)
   47      label = path.relative_to(APP.parent) if path.is_relative_to(APP.parent) else path.name
   48      found: list[str] = []
   49  
   50      def add(node: ast.AST, what: str) -> None:
   51          found.append(f"{label}:{getattr(node, 'lineno', '?')}: {what}")
   52  
   53      for node in ast.walk(tree):
   54          if isinstance(node, ast.Import):
   55              for alias in node.names:
   56                  if _is_forbidden_module(alias.name):
   57                      add(node, f"imports {alias.name}")
   58          elif isinstance(node, ast.ImportFrom):
   59              if _is_forbidden_module(node.module):
   60                  add(node, f"imports from {node.module}")
   61              for alias in node.names:
   62                  if alias.name in FORBIDDEN_NAMES:
   63                      add(node, f"imports {alias.name}")
   64          elif isinstance(node, ast.Call):
   65              # importlib.import_module("unitree_sdk2py...") / __import__(...)
   66              func = node.func
   67              fname = func.attr if isinstance(func, ast.Attribute) else getattr(func, "id", "")
   68              if fname in {"import_module", "__import__"} and node.args:
   69                  arg = node.args[0]
   70                  if isinstance(arg, ast.Constant) and isinstance(arg.value, str) and _is_forbidden_module(arg.value):
   71                      add(node, f"dynamically imports {arg.value}")
   72          elif isinstance(node, ast.Name) and node.id in FORBIDDEN_NAMES:
   73              add(node, f"uses {node.id}")
   74          elif isinstance(node, ast.Attribute) and node.attr in FORBIDDEN_NAMES:
   75              add(node, f"uses .{node.attr}")
   76          elif (
   77              isinstance(node, ast.Constant)
   78              and isinstance(node.value, str)
   79              and id(node) not in docstrings
   80              and FORBIDDEN_TOPIC.match(node.value.strip())
   81          ):
   82              add(node, f"references low-level topic {node.value!r}")
   83      return found
   84  
   85  
   86  def test_scan_covers_the_backend() -> None:
   87      names = {p.relative_to(APP).as_posix() for p in _modules()}
   88      assert {"main.py", "robots/unitree_r1/adapter.py", "robots/unitree_r1/runtime.py", "robots/booster_t2/adapter.py", "robots/booster_t2/ros/teleop_bridge.py"} <= names
   89      # Stage 06 common API modules
   90      assert {"api/errors.py", "api/robot_scoped.py", "services/robot_scope.py", "models/common.py"} <= names
   91  
   92  
   93  def test_no_vendor_sdk_or_low_level_command_path_in_dashboard() -> None:
   94      violations = [v for path in _modules() for v in _violations(path)]
   95      assert violations == [], "Architecture rule broken:\n" + "\n".join(violations)
   96  
   97  
   98  def test_guard_detects_forbidden_patterns(tmp_path: Path) -> None:
   99      sample = tmp_path / "sample.py"
  100      sample.write_text(
  101          '"""Docstring mentioning LowCmd and rt/lowcmd is fine."""\n'
  102          "import unitree_sdk2py.core.channel\n"
  103          "from booster_robotics_sdk_python import B1LocoClient\n"
  104          "from unitree_sdk2py.idl.unitree_hg.msg.dds_ import LowCmd_\n"
  105          "from importlib import import_module\n"
  106          'import_module("unitree_sdk2py")\n'
  107          'TOPIC = "rt/lowcmd"\n'
  108          'JOINTS = "/joint_ctrl"\n',
  109          encoding="utf-8",
  110      )
  111      joined = "\n".join(_violations(sample))
  112      for expected in (
  113          "imports unitree_sdk2py.core.channel",
  114          "imports from booster_robotics_sdk_python",
  115          "imports LowCmd_",
  116          "dynamically imports unitree_sdk2py",
  117          "'rt/lowcmd'",
  118          "'/joint_ctrl'",
  119      ):
  120          assert expected in joined
  121      assert ":1:" not in joined  # the docstring is not flagged
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 01 architecture lock: the dashboard never reaches a vendor SDK or a | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 | low-level command path (docs/stage01_dashboard_architecture.md, section 7). | Statement / continuation | Contributes low-level command path (docs/stage01_dashboard_architecture.md, section 7). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | Checks every module under app/ with the AST, so docstrings and comments that | Statement / continuation | Contributes Checks every module under app/ with the AST, so docstrings and comments that to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | say "no LowCmd" do not count; only real imports, names and topic strings do. | Statement / continuation | Contributes say "no LowCmd" do not count; only real imports, names and topic strings do. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | import re | Python import | import re | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | APP = Path(__file__).resolve().parents[1] / "app" | Assignment / annotation | Updates APP from Path(__file__).resolve().parents[1] / 'app'. | Evaluated in module / file scope; state changes may affect later calls. | APP |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | # Vendor SDKs are reached only through each robot's existing runtime. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 | FORBIDDEN_MODULE_ROOTS = ("unitree_sdk2py", "booster_robotics_sdk") | Assignment / annotation | Updates FORBIDDEN_MODULE_ROOTS from ('unitree_sdk2py', 'booster_robotics_sdk'). | Evaluated in module / file scope; state changes may affect later calls. | FORBIDDEN_MODULE_ROOTS |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | # Joint/motor-level command message types (Unitree LowCmd_, Booster LowCmd/MotorCmd). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 20 | FORBIDDEN_NAMES = {"LowCmd", "LowCmd_", "MotorCmd", "MotorCmd_"} | Assignment / annotation | Updates FORBIDDEN_NAMES from {'LowCmd', 'LowCmd_', 'MotorCmd', 'MotorCmd_'}. | Evaluated in module / file scope; state changes may affect later calls. | FORBIDDEN_NAMES |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | # Low-level command topics, as a whole string value. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 23 | FORBIDDEN_TOPIC = re.compile(r"^/?(rt/)?(lowcmd\|joint_ctrl\|arm_sdk)$", re.IGNORECASE) | Assignment / annotation | Updates FORBIDDEN_TOPIC from re.compile('^/?(rt/)?(lowcmd\|joint_ctrl\|arm_sdk)$', re.IGNORECASE). | Evaluated in module / file scope; state changes may affect later calls. | FORBIDDEN_TOPIC |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | def _modules() -&gt; list[Path]: | Function definition | Binds _modules with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | _modules |
| 27 | return sorted(APP.rglob("*.py")) | Return | Exits with sorted(APP.rglob('*.py')). | Control and any result return to the caller. | Caller |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | def _docstring_nodes(tree: ast.AST) -&gt; set[int]: | Function definition | Binds _docstring_nodes with arguments tree: ast.AST . | Defines the callable during module or class initialization; body runs on invocation. | _docstring_nodes |
| 31 | ids: set[int] = set() | Assignment / annotation | Updates ids from set(). | Evaluated in _docstring_nodes; state changes may affect later calls. | ids |
| 32 | for node in ast.walk(tree): | Iteration | Binds node for members of ast.walk(tree). | Repeats the enclosed operations in _docstring_nodes. | Loop body |
| 33 | if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)): | Conditional | Checks isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)). | Only the matching branch executes in _docstring_nodes. | Branch body |
| 34 | body = node.body | Assignment / annotation | Updates body from node.body. | Evaluated in _docstring_nodes; state changes may affect later calls. | body |
| 35 | if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant): | Conditional | Checks body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant). | Only the matching branch executes in _docstring_nodes. | Branch body |
| 36 | ids.add(id(body[0].value)) | Function or method call | Applies ids.add to id(body[0].value). | Runs when _docstring_nodes reaches the expression. | ids.add |
| 37 | return ids | Return | Exits with ids. | Control and any result return to the caller. | Caller |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | def _is_forbidden_module(name: str \| None) -&gt; bool: | Function definition | Binds _is_forbidden_module with arguments name: str \| None . | Defines the callable during module or class initialization; body runs on invocation. | _is_forbidden_module |
| 41 | return bool(name) and name.split(".")[0].startswith(FORBIDDEN_MODULE_ROOTS) | Return | Exits with bool(name) and name.split('.')[0].startswith(FORBIDDEN_MODULE_ROOTS). | Control and any result return to the caller. | Caller |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | def _violations(path: Path) -&gt; list[str]: | Function definition | Binds _violations with arguments path: Path . | Defines the callable during module or class initialization; body runs on invocation. | _violations |
| 45 | tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path)) | API call | Invokes path.read_text with the resolved arguments. | encoding='utf-8'. Runs in _violations. | path.read_text |
| 46 | docstrings = _docstring_nodes(tree) | Assignment / annotation | Updates docstrings from _docstring_nodes(tree). | Evaluated in _violations; state changes may affect later calls. | docstrings |
| 47 | label = path.relative_to(APP.parent) if path.is_relative_to(APP.parent) else path.name | Assignment / annotation | Updates label from path.relative_to(APP.parent) if path.is_relative_to(APP.parent) else path.name. | Evaluated in _violations; state changes may affect later calls. | label |
| 48 | found: list[str] = [] | Assignment / annotation | Updates found from []. | Evaluated in _violations; state changes may affect later calls. | found |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | def add(node: ast.AST, what: str) -&gt; None: | Function definition | Binds add with arguments node: ast.AST, what: str . | Defines the callable during module or class initialization; body runs on invocation. | add |
| 51 | found.append(f"{label}:{getattr(node, 'lineno', '?')}: {what}") | Function or method call | Applies found.append to f'{label}:{getattr(node, 'lineno', '?')}: {what}'. | Runs when _violations.add reaches the expression. | found.append |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | for node in ast.walk(tree): | Iteration | Binds node for members of ast.walk(tree). | Repeats the enclosed operations in _violations. | Loop body |
| 54 | if isinstance(node, ast.Import): | Conditional | Checks isinstance(node, ast.Import). | Only the matching branch executes in _violations. | Branch body |
| 55 | for alias in node.names: | Iteration | Binds alias for members of node.names. | Repeats the enclosed operations in _violations. | Loop body |
| 56 | if _is_forbidden_module(alias.name): | Conditional | Checks _is_forbidden_module(alias.name). | Only the matching branch executes in _violations. | Branch body |
| 57 | add(node, f"imports {alias.name}") | Function or method call | Applies add to node, f'imports {alias.name}'. | Runs when _violations reaches the expression. | add |
| 58 | elif isinstance(node, ast.ImportFrom): | Conditional | Checks isinstance(node, ast.ImportFrom). | Only the matching branch executes in _violations. | Branch body |
| 59 | if _is_forbidden_module(node.module): | Conditional | Checks _is_forbidden_module(node.module). | Only the matching branch executes in _violations. | Branch body |
| 60 | add(node, f"imports from {node.module}") | Function or method call | Applies add to node, f'imports from {node.module}'. | Runs when _violations reaches the expression. | add |
| 61 | for alias in node.names: | Iteration | Binds alias for members of node.names. | Repeats the enclosed operations in _violations. | Loop body |
| 62 | if alias.name in FORBIDDEN_NAMES: | Conditional | Checks alias.name in FORBIDDEN_NAMES. | Only the matching branch executes in _violations. | Branch body |
| 63 | add(node, f"imports {alias.name}") | Function or method call | Applies add to node, f'imports {alias.name}'. | Runs when _violations reaches the expression. | add |
| 64 | elif isinstance(node, ast.Call): | Conditional | Checks isinstance(node, ast.Call). | Only the matching branch executes in _violations. | Branch body |
| 65 | # importlib.import_module("unitree_sdk2py...") / __import__(...) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 | func = node.func | Assignment / annotation | Updates func from node.func. | Evaluated in _violations; state changes may affect later calls. | func |
| 67 | fname = func.attr if isinstance(func, ast.Attribute) else getattr(func, "id", "") | Assignment / annotation | Updates fname from func.attr if isinstance(func, ast.Attribute) else getattr(func, 'id', ''). | Evaluated in _violations; state changes may affect later calls. | fname |
| 68 | if fname in {"import_module", "__import__"} and node.args: | Conditional | Checks fname in {'import_module', '__import__'} and node.args. | Only the matching branch executes in _violations. | Branch body |
| 69 | arg = node.args[0] | Assignment / annotation | Updates arg from node.args[0]. | Evaluated in _violations; state changes may affect later calls. | arg |
| 70 | if isinstance(arg, ast.Constant) and isinstance(arg.value, str) and _is_forbidden_module(arg.value): | Conditional | Checks isinstance(arg, ast.Constant) and isinstance(arg.value, str) and _is_forbidden_module(arg.value). | Only the matching branch executes in _violations. | Branch body |
| 71 | add(node, f"dynamically imports {arg.value}") | Function or method call | Applies add to node, f'dynamically imports {arg.value}'. | Runs when _violations reaches the expression. | add |
| 72 | elif isinstance(node, ast.Name) and node.id in FORBIDDEN_NAMES: | Conditional | Checks isinstance(node, ast.Name) and node.id in FORBIDDEN_NAMES. | Only the matching branch executes in _violations. | Branch body |
| 73 | add(node, f"uses {node.id}") | Function or method call | Applies add to node, f'uses {node.id}'. | Runs when _violations reaches the expression. | add |
| 74 | elif isinstance(node, ast.Attribute) and node.attr in FORBIDDEN_NAMES: | Conditional | Checks isinstance(node, ast.Attribute) and node.attr in FORBIDDEN_NAMES. | Only the matching branch executes in _violations. | Branch body |
| 75 | add(node, f"uses .{node.attr}") | Function or method call | Applies add to node, f'uses .{node.attr}'. | Runs when _violations reaches the expression. | add |
| 76 | elif ( | Conditional | Checks isinstance(node, ast.Constant) and isinstance(node.value, str) and (id(node) not in docstrings) and FORBIDDEN_TOPIC.match(node.value.strip()). | Only the matching branch executes in _violations. | Branch body |
| 77 | isinstance(node, ast.Constant) | Function or method call | Applies isinstance to node, ast.Constant. | Runs when _violations reaches the expression. | isinstance |
| 78 | and isinstance(node.value, str) | Function or method call | Applies isinstance to node.value, str. | Runs when _violations reaches the expression. | isinstance |
| 79 | and id(node) not in docstrings | Function or method call | Applies id to node. | Runs when _violations reaches the expression. | id |
| 80 | and FORBIDDEN_TOPIC.match(node.value.strip()) | Function or method call | Applies FORBIDDEN_TOPIC.match to node.value.strip(). | Runs when _violations reaches the expression. | FORBIDDEN_TOPIC.match |
| 81 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in _violations; effects depend on adjacent lines. | Enclosing construct |
| 82 | add(node, f"references low-level topic {node.value!r}") | Function or method call | Applies add to node, f'references low-level topic {node.value!r}'. | Runs when _violations reaches the expression. | add |
| 83 | return found | Return | Exits with found. | Control and any result return to the caller. | Caller |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | def test_scan_covers_the_backend() -&gt; None: | Function definition | Binds test_scan_covers_the_backend with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_scan_covers_the_backend |
| 87 | names = {p.relative_to(APP).as_posix() for p in _modules()} | Assignment / annotation | Updates names from {p.relative_to(APP).as_posix() for p in _modules()}. | Evaluated in test_scan_covers_the_backend; state changes may affect later calls. | names |
| 88 | assert {"main.py", "robots/unitree_r1/adapter.py", "robots/unitree_r1/runtime.py", "robots/booster_t2/adapter.py", "robots/booster_t2/ros/teleop_bridge.py"} &lt;= names | Assertion | Checks {'main.py', 'robots/unitree_r1/adapter.py', 'robots/unitree_r1/runtime.py', 'robots/booster_t2/adapter.py', 'robots/booster_t2/ros/teleop_bridge.py'}…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 89 | # Stage 06 common API modules | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 90 | assert {"api/errors.py", "api/robot_scoped.py", "services/robot_scope.py", "models/common.py"} &lt;= names | Assertion | Checks {'api/errors.py', 'api/robot_scoped.py', 'services/robot_scope.py', 'models/common.py'} &lt;= names. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | def test_no_vendor_sdk_or_low_level_command_path_in_dashboard() -&gt; None: | Function definition | Binds test_no_vendor_sdk_or_low_level_command_path_in_dashboard with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_no_vendor_sdk_or_low_level_command_path_in_dashboard |
| 94 | violations = [v for path in _modules() for v in _violations(path)] | Assignment / annotation | Updates violations from [v for path in _modules() for v in _violations(path)]. | Evaluated in test_no_vendor_sdk_or_low_level_command_path_in_dashboard; state changes may affect later calls. | violations |
| 95 | assert violations == [], "Architecture rule broken:\\n" + "\\n".join(violations) | Assertion | Checks violations == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | def test_guard_detects_forbidden_patterns(tmp_path: Path) -&gt; None: | Function definition | Binds test_guard_detects_forbidden_patterns with arguments tmp_path: Path . | Defines the callable during module or class initialization; body runs on invocation. | test_guard_detects_forbidden_patterns |
| 99 | sample = tmp_path / "sample.py" | Assignment / annotation | Updates sample from tmp_path / 'sample.py'. | Evaluated in test_guard_detects_forbidden_patterns; state changes may affect later calls. | sample |
| 100 | sample.write_text( | Function or method call | Applies sample.write_text to '"""Docstring mentioning LowCmd and rt/lowcmd is fine."""\\nimport unitree_sdk2py.core.channel\\nfrom booster_robotics_sdk_python import B1LocoCli…. | Runs when test_guard_detects_forbidden_patterns reaches the expression. | sample.write_text |
| 101 | '"""Docstring mentioning LowCmd and rt/lowcmd is fine."""\\n' | Statement / continuation | Contributes '"""Docstring mentioning LowCmd and rt/lowcmd is fine."""\\n' to the surrounding expression, declaration or configuration. | Interpreted in test_guard_detects_forbidden_patterns; effects depend on adjacent lines. | Enclosing construct |
| 102 | "import unitree_sdk2py.core.channel\\n" | Statement / continuation | Contributes "import unitree_sdk2py.core.channel\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_guard_detects_forbidden_patterns; effects depend on adjacent lines. | Enclosing construct |
| 103 | "from booster_robotics_sdk_python import B1LocoClient\\n" | Statement / continuation | Contributes "from booster_robotics_sdk_python import B1LocoClient\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_guard_detects_forbidden_patterns; effects depend on adjacent lines. | Enclosing construct |
| 104 | "from unitree_sdk2py.idl.unitree_hg.msg.dds_ import LowCmd_\\n" | Statement / continuation | Contributes "from unitree_sdk2py.idl.unitree_hg.msg.dds_ import LowCmd_\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_guard_detects_forbidden_patterns; effects depend on adjacent lines. | Enclosing construct |
| 105 | "from importlib import import_module\\n" | Statement / continuation | Contributes "from importlib import import_module\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_guard_detects_forbidden_patterns; effects depend on adjacent lines. | Enclosing construct |
| 106 | 'import_module("unitree_sdk2py")\\n' | Statement / continuation | Contributes 'import_module("unitree_sdk2py")\\n' to the surrounding expression, declaration or configuration. | Interpreted in test_guard_detects_forbidden_patterns; effects depend on adjacent lines. | Enclosing construct |
| 107 | 'TOPIC = "rt/lowcmd"\\n' | Statement / continuation | Contributes 'TOPIC = "rt/lowcmd"\\n' to the surrounding expression, declaration or configuration. | Interpreted in test_guard_detects_forbidden_patterns; effects depend on adjacent lines. | Enclosing construct |
| 108 | 'JOINTS = "/joint_ctrl"\\n', | Statement / continuation | Contributes 'JOINTS = "/joint_ctrl"\\n', to the surrounding expression, declaration or configuration. | Interpreted in test_guard_detects_forbidden_patterns; effects depend on adjacent lines. | Enclosing construct |
| 109 | encoding="utf-8", | Statement / continuation | Contributes encoding="utf-8", to the surrounding expression, declaration or configuration. | Interpreted in test_guard_detects_forbidden_patterns; effects depend on adjacent lines. | Enclosing construct |
| 110 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 | joined = "\\n".join(_violations(sample)) | Assignment / annotation | Updates joined from '\\n'.join(_violations(sample)). | Evaluated in test_guard_detects_forbidden_patterns; state changes may affect later calls. | joined |
| 112 | for expected in ( | Iteration | Binds expected for members of ('imports unitree_sdk2py.core.channel', 'imports from booster_robotics_sdk_python', 'imports LowCmd_', 'dynamically imports unitree_sdk2py'…. | Repeats the enclosed operations in test_guard_detects_forbidden_patterns. | Loop body |
| 113 | "imports unitree_sdk2py.core.channel", | Statement / continuation | Contributes "imports unitree_sdk2py.core.channel", to the surrounding expression, declaration or configuration. | Interpreted in test_guard_detects_forbidden_patterns; effects depend on adjacent lines. | Enclosing construct |
| 114 | "imports from booster_robotics_sdk_python", | Statement / continuation | Contributes "imports from booster_robotics_sdk_python", to the surrounding expression, declaration or configuration. | Interpreted in test_guard_detects_forbidden_patterns; effects depend on adjacent lines. | Enclosing construct |
| 115 | "imports LowCmd_", | Statement / continuation | Contributes "imports LowCmd_", to the surrounding expression, declaration or configuration. | Interpreted in test_guard_detects_forbidden_patterns; effects depend on adjacent lines. | Enclosing construct |
| 116 | "dynamically imports unitree_sdk2py", | Statement / continuation | Contributes "dynamically imports unitree_sdk2py", to the surrounding expression, declaration or configuration. | Interpreted in test_guard_detects_forbidden_patterns; effects depend on adjacent lines. | Enclosing construct |
| 117 | "'rt/lowcmd'", | Statement / continuation | Contributes "'rt/lowcmd'", to the surrounding expression, declaration or configuration. | Interpreted in test_guard_detects_forbidden_patterns; effects depend on adjacent lines. | Enclosing construct |
| 118 | "'/joint_ctrl'", | Statement / continuation | Contributes "'/joint_ctrl'", to the surrounding expression, declaration or configuration. | Interpreted in test_guard_detects_forbidden_patterns; effects depend on adjacent lines. | Enclosing construct |
| 119 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in test_guard_detects_forbidden_patterns; effects depend on adjacent lines. | Enclosing construct |
| 120 | assert expected in joined | Assertion | Checks expected in joined. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 121 | assert ":1:" not in joined  # the docstring is not flagged | Assertion | Checks ':1:' not in joined. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-e2e7fd69426624"></a>

#### 10.396 Booster_T2/dashboard/backend/tests/test_booster_action_interface.py

- Package and format — · python · test/development. 70 lines.
- Role Stage 17: the dashboard reaches Booster actions only through the Booster.
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf), [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_catalog.py](part_038.md#f-4983490160a7bd).
- Referenced by No incoming static filename match.
- Definitions test_the_port_lives_in_the_booster_workspace_not_the_dashboard L21, test_every_approved_action_is_a_supported_dashboard_catalog_entry L27, test_protected_actions_match_the_catalog_hazards L37, test_the_dashboard_port_has_physical_execution_off L44, test_loading_the_port_imports_no_ros_or_sdk_in_a_fresh_interpreter L52, test_dashboard_code_names_no_loco_api_or_sdk_method L64.

**Original source with line numbers**

```python
    1  """Stage 17: the dashboard reaches Booster actions only through the Booster
    2  application's action port, loaded lazily from the Booster workspace.
    3  
    4  The port's own behaviour is tested in ``<booster_t2>/python/tests``; here: the
    5  boundary, the allowlist against the dashboard catalog, and import laziness.
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  import re
   11  import subprocess
   12  import sys
   13  from pathlib import Path
   14  
   15  from app.robots.booster_t2.actions import action_package_dir, create_action_port, load_action_package
   16  from app.robots.booster_t2.motion_catalog import BY_ID, T2Support
   17  
   18  BACKEND = Path(__file__).resolve().parents[1]
   19  
   20  
   21  def test_the_port_lives_in_the_booster_workspace_not_the_dashboard():
   22      package = Path(load_action_package().__file__).resolve()
   23      assert package.parent == (action_package_dir() / "booster_t2_actions").resolve()
   24      assert BACKEND.parent not in package.parents  # outside dashboard/
   25  
   26  
   27  def test_every_approved_action_is_a_supported_dashboard_catalog_entry():
   28      approved = load_action_package().APPROVED
   29      for action_id, spec in approved.items():
   30          entry = BY_ID[action_id]
   31          assert entry.support == T2Support.SUPPORTED, action_id
   32          assert entry.label == spec.label, action_id
   33          assert entry.sdk_call.startswith(spec.api + "("), (action_id, entry.sdk_call)
   34          assert entry.param is None, action_id  # no parameterised action is approved
   35  
   36  
   37  def test_protected_actions_match_the_catalog_hazards():
   38      port_pkg = load_action_package()
   39      protected = {a for a, s in port_pkg.APPROVED.items() if s.hazard == port_pkg.Hazard.PROTECTED}
   40      assert protected == {"mode_damping", "lie_down"}
   41      assert BY_ID["mode_damping"].hazard  # the catalog's own hazard note
   42  
   43  
   44  def test_the_dashboard_port_has_physical_execution_off(monkeypatch):
   45      for name in ("BOOSTER_T2_PHYSICAL", "DASHBOARD_PHYSICAL_EXECUTION", "DASHBOARD_BOOSTER_PHYSICAL"):
   46          monkeypatch.setenv(name, "1")
   47      facts = create_action_port().facts()
   48      assert facts.physical_enabled is False and facts.real_adapter is True and facts.hardware_reason
   49      assert facts.simulation is True and facts.cancel is False
   50  
   51  
   52  def test_loading_the_port_imports_no_ros_or_sdk_in_a_fresh_interpreter():
   53      code = (
   54          "import sys; sys.path.insert(0, %r)\n"
   55          "from app.robots.booster_t2.actions import create_action_port\n"
   56          "p = create_action_port(); p.facts(); p.approved()\n"
   57          "print(sorted({m.split('.')[0] for m in sys.modules} & {'rclpy', 'booster_interface', 'booster_robotics_sdk_python', 'unitree_sdk2py'}))"
   58          % str(BACKEND)
   59      )
   60      out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True, cwd=BACKEND).stdout
   61      assert out.strip() == "[]"
   62  
   63  
   64  def test_dashboard_code_names_no_loco_api_or_sdk_method():
   65      """API ids and SDK method names live in the Booster package only."""
   66      for path in sorted((BACKEND / "app").rglob("*.py")):
   67          if path.name == "motion_catalog.py":
   68              continue  # descriptive sdk_call text, display only
   69          text = path.read_text()
   70          assert not re.search(r"\b(LocoApiId|SendApiRequest|B1LocoClient|RpcService)\b", text), path
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 17: the dashboard reaches Booster actions only through the Booster | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 | application's action port, loaded lazily from the Booster workspace. | Statement / continuation | Contributes application's action port, loaded lazily from the Booster workspace. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | The port's own behaviour is tested in ``&lt;booster_t2&gt;/python/tests``; here: the | Statement / continuation | Contributes The port's own behaviour is tested in ``&lt;booster_t2&gt;/python/tests``; here: the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | boundary, the allowlist against the dashboard catalog, and import laziness. | Statement / continuation | Contributes boundary, the allowlist against the dashboard catalog, and import laziness. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | import re | Python import | import re | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | import subprocess | Python import | import subprocess | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from app.robots.booster_t2.actions import action_package_dir, create_action_port, load_action_package | Python import | from app.robots.booster_t2.actions import action_package_dir, create_action_port, load_action_package | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.robots.booster_t2.motion_catalog import BY_ID, T2Support | Python import | from app.robots.booster_t2.motion_catalog import BY_ID, T2Support | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | BACKEND = Path(__file__).resolve().parents[1] | Assignment / annotation | Updates BACKEND from Path(__file__).resolve().parents[1]. | Evaluated in module / file scope; state changes may affect later calls. | BACKEND |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | def test_the_port_lives_in_the_booster_workspace_not_the_dashboard(): | Function definition | Binds test_the_port_lives_in_the_booster_workspace_not_the_dashboard with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_port_lives_in_the_booster_workspace_not_the_dashboard |
| 22 | package = Path(load_action_package().__file__).resolve() | Assignment / annotation | Updates package from Path(load_action_package().__file__).resolve(). | Evaluated in test_the_port_lives_in_the_booster_workspace_not_the_dashboard; state changes may affect later calls. | package |
| 23 | assert package.parent == (action_package_dir() / "booster_t2_actions").resolve() | Assertion | Checks package.parent == (action_package_dir() / 'booster_t2_actions').resolve(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 24 | assert BACKEND.parent not in package.parents  # outside dashboard/ | Assertion | Checks BACKEND.parent not in package.parents. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | def test_every_approved_action_is_a_supported_dashboard_catalog_entry(): | Function definition | Binds test_every_approved_action_is_a_supported_dashboard_catalog_entry with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_every_approved_action_is_a_supported_dashboard_catalog_entry |
| 28 | approved = load_action_package().APPROVED | Assignment / annotation | Updates approved from load_action_package().APPROVED. | Evaluated in test_every_approved_action_is_a_supported_dashboard_catalog_entry; state changes may affect later calls. | approved |
| 29 | for action_id, spec in approved.items(): | Iteration | Binds (action_id, spec) for members of approved.items(). | Repeats the enclosed operations in test_every_approved_action_is_a_supported_dashboard_catalog_entry. | Loop body |
| 30 | entry = BY_ID[action_id] | Assignment / annotation | Updates entry from BY_ID[action_id]. | Evaluated in test_every_approved_action_is_a_supported_dashboard_catalog_entry; state changes may affect later calls. | entry |
| 31 | assert entry.support == T2Support.SUPPORTED, action_id | Assertion | Checks entry.support == T2Support.SUPPORTED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 32 | assert entry.label == spec.label, action_id | Assertion | Checks entry.label == spec.label. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 33 | assert entry.sdk_call.startswith(spec.api + "("), (action_id, entry.sdk_call) | Assertion | Checks entry.sdk_call.startswith(spec.api + '('). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 34 | assert entry.param is None, action_id  # no parameterised action is approved | Assertion | Checks entry.param is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | def test_protected_actions_match_the_catalog_hazards(): | Function definition | Binds test_protected_actions_match_the_catalog_hazards with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_protected_actions_match_the_catalog_hazards |
| 38 | port_pkg = load_action_package() | Assignment / annotation | Updates port_pkg from load_action_package(). | Evaluated in test_protected_actions_match_the_catalog_hazards; state changes may affect later calls. | port_pkg |
| 39 | protected = {a for a, s in port_pkg.APPROVED.items() if s.hazard == port_pkg.Hazard.PROTECTED} | Assignment / annotation | Updates protected from {a for a, s in port_pkg.APPROVED.items() if s.hazard == port_pkg.Hazard.PROTECTED}. | Evaluated in test_protected_actions_match_the_catalog_hazards; state changes may affect later calls. | protected |
| 40 | assert protected == {"mode_damping", "lie_down"} | Assertion | Checks protected == {'mode_damping', 'lie_down'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 41 | assert BY_ID["mode_damping"].hazard  # the catalog's own hazard note | Assertion | Checks BY_ID['mode_damping'].hazard. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | def test_the_dashboard_port_has_physical_execution_off(monkeypatch): | Function definition | Binds test_the_dashboard_port_has_physical_execution_off with arguments monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_the_dashboard_port_has_physical_execution_off |
| 45 | for name in ("BOOSTER_T2_PHYSICAL", "DASHBOARD_PHYSICAL_EXECUTION", "DASHBOARD_BOOSTER_PHYSICAL"): | Iteration | Binds name for members of ('BOOSTER_T2_PHYSICAL', 'DASHBOARD_PHYSICAL_EXECUTION', 'DASHBOARD_BOOSTER_PHYSICAL'). | Repeats the enclosed operations in test_the_dashboard_port_has_physical_execution_off. | Loop body |
| 46 | monkeypatch.setenv(name, "1") | Function or method call | Applies monkeypatch.setenv to name, '1'. | Runs when test_the_dashboard_port_has_physical_execution_off reaches the expression. | monkeypatch.setenv |
| 47 | facts = create_action_port().facts() | Assignment / annotation | Updates facts from create_action_port().facts(). | Evaluated in test_the_dashboard_port_has_physical_execution_off; state changes may affect later calls. | facts |
| 48 | assert facts.physical_enabled is False and facts.real_adapter is True and facts.hardware_reason | Assertion | Checks facts.physical_enabled is False and facts.real_adapter is True and facts.hardware_reason. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 49 | assert facts.simulation is True and facts.cancel is False | Assertion | Checks facts.simulation is True and facts.cancel is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | def test_loading_the_port_imports_no_ros_or_sdk_in_a_fresh_interpreter(): | Function definition | Binds test_loading_the_port_imports_no_ros_or_sdk_in_a_fresh_interpreter with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_loading_the_port_imports_no_ros_or_sdk_in_a_fresh_interpreter |
| 53 | code = ( | Assignment / annotation | Updates code from "import sys; sys.path.insert(0, %r)\\nfrom app.robots.booster_t2.actions import create_action_port\\np = create_action_port(); p.facts(); p.approved()\\nprint(sor…. | Evaluated in test_loading_the_port_imports_no_ros_or_sdk_in_a_fresh_interpreter; state changes may affect later calls. | code |
| 54 | "import sys; sys.path.insert(0, %r)\\n" | Statement / continuation | Contributes "import sys; sys.path.insert(0, %r)\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_loading_the_port_imports_no_ros_or_sdk_in_a_fresh_interpreter; effects depend on adjacent lines. | Enclosing construct |
| 55 | "from app.robots.booster_t2.actions import create_action_port\\n" | Statement / continuation | Contributes "from app.robots.booster_t2.actions import create_action_port\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_loading_the_port_imports_no_ros_or_sdk_in_a_fresh_interpreter; effects depend on adjacent lines. | Enclosing construct |
| 56 | "p = create_action_port(); p.facts(); p.approved()\\n" | Statement / continuation | Contributes "p = create_action_port(); p.facts(); p.approved()\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_loading_the_port_imports_no_ros_or_sdk_in_a_fresh_interpreter; effects depend on adjacent lines. | Enclosing construct |
| 57 | "print(sorted({m.split('.')[0] for m in sys.modules} & {'rclpy', 'booster_interface', 'booster_robotics_sdk_python', 'unitree_sdk2py'}))" | Statement / continuation | Contributes "print(sorted({m.split('.')[0] for m in sys.modules} & {'rclpy', 'booster_interface', 'booster_robotics_sdk_python', 'unitree_sdk2py'}))" to the surrounding expression, declaration or configuration. | Interpreted in test_loading_the_port_imports_no_ros_or_sdk_in_a_fresh_interpreter; effects depend on adjacent lines. | Enclosing construct |
| 58 | % str(BACKEND) | Function or method call | Applies str to BACKEND. | Runs when test_loading_the_port_imports_no_ros_or_sdk_in_a_fresh_interpreter reaches the expression. | str |
| 59 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True, cwd=BACKEND).stdout | API call | Invokes subprocess.run with the resolved arguments. | [sys.executable, '-c', code], capture_output=True, text=True, check=True, cwd=BACKEND. Runs in test_loading_the_port_imports_no_ros_or_sdk_in_a_fresh_interpreter. | subprocess.run |
| 61 | assert out.strip() == "[]" | Assertion | Checks out.strip() == '[]'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def test_dashboard_code_names_no_loco_api_or_sdk_method(): | Function definition | Binds test_dashboard_code_names_no_loco_api_or_sdk_method with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_dashboard_code_names_no_loco_api_or_sdk_method |
| 65 | """API ids and SDK method names live in the Booster package only.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 66 | for path in sorted((BACKEND / "app").rglob("*.py")): | Iteration | Binds path for members of sorted((BACKEND / 'app').rglob('*.py')). | Repeats the enclosed operations in test_dashboard_code_names_no_loco_api_or_sdk_method. | Loop body |
| 67 | if path.name == "motion_catalog.py": | Conditional | Checks path.name == 'motion_catalog.py'. | Only the matching branch executes in test_dashboard_code_names_no_loco_api_or_sdk_method. | Branch body |
| 68 | continue  # descriptive sdk_call text, display only | Statement / continuation | Contributes continue # descriptive sdk_call text, display only to the surrounding expression, declaration or configuration. | Interpreted in test_dashboard_code_names_no_loco_api_or_sdk_method; effects depend on adjacent lines. | Enclosing construct |
| 69 | text = path.read_text() | API call | Invokes path.read_text with the resolved arguments. | path.read_text. Runs in test_dashboard_code_names_no_loco_api_or_sdk_method. | path.read_text |
| 70 | assert not re.search(r"\\b(LocoApiId\|SendApiRequest\|B1LocoClient\|RpcService)\\b", text), path | Assertion | Checks not re.search('\\\\b(LocoApiId\|SendApiRequest\|B1LocoClient\|RpcService)\\\\b', text). | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-c5ee47a57be6d5"></a>

#### 10.397 Booster_T2/dashboard/backend/tests/test_booster_integration.py

- Package and format — · python · test/development. 339 lines.
- Role Stage 08 Booster T2 adapter integration..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_service.py](part_038.md#f-7eab64a7f8a71c), [Booster_T2/dashboard/backend/app/robots/booster_t2/status_service.py](part_039.md#f-6af06d793df7de), [Booster_T2/dashboard/backend/app/robots/booster_t2/teleop_service.py](part_039.md#f-bc0c236ff9ecd0), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](part_040.md#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/unitree_contract.py](part_049.md#f-b0fbb1447a4450), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](part_002.md#f-a4a34ea45a117d).
- Referenced by No incoming static filename match.
- Definitions _run L50, _modules L60, Spy L70, _booster L84, test_common_modules_do_not_import_the_booster_package L91, test_booster_and_unitree_packages_do_not_import_each_other L103, test_booster_paths_are_booster_services_that_name_booster L112, test_every_supported_path_capability_has_a_booster_path L133, test_one_booster_attachment_feed_and_service_set_per_app L143, CountingFeed L168, test_lifespan_starts_and_stops_the_attached_runtime_once L180, test_booster_attach_leaves_unitree_untouched L190, test_telemetry_reaches_only_the_booster_path L206, test_teleop_reaches_only_the_booster_path L214, test_motion_requests_reach_only_the_booster_path L224, test_booster_paths_cannot_be_reused_by_unitree L234, test_legacy_and_canonical_routes_call_the_same_booster_path L267, test_ai_state_and_config_come_through_the_adapter L277, test_metadata_and_capability_reads_load_no_booster_runtime_module L292, test_mock_mode_runs_without_ros L305, test_ros_mode_without_rclpy_degrades_to_common_errors L321, __init__ L73, counting L146, __init__ L169, start L173, stop L176, wrapper L77, wrapper L147.

**Original source with line numbers**

```python
    1  """Stage 08 Booster T2 adapter integration.
    2  
    3  Booster's dashboard runtime (feed, status, teleop, motions, ROS bridges) is
    4  owned by ``BoosterT2Adapter`` and its package; the common backend reaches it
    5  only through the adapter contract; it is attached once per app; ROS loads
    6  only in ROS mode; and nothing of it can serve or be reached by Unitree R1.
    7  """
    8  
    9  from __future__ import annotations
   10  
   11  import ast
   12  import json
   13  import os
   14  import subprocess
   15  import sys
   16  from pathlib import Path
   17  
   18  import pytest
   19  from fastapi.testclient import TestClient
   20  
   21  import app.robots.booster_t2.adapter as booster_adapter_module
   22  import app.robots.booster_t2.motion_service as motion_service_module
   23  import app.robots.booster_t2.status_service as status_service_module
   24  import app.robots.booster_t2.teleop_service as teleop_service_module
   25  from app.config.settings import Settings
   26  from app.main import create_app
   27  from app.robots.booster_t2 import BoosterT2Adapter
   28  from app.robots.paths import PATH_KEYS
   29  from app.robots.unitree_r1 import UnitreeR1Adapter, UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory
   30  from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry, robot_variant
   31  from tests.unitree_contract import RecordingLoader
   32  
   33  BACKEND = Path(__file__).resolve().parents[1]
   34  APP_DIR = BACKEND / "app"
   35  BOOSTER_PACKAGE = APP_DIR / "robots" / "booster_t2"
   36  
   37  # Import blocker for the subprocess checks: ROS, ROS messages and vendor SDKs.
   38  BLOCKER = '''
   39  import importlib.abc, json, sys
   40  BLOCKED = ("rclpy", "booster_interface", "geometry_msgs", "std_msgs", "booster_robotics_sdk", "unitree_sdk2py")
   41  class Block(importlib.abc.MetaPathFinder):
   42      def find_spec(self, name, path=None, target=None):
   43          if name.split(".")[0].startswith(BLOCKED):
   44              raise ImportError(f"blocked for this test: {name}")
   45          return None
   46  sys.meta_path.insert(0, Block())
   47  '''
   48  
   49  
   50  def _run(script: str) -> dict:
   51      """Run a script in a fresh interpreter (clean sys.modules); it prints one JSON line."""
   52      env = {**os.environ, "PYTHONPATH": str(BACKEND), "DASHBOARD_MOCK_MODE": "true"}
   53      result = subprocess.run(
   54          [sys.executable, "-c", BLOCKER + script], cwd=BACKEND, env=env, capture_output=True, text=True, timeout=60
   55      )
   56      assert result.returncode == 0, result.stderr[-3000:]
   57      return json.loads(result.stdout.strip().splitlines()[-1])
   58  
   59  
   60  def _modules(tree: ast.AST) -> set[str]:
   61      found = set()
   62      for node in ast.walk(tree):
   63          if isinstance(node, ast.ImportFrom) and node.module:
   64              found.add(node.module)
   65          elif isinstance(node, ast.Import):
   66              found.update(alias.name for alias in node.names)
   67      return found
   68  
   69  
   70  class Spy:
   71      """Wraps one method of one path object and counts calls."""
   72  
   73      def __init__(self, monkeypatch, target, name):
   74          self.calls = 0
   75          original = getattr(target, name)
   76  
   77          def wrapper(*args, **kwargs):
   78              self.calls += 1
   79              return original(*args, **kwargs)
   80  
   81          monkeypatch.setattr(target, name, wrapper)
   82  
   83  
   84  def _booster(client):
   85      return client.app.state.services.registry.adapter("booster_t2")
   86  
   87  
   88  # ---- ownership: Booster lives in its package, common code is Booster-neutral ---------------------
   89  
   90  
   91  def test_common_modules_do_not_import_the_booster_package():
   92      """Only the registry (composition of the adapter list) may name the Booster package."""
   93      offenders = []
   94      for path in sorted(APP_DIR.rglob("*.py")):
   95          if BOOSTER_PACKAGE in path.parents or path == APP_DIR / "robots" / "registry.py":
   96              continue
   97          tree = ast.parse(path.read_text(encoding="utf-8"))
   98          if any(m.startswith("app.robots.booster_t2") for m in _modules(tree)):
   99              offenders.append(path.relative_to(APP_DIR).as_posix())
  100      assert offenders == []
  101  
  102  
  103  def test_booster_and_unitree_packages_do_not_import_each_other():
  104      for path in sorted(BOOSTER_PACKAGE.rglob("*.py")):
  105          imported = _modules(ast.parse(path.read_text(encoding="utf-8")))
  106          assert not any(m.startswith(("app.robots.unitree_r1", "unitree")) for m in imported), path
  107      for path in sorted((APP_DIR / "robots" / "unitree_r1").rglob("*.py")):
  108          unitree = _modules(ast.parse(path.read_text(encoding="utf-8")))
  109          assert not any(m.startswith("app.robots.booster_t2") for m in unitree), path
  110  
  111  
  112  def test_booster_paths_are_booster_services_that_name_booster(ros_client):
  113      paths = _booster(ros_client).paths
  114      assert isinstance(paths.telemetry, status_service_module.StatusService)
  115      assert isinstance(paths.teleop, teleop_service_module.TeleopService)
  116      assert isinstance(paths.motions, motion_service_module.MotionService)
  117      assert ros_client.app.state.services.runtime_manager.owner_robot_id == "booster_t2"
  118      assert paths.runtime is not None
  119      for key in PATH_KEYS:
  120          if key == "navigation":  # Stage 26: Booster has no navigation interface
  121              assert paths.get(key) is None
  122              continue
  123          assert paths.get(key).robot_id == "booster_t2"
  124      # The typed members the Stage 06 API uses.
  125      for name in ("snapshot", "ai_state", "source"):
  126          assert hasattr(paths.telemetry, name)
  127      for name in ("cmd_vel", "deadman", "execute_request", "stop", "enforce_deadman_lease"):
  128          assert callable(getattr(paths.teleop, name))
  129      for name in ("catalog", "log", "request"):
  130          assert callable(getattr(paths.motions, name))
  131  
  132  
  133  def test_every_supported_path_capability_has_a_booster_path(ros_client):
  134      booster = _booster(ros_client)
  135      for key in PATH_KEYS:
  136          supported = booster.capability_support(key) != "unsupported"
  137          assert supported is booster.availability(key).available, key
  138  
  139  
  140  # ---- one attachment per app ----------------------------------------------------------------------
  141  
  142  
  143  def test_one_booster_attachment_feed_and_service_set_per_app(monkeypatch):
  144      counts = {"attach": 0, "feed": 0, "StatusService": 0, "TeleopService": 0, "MotionService": 0, "unitree_attach": 0}
  145  
  146      def counting(key, original):
  147          def wrapper(*args, **kwargs):
  148              counts[key] += 1
  149              return original(*args, **kwargs)
  150          return wrapper
  151  
  152      monkeypatch.setattr(BoosterT2Adapter, "attach", counting("attach", BoosterT2Adapter.attach))
  153      monkeypatch.setattr(UnitreeR1Adapter, "attach", counting("unitree_attach", UnitreeR1Adapter.attach))
  154      monkeypatch.setattr(booster_adapter_module, "create_booster_feed", counting("feed", booster_adapter_module.create_booster_feed))
  155      for module, name in ((status_service_module, "StatusService"), (teleop_service_module, "TeleopService"),
  156                           (motion_service_module, "MotionService")):
  157          monkeypatch.setattr(module, name, counting(name, getattr(module, name)))
  158  
  159      app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False)
  160      with TestClient(app, **LOCAL) as client:
  161          for url in ("/api/status", "/api/robots/booster_t2/telemetry", "/api/robots/booster_t2/status",
  162                      "/api/motions/catalog", "/api/ai/state", "/api/health", "/api/config"):
  163              assert client.get(url).status_code == 200, url
  164          assert client.post("/api/robots/booster_t2/teleop/stop").status_code == 200
  165      assert counts == {"attach": 1, "feed": 1, "StatusService": 1, "TeleopService": 1, "MotionService": 1, "unitree_attach": 0}
  166  
  167  
  168  class CountingFeed(FakeRosFeed):
  169      def __init__(self):
  170          super().__init__()
  171          self.starts = self.stops = 0
  172  
  173      async def start(self):
  174          self.starts += 1
  175  
  176      async def stop(self):
  177          self.stops += 1
  178  
  179  
  180  def test_lifespan_starts_and_stops_the_attached_runtime_once():
  181      feed = CountingFeed()
  182      app = create_app(Settings(mock_mode=False), feed=feed, run_background=False)
  183      assert (feed.starts, feed.stops) == (0, 0)  # building the app starts nothing
  184      with TestClient(app, **LOCAL) as client:
  185          client.get("/api/health")
  186          assert (feed.starts, feed.stops) == (1, 0)
  187      assert (feed.starts, feed.stops) == (1, 1)
  188  
  189  
  190  def test_booster_attach_leaves_unitree_untouched():
  191      loader = RecordingLoader()  # configured interface, spied loader: nothing may be built
  192      unitree = UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(
  193          config=UnitreeR1RuntimeConfig(network_interface="r1test0", initialize_dds=True), robot_class_loader=loader))
  194      registry = FixedActiveRegistry("booster_t2", adapters=[BoosterT2Adapter(), unitree])
  195      app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False, registry=registry)
  196      with TestClient(app, **LOCAL) as client:
  197          client.get("/api/robots/unitree_r1/status")
  198          client.post("/api/robots/unitree_r1/teleop/stop")
  199      assert loader.calls == [] and unitree.runtime_loaded is False and unitree.paths.runtime is None
  200      assert unitree.command_execution_enabled is False
  201  
  202  
  203  # ---- cross-robot isolation (Stage 08 step 17) ---------------------------------------------------
  204  
  205  
  206  def test_telemetry_reaches_only_the_booster_path(ros_client, monkeypatch):
  207      spy = Spy(monkeypatch, _booster(ros_client).paths.telemetry, "snapshot")
  208      assert ros_client.get("/api/robots/booster_t2/telemetry").json()["robot_id"] == "booster_t2"
  209      assert spy.calls == 1
  210      assert ros_client.get("/api/robots/unitree_r1/telemetry").status_code == 409
  211      assert spy.calls == 1  # Booster path not called for Unitree
  212  
  213  
  214  def test_teleop_reaches_only_the_booster_path(live_ros_client, ros_feed, monkeypatch):
  215      spy = Spy(monkeypatch, _booster(live_ros_client).paths.teleop, "cmd_vel")
  216      assert live_ros_client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.1}).status_code == 200
  217      assert spy.calls == 1 and ros_feed.published == [("cmd_vel", 0.1, 0.0, 0.0)]
  218      for suffix, body in (("cmd-vel", {"vx": 0.1}), ("deadman", {"held": True}), ("execute-request", {"requested": True})):
  219          assert live_ros_client.post(f"/api/robots/unitree_r1/teleop/{suffix}", json=body).status_code == 409
  220      assert live_ros_client.post("/api/robots/unitree_r1/teleop/stop").status_code == 409
  221      assert spy.calls == 1 and ros_feed.published == [("cmd_vel", 0.1, 0.0, 0.0)]  # Booster publisher unchanged
  222  
  223  
  224  def test_motion_requests_reach_only_the_booster_path(ros_client, monkeypatch):
  225      spy = Spy(monkeypatch, _booster(ros_client).paths.motions, "request")
  226      record = ros_client.post("/api/robots/booster_t2/motions/wave_hand/request").json()
  227      assert spy.calls == 1 and record["robot_id"] == "booster_t2"
  228      log = ros_client.get("/api/robots/booster_t2/motions/log").json()
  229      assert ros_client.post("/api/robots/unitree_r1/motions/wave_hand/request").status_code == 409
  230      assert spy.calls == 1
  231      assert ros_client.get("/api/robots/booster_t2/motions/log").json() == log  # Booster motion log unchanged
  232  
  233  
  234  def test_booster_paths_cannot_be_reused_by_unitree(monkeypatch):
  235      """Even if a bug handed Booster's paths to an integrated Unitree adapter, they stay refused."""
  236      unitree = robot_variant("unitree_r1", integration_state="available")
  237      registry = FixedActiveRegistry("booster_t2", adapters=[BoosterT2Adapter(), unitree])
  238      feed = FakeRosFeed()
  239      app = create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry)
  240      with TestClient(app, **LOCAL) as client:
  241          booster_paths = _booster(client).paths
  242          unitree._paths = booster_paths
  243          spy = Spy(monkeypatch, booster_paths.telemetry, "snapshot")
  244          for key in PATH_KEYS:
  245              unsupported = unitree.capability_support(key) == "unsupported"
  246              assert unitree.availability(key).error_code == ("CAPABILITY_UNSUPPORTED" if unsupported else "CAPABILITY_UNAVAILABLE")
  247          assert client.get("/api/robots/unitree_r1/telemetry").json()["detail"]["code"] == "CAPABILITY_UNAVAILABLE"
  248          assert client.post("/api/robots/unitree_r1/teleop/stop").json()["detail"]["code"] == "CAPABILITY_UNAVAILABLE"
  249          assert spy.calls == 0
  250      assert feed.published == []
  251  
  252  
  253  # ---- legacy and canonical routes share one adapter path ---------------------------------------
  254  
  255  
  256  @pytest.mark.parametrize(
  257      "path_key,method,legacy,canonical,body",
  258      [
  259          ("telemetry", "snapshot", ("GET", "/api/status"), ("GET", "/api/robots/booster_t2/telemetry"), None),
  260          ("telemetry", "ai_state", ("GET", "/api/ai/state"), None, None),
  261          ("teleop", "stop", ("POST", "/api/teleop/stop"), ("POST", "/api/robots/booster_t2/teleop/stop"), None),
  262          ("teleop", "cmd_vel", ("POST", "/api/teleop/cmd-vel"), ("POST", "/api/robots/booster_t2/teleop/cmd-vel"), {"vx": 0.1}),
  263          ("motions", "catalog", ("GET", "/api/motions/catalog"), ("GET", "/api/robots/booster_t2/motions/catalog"), None),
  264          ("motions", "request", ("POST", "/api/motions/wave_hand/request"), ("POST", "/api/robots/booster_t2/motions/wave_hand/request"), None),
  265      ],
  266  )
  267  def test_legacy_and_canonical_routes_call_the_same_booster_path(live_ros_client, monkeypatch, path_key, method, legacy, canonical, body):
  268      spy = Spy(monkeypatch, _booster(live_ros_client).paths.get(path_key), method)
  269      for route in (legacy, canonical):
  270          if route is None:
  271              continue
  272          before = spy.calls
  273          assert live_ros_client.request(route[0], route[1], json=body).status_code == 200, route
  274          assert spy.calls == before + 1, route
  275  
  276  
  277  def test_ai_state_and_config_come_through_the_adapter(ros_client):
  278      booster = _booster(ros_client)
  279      assert ros_client.get("/api/ai/state").json() == booster.paths.telemetry.ai_state(100).model_dump(mode="json")
  280      execution = ros_client.get("/api/config").json()["execution"]
  281      catalog = booster.paths.motions.catalog()
  282      assert execution == {
  283          "physical_execution_enabled": False,
  284          "motion_execution_path": catalog.execution.software_execution,
  285          "detail": catalog.execution.detail,
  286      }
  287  
  288  
  289  # ---- ROS laziness and hardware independence (fresh interpreters) ------------------------------
  290  
  291  
  292  def test_metadata_and_capability_reads_load_no_booster_runtime_module():
  293      loaded = _run('''
  294  from app.robots.registry import RobotRegistry
  295  registry = RobotRegistry()
  296  for robot_id in ("booster_t2", "unitree_r1"):
  297      adapter = registry.adapter(robot_id)
  298      adapter.descriptor, adapter.capabilities(), adapter.runtime_status()
  299      [adapter.availability(key) for key in ("telemetry", "teleop", "motions")]
  300  print(json.dumps(sorted(m for m in sys.modules if m.startswith(("app.robots.booster_t2", "unitree", "rclpy")))))
  301  ''')
  302      assert loaded == ["app.robots.booster_t2", "app.robots.booster_t2.adapter"]
  303  
  304  
  305  def test_mock_mode_runs_without_ros():
  306      result = _run('''
  307  from fastapi.testclient import TestClient
  308  from app.config.settings import Settings
  309  from app.main import create_app
  310  app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False)
  311  with TestClient(app, base_url="http://127.0.0.1:8000", client=("127.0.0.1", 50000)) as c:
  312      codes = [c.get(u).status_code for u in ("/api/health", "/api/robots/booster_t2/telemetry", "/api/ai/state")]
  313      codes.append(c.post("/api/robots/booster_t2/teleop/stop").status_code)
  314  print(json.dumps({"codes": codes, "modules": sorted(m for m in sys.modules if m.startswith(("rclpy", "app.robots.booster_t2.ros.")))}))
  315  ''')
  316      assert result["codes"] == [200, 200, 200, 200]
  317      # Only the plain-Python cache and converters; no ROS manager, bridge or rclpy.
  318      assert set(result["modules"]) <= {"app.robots.booster_t2.ros.topic_cache", "app.robots.booster_t2.ros.robot_msg_convert"}
  319  
  320  
  321  def test_ros_mode_without_rclpy_degrades_to_common_errors():
  322      result = _run('''
  323  from fastapi.testclient import TestClient
  324  from app.config.settings import Settings
  325  from app.main import create_app
  326  app = create_app(Settings(mock_mode=False), run_background=False)
  327  with TestClient(app, base_url="http://127.0.0.1:8000", client=("127.0.0.1", 50000)) as c:
  328      health = c.get("/api/health").json()
  329      stop = c.post("/api/robots/booster_t2/teleop/stop")
  330      status = c.get("/api/robots/booster_t2/status").json()
  331  print(json.dumps({"health": health, "stop": [stop.status_code, stop.json()], "status": status}))
  332  ''')
  333      assert result["health"]["status"] == "ok" and result["health"]["mode"] == "ROS"
  334      assert result["health"]["ros_link"] == "ERROR"
  335      code, body = result["stop"]
  336      assert code == 503 and body["detail"]["code"] == "RUNTIME_UNAVAILABLE" and body["detail"]["robot_id"] == "booster_t2"
  337      assert set(body["detail"]) == {"code", "message", "robot_id", "retryable", "details"}
  338      assert result["status"]["execution_mode"] == "DRY_RUN"
  339      assert result["status"]["runtime"]["physical_commands_enabled"] is False
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 08 Booster T2 adapter integration. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Booster's dashboard runtime (feed, status, teleop, motions, ROS bridges) is | Statement / continuation | Contributes Booster's dashboard runtime (feed, status, teleop, motions, ROS bridges) is to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | owned by ``BoosterT2Adapter`` and its package; the common backend reaches it | Statement / continuation | Contributes owned by ``BoosterT2Adapter`` and its package; the common backend reaches it to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | only through the adapter contract; it is attached once per app; ROS loads | Statement / continuation | Contributes only through the adapter contract; it is attached once per app; ROS loads to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | only in ROS mode; and nothing of it can serve or be reached by Unitree R1. | Statement / continuation | Contributes only in ROS mode; and nothing of it can serve or be reached by Unitree R1. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | import subprocess | Python import | import subprocess | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | import app.robots.booster_t2.adapter as booster_adapter_module | Python import | import app.robots.booster_t2.adapter as booster_adapter_module | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | import app.robots.booster_t2.motion_service as motion_service_module | Python import | import app.robots.booster_t2.motion_service as motion_service_module | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | import app.robots.booster_t2.status_service as status_service_module | Python import | import app.robots.booster_t2.status_service as status_service_module | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | import app.robots.booster_t2.teleop_service as teleop_service_module | Python import | import app.robots.booster_t2.teleop_service as teleop_service_module | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.robots.paths import PATH_KEYS | Python import | from app.robots.paths import PATH_KEYS | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from app.robots.unitree_r1 import UnitreeR1Adapter, UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory | Python import | from app.robots.unitree_r1 import UnitreeR1Adapter, UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry, robot_variant | Python import | from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry, robot_variant | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from tests.unitree_contract import RecordingLoader | Python import | from tests.unitree_contract import RecordingLoader | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | BACKEND = Path(__file__).resolve().parents[1] | Assignment / annotation | Updates BACKEND from Path(__file__).resolve().parents[1]. | Evaluated in module / file scope; state changes may affect later calls. | BACKEND |
| 34 | APP_DIR = BACKEND / "app" | Assignment / annotation | Updates APP_DIR from BACKEND / 'app'. | Evaluated in module / file scope; state changes may affect later calls. | APP_DIR |
| 35 | BOOSTER_PACKAGE = APP_DIR / "robots" / "booster_t2" | Assignment / annotation | Updates BOOSTER_PACKAGE from APP_DIR / 'robots' / 'booster_t2'. | Evaluated in module / file scope; state changes may affect later calls. | BOOSTER_PACKAGE |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | # Import blocker for the subprocess checks: ROS, ROS messages and vendor SDKs. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 38 | BLOCKER = ''' | Assignment / annotation | Updates BLOCKER from '\\nimport importlib.abc, json, sys\\nBLOCKED = ("rclpy", "booster_interface", "geometry_msgs", "std_msgs", "booster_robotics_sdk", "unitree_sdk2py")\\nclass Bloc…. | Evaluated in module / file scope; state changes may affect later calls. | BLOCKER |
| 39 | import importlib.abc, json, sys | Statement / continuation | Contributes import importlib.abc, json, sys to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | BLOCKED = ("rclpy", "booster_interface", "geometry_msgs", "std_msgs", "booster_robotics_sdk", "unitree_sdk2py") | Statement / continuation | Contributes BLOCKED = ("rclpy", "booster_interface", "geometry_msgs", "std_msgs", "booster_robotics_sdk", "unitree_sdk2py") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | class Block(importlib.abc.MetaPathFinder): | Statement / continuation | Contributes class Block(importlib.abc.MetaPathFinder): to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | def find_spec(self, name, path=None, target=None): | Statement / continuation | Contributes def find_spec(self, name, path=None, target=None): to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | if name.split(".")[0].startswith(BLOCKED): | Statement / continuation | Contributes if name.split(".")[0].startswith(BLOCKED): to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | raise ImportError(f"blocked for this test: {name}") | Statement / continuation | Contributes raise ImportError(f"blocked for this test: {name}") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | return None | Statement / continuation | Contributes return None to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | sys.meta_path.insert(0, Block()) | Statement / continuation | Contributes sys.meta_path.insert(0, Block()) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | ''' | Statement / continuation | Contributes ''' to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | def _run(script: str) -&gt; dict: | Function definition | Binds _run with arguments script: str . | Defines the callable during module or class initialization; body runs on invocation. | _run |
| 51 | """Run a script in a fresh interpreter (clean sys.modules); it prints one JSON line.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 52 | env = {**os.environ, "PYTHONPATH": str(BACKEND), "DASHBOARD_MOCK_MODE": "true"} | Assignment / annotation | Updates env from {**os.environ, 'PYTHONPATH': str(BACKEND), 'DASHBOARD_MOCK_MODE': 'true'}. | Evaluated in _run; state changes may affect later calls. | env |
| 53 | result = subprocess.run( | API call | Invokes subprocess.run with the resolved arguments. | [sys.executable, '-c', BLOCKER + script], cwd=BACKEND, env=env, capture_output=True, text=True, timeout=60. Runs in _run. | subprocess.run |
| 54 | [sys.executable, "-c", BLOCKER + script], cwd=BACKEND, env=env, capture_output=True, text=True, timeout=60 | Statement / continuation | Contributes [sys.executable, "-c", BLOCKER + script], cwd=BACKEND, env=env, capture_output=True, text=True, timeout=60 to the surrounding expression, declaration or configuration. | Interpreted in _run; effects depend on adjacent lines. | Enclosing construct |
| 55 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | assert result.returncode == 0, result.stderr[-3000:] | Assertion | Checks result.returncode == 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 57 | return json.loads(result.stdout.strip().splitlines()[-1]) | Return | Exits with json.loads(result.stdout.strip().splitlines()[-1]). | Control and any result return to the caller. | Caller |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | def _modules(tree: ast.AST) -&gt; set[str]: | Function definition | Binds _modules with arguments tree: ast.AST . | Defines the callable during module or class initialization; body runs on invocation. | _modules |
| 61 | found = set() | Assignment / annotation | Updates found from set(). | Evaluated in _modules; state changes may affect later calls. | found |
| 62 | for node in ast.walk(tree): | Iteration | Binds node for members of ast.walk(tree). | Repeats the enclosed operations in _modules. | Loop body |
| 63 | if isinstance(node, ast.ImportFrom) and node.module: | Conditional | Checks isinstance(node, ast.ImportFrom) and node.module. | Only the matching branch executes in _modules. | Branch body |
| 64 | found.add(node.module) | Function or method call | Applies found.add to node.module. | Runs when _modules reaches the expression. | found.add |
| 65 | elif isinstance(node, ast.Import): | Conditional | Checks isinstance(node, ast.Import). | Only the matching branch executes in _modules. | Branch body |
| 66 | found.update(alias.name for alias in node.names) | Function or method call | Applies found.update to (alias.name for alias in node.names). | Runs when _modules reaches the expression. | found.update |
| 67 | return found | Return | Exits with found. | Control and any result return to the caller. | Caller |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | class Spy: | Class definition | Binds Spy with bases object. | Class body is evaluated when the definition is reached. | Spy |
| 71 | """Wraps one method of one path object and counts calls.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | def __init__(self, monkeypatch, target, name): | Function definition | Binds __init__ with arguments self, monkeypatch, target, name . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 74 | self.calls = 0 | Assignment / annotation | Updates self.calls from 0. | Evaluated in Spy.__init__; state changes may affect later calls. | self.calls |
| 75 | original = getattr(target, name) | Assignment / annotation | Updates original from getattr(target, name). | Evaluated in Spy.__init__; state changes may affect later calls. | original |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | def wrapper(*args, **kwargs): | Function definition | Binds wrapper with arguments *args, **kwargs . | Defines the callable during module or class initialization; body runs on invocation. | wrapper |
| 78 | self.calls += 1 | Assignment / annotation | Updates self.calls from 1. | Evaluated in Spy.__init__.wrapper; state changes may affect later calls. | self.calls |
| 79 | return original(*args, **kwargs) | Return | Exits with original(*args, **kwargs). | Control and any result return to the caller. | Caller |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | monkeypatch.setattr(target, name, wrapper) | Function or method call | Applies monkeypatch.setattr to target, name, wrapper. | Runs when Spy.__init__ reaches the expression. | monkeypatch.setattr |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | def _booster(client): | Function definition | Binds _booster with arguments client . | Defines the callable during module or class initialization; body runs on invocation. | _booster |
| 85 | return client.app.state.services.registry.adapter("booster_t2") | Return | Exits with client.app.state.services.registry.adapter('booster_t2'). | Control and any result return to the caller. | Caller |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | # ---- ownership: Booster lives in its package, common code is Booster-neutral --------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | def test_common_modules_do_not_import_the_booster_package(): | Function definition | Binds test_common_modules_do_not_import_the_booster_package with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_common_modules_do_not_import_the_booster_package |
| 92 | """Only the registry (composition of the adapter list) may name the Booster package.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 93 | offenders = [] | Assignment / annotation | Updates offenders from []. | Evaluated in test_common_modules_do_not_import_the_booster_package; state changes may affect later calls. | offenders |
| 94 | for path in sorted(APP_DIR.rglob("*.py")): | Iteration | Binds path for members of sorted(APP_DIR.rglob('*.py')). | Repeats the enclosed operations in test_common_modules_do_not_import_the_booster_package. | Loop body |
| 95 | if BOOSTER_PACKAGE in path.parents or path == APP_DIR / "robots" / "registry.py": | Conditional | Checks BOOSTER_PACKAGE in path.parents or path == APP_DIR / 'robots' / 'registry.py'. | Only the matching branch executes in test_common_modules_do_not_import_the_booster_package. | Branch body |
| 96 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in test_common_modules_do_not_import_the_booster_package; effects depend on adjacent lines. | Enclosing construct |
| 97 | tree = ast.parse(path.read_text(encoding="utf-8")) | API call | Invokes path.read_text with the resolved arguments. | encoding='utf-8'. Runs in test_common_modules_do_not_import_the_booster_package. | path.read_text |
| 98 | if any(m.startswith("app.robots.booster_t2") for m in _modules(tree)): | Conditional | Checks any((m.startswith('app.robots.booster_t2') for m in _modules(tree))). | Only the matching branch executes in test_common_modules_do_not_import_the_booster_package. | Branch body |
| 99 | offenders.append(path.relative_to(APP_DIR).as_posix()) | Function or method call | Applies offenders.append to path.relative_to(APP_DIR).as_posix(). | Runs when test_common_modules_do_not_import_the_booster_package reaches the expression. | offenders.append |
| 100 | assert offenders == [] | Assertion | Checks offenders == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | def test_booster_and_unitree_packages_do_not_import_each_other(): | Function definition | Binds test_booster_and_unitree_packages_do_not_import_each_other with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_and_unitree_packages_do_not_import_each_other |
| 104 | for path in sorted(BOOSTER_PACKAGE.rglob("*.py")): | Iteration | Binds path for members of sorted(BOOSTER_PACKAGE.rglob('*.py')). | Repeats the enclosed operations in test_booster_and_unitree_packages_do_not_import_each_other. | Loop body |
| 105 | imported = _modules(ast.parse(path.read_text(encoding="utf-8"))) | API call | Invokes path.read_text with the resolved arguments. | encoding='utf-8'. Runs in test_booster_and_unitree_packages_do_not_import_each_other. | path.read_text |
| 106 | assert not any(m.startswith(("app.robots.unitree_r1", "unitree")) for m in imported), path | Assertion | Checks not any((m.startswith(('app.robots.unitree_r1', 'unitree')) for m in imported)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 107 | for path in sorted((APP_DIR / "robots" / "unitree_r1").rglob("*.py")): | Iteration | Binds path for members of sorted((APP_DIR / 'robots' / 'unitree_r1').rglob('*.py')). | Repeats the enclosed operations in test_booster_and_unitree_packages_do_not_import_each_other. | Loop body |
| 108 | unitree = _modules(ast.parse(path.read_text(encoding="utf-8"))) | API call | Invokes path.read_text with the resolved arguments. | encoding='utf-8'. Runs in test_booster_and_unitree_packages_do_not_import_each_other. | path.read_text |
| 109 | assert not any(m.startswith("app.robots.booster_t2") for m in unitree), path | Assertion | Checks not any((m.startswith('app.robots.booster_t2') for m in unitree)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | def test_booster_paths_are_booster_services_that_name_booster(ros_client): | Function definition | Binds test_booster_paths_are_booster_services_that_name_booster with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_paths_are_booster_services_that_name_booster |
| 113 | paths = _booster(ros_client).paths | Assignment / annotation | Updates paths from _booster(ros_client).paths. | Evaluated in test_booster_paths_are_booster_services_that_name_booster; state changes may affect later calls. | paths |
| 114 | assert isinstance(paths.telemetry, status_service_module.StatusService) | Assertion | Checks isinstance(paths.telemetry, status_service_module.StatusService). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 115 | assert isinstance(paths.teleop, teleop_service_module.TeleopService) | Assertion | Checks isinstance(paths.teleop, teleop_service_module.TeleopService). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 116 | assert isinstance(paths.motions, motion_service_module.MotionService) | Assertion | Checks isinstance(paths.motions, motion_service_module.MotionService). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 117 | assert ros_client.app.state.services.runtime_manager.owner_robot_id == "booster_t2" | Assertion | Checks ros_client.app.state.services.runtime_manager.owner_robot_id == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 118 | assert paths.runtime is not None | Assertion | Checks paths.runtime is not None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 119 | for key in PATH_KEYS: | Iteration | Binds key for members of PATH_KEYS. | Repeats the enclosed operations in test_booster_paths_are_booster_services_that_name_booster. | Loop body |
| 120 | if key == "navigation":  # Stage 26: Booster has no navigation interface | Conditional | Checks key == 'navigation'. | Only the matching branch executes in test_booster_paths_are_booster_services_that_name_booster. | Branch body |
| 121 | assert paths.get(key) is None | Assertion | Checks paths.get(key) is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 122 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in test_booster_paths_are_booster_services_that_name_booster; effects depend on adjacent lines. | Enclosing construct |
| 123 | assert paths.get(key).robot_id == "booster_t2" | Assertion | Checks paths.get(key).robot_id == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 124 | # The typed members the Stage 06 API uses. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 125 | for name in ("snapshot", "ai_state", "source"): | Iteration | Binds name for members of ('snapshot', 'ai_state', 'source'). | Repeats the enclosed operations in test_booster_paths_are_booster_services_that_name_booster. | Loop body |
| 126 | assert hasattr(paths.telemetry, name) | Assertion | Checks hasattr(paths.telemetry, name). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 127 | for name in ("cmd_vel", "deadman", "execute_request", "stop", "enforce_deadman_lease"): | Iteration | Binds name for members of ('cmd_vel', 'deadman', 'execute_request', 'stop', 'enforce_deadman_lease'). | Repeats the enclosed operations in test_booster_paths_are_booster_services_that_name_booster. | Loop body |
| 128 | assert callable(getattr(paths.teleop, name)) | Assertion | Checks callable(getattr(paths.teleop, name)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 129 | for name in ("catalog", "log", "request"): | Iteration | Binds name for members of ('catalog', 'log', 'request'). | Repeats the enclosed operations in test_booster_paths_are_booster_services_that_name_booster. | Loop body |
| 130 | assert callable(getattr(paths.motions, name)) | Assertion | Checks callable(getattr(paths.motions, name)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | def test_every_supported_path_capability_has_a_booster_path(ros_client): | Function definition | Binds test_every_supported_path_capability_has_a_booster_path with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_every_supported_path_capability_has_a_booster_path |
| 134 | booster = _booster(ros_client) | Assignment / annotation | Updates booster from _booster(ros_client). | Evaluated in test_every_supported_path_capability_has_a_booster_path; state changes may affect later calls. | booster |
| 135 | for key in PATH_KEYS: | Iteration | Binds key for members of PATH_KEYS. | Repeats the enclosed operations in test_every_supported_path_capability_has_a_booster_path. | Loop body |
| 136 | supported = booster.capability_support(key) != "unsupported" | Assignment / annotation | Updates supported from booster.capability_support(key) != 'unsupported'. | Evaluated in test_every_supported_path_capability_has_a_booster_path; state changes may affect later calls. | supported |
| 137 | assert supported is booster.availability(key).available, key | Assertion | Checks supported is booster.availability(key).available. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | # ---- one attachment per app ---------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | def test_one_booster_attachment_feed_and_service_set_per_app(monkeypatch): | Function definition | Binds test_one_booster_attachment_feed_and_service_set_per_app with arguments monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_one_booster_attachment_feed_and_service_set_per_app |
| 144 | counts = {"attach": 0, "feed": 0, "StatusService": 0, "TeleopService": 0, "MotionService": 0, "unitree_attach": 0} | Assignment / annotation | Updates counts from {'attach': 0, 'feed': 0, 'StatusService': 0, 'TeleopService': 0, 'MotionService': 0, 'unitree_attach': 0}. | Evaluated in test_one_booster_attachment_feed_and_service_set_per_app; state changes may affect later calls. | counts |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | def counting(key, original): | Function definition | Binds counting with arguments key, original . | Defines the callable during module or class initialization; body runs on invocation. | counting |
| 147 | def wrapper(*args, **kwargs): | Function definition | Binds wrapper with arguments *args, **kwargs . | Defines the callable during module or class initialization; body runs on invocation. | wrapper |
| 148 | counts[key] += 1 | Assignment / annotation | Updates counts[key] from 1. | Evaluated in test_one_booster_attachment_feed_and_service_set_per_app.counting.wrapper; state changes may affect later calls. | counts[key] |
| 149 | return original(*args, **kwargs) | Return | Exits with original(*args, **kwargs). | Control and any result return to the caller. | Caller |
| 150 | return wrapper | Return | Exits with wrapper. | Control and any result return to the caller. | Caller |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | monkeypatch.setattr(BoosterT2Adapter, "attach", counting("attach", BoosterT2Adapter.attach)) | Function or method call | Applies monkeypatch.setattr to BoosterT2Adapter, 'attach', counting('attach', BoosterT2Adapter.attach). | Runs when test_one_booster_attachment_feed_and_service_set_per_app reaches the expression. | monkeypatch.setattr |
| 153 | monkeypatch.setattr(UnitreeR1Adapter, "attach", counting("unitree_attach", UnitreeR1Adapter.attach)) | Function or method call | Applies monkeypatch.setattr to UnitreeR1Adapter, 'attach', counting('unitree_attach', UnitreeR1Adapter.attach). | Runs when test_one_booster_attachment_feed_and_service_set_per_app reaches the expression. | monkeypatch.setattr |
| 154 | monkeypatch.setattr(booster_adapter_module, "create_booster_feed", counting("feed", booster_adapter_module.create_booster_feed)) | Function or method call | Applies monkeypatch.setattr to booster_adapter_module, 'create_booster_feed', counting('feed', booster_adapter_module.create_booster_feed). | Runs when test_one_booster_attachment_feed_and_service_set_per_app reaches the expression. | monkeypatch.setattr |
| 155 | for module, name in ((status_service_module, "StatusService"), (teleop_service_module, "TeleopService"), | Iteration | Binds (module, name) for members of ((status_service_module, 'StatusService'), (teleop_service_module, 'TeleopService'), (motion_service_module, 'MotionService')). | Repeats the enclosed operations in test_one_booster_attachment_feed_and_service_set_per_app. | Loop body |
| 156 | (motion_service_module, "MotionService")): | Statement / continuation | Contributes (motion_service_module, "MotionService")): to the surrounding expression, declaration or configuration. | Interpreted in test_one_booster_attachment_feed_and_service_set_per_app; effects depend on adjacent lines. | Enclosing construct |
| 157 | monkeypatch.setattr(module, name, counting(name, getattr(module, name))) | Function or method call | Applies monkeypatch.setattr to module, name, counting(name, getattr(module, name)). | Runs when test_one_booster_attachment_feed_and_service_set_per_app reaches the expression. | monkeypatch.setattr |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=True, mock_scenario='idle'), run_background=False). | Evaluated in test_one_booster_attachment_feed_and_service_set_per_app; state changes may affect later calls. | app |
| 160 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 161 | for url in ("/api/status", "/api/robots/booster_t2/telemetry", "/api/robots/booster_t2/status", | Iteration | Binds url for members of ('/api/status', '/api/robots/booster_t2/telemetry', '/api/robots/booster_t2/status', '/api/motions/catalog', '/api/ai/state', '/api/health'…. | Repeats the enclosed operations in test_one_booster_attachment_feed_and_service_set_per_app. | Loop body |
| 162 | "/api/motions/catalog", "/api/ai/state", "/api/health", "/api/config"): | Statement / continuation | Contributes "/api/motions/catalog", "/api/ai/state", "/api/health", "/api/config"): to the surrounding expression, declaration or configuration. | Interpreted in test_one_booster_attachment_feed_and_service_set_per_app; effects depend on adjacent lines. | Enclosing construct |
| 163 | assert client.get(url).status_code == 200, url | Assertion | Checks client.get(url).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 164 | assert client.post("/api/robots/booster_t2/teleop/stop").status_code == 200 | Assertion | Checks client.post('/api/robots/booster_t2/teleop/stop').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 165 | assert counts == {"attach": 1, "feed": 1, "StatusService": 1, "TeleopService": 1, "MotionService": 1, "unitree_attach": 0} | Assertion | Checks counts == {'attach': 1, 'feed': 1, 'StatusService': 1, 'TeleopService': 1, 'MotionService': 1, 'unitree_attach': 0}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | class CountingFeed(FakeRosFeed): | Class definition | Binds CountingFeed with bases FakeRosFeed. | Class body is evaluated when the definition is reached. | CountingFeed |
| 169 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 170 | super().__init__() | Function or method call | Applies super().__init__ to the configured arguments. | Runs when CountingFeed.__init__ reaches the expression. | super().__init__ |
| 171 | self.starts = self.stops = 0 | Assignment / annotation | Updates self.starts, self.stops from 0. | Evaluated in CountingFeed.__init__; state changes may affect later calls. | self.starts, self.stops |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | async def start(self): | Asynchronous function | Binds start with arguments self . | Body runs when called; await points may yield to the event loop. | start |
| 174 | self.starts += 1 | Assignment / annotation | Updates self.starts from 1. | Evaluated in CountingFeed.start; state changes may affect later calls. | self.starts |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | async def stop(self): | Asynchronous function | Binds stop with arguments self . | Body runs when called; await points may yield to the event loop. | stop |
| 177 | self.stops += 1 | Assignment / annotation | Updates self.stops from 1. | Evaluated in CountingFeed.stop; state changes may affect later calls. | self.stops |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | def test_lifespan_starts_and_stops_the_attached_runtime_once(): | Function definition | Binds test_lifespan_starts_and_stops_the_attached_runtime_once with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_lifespan_starts_and_stops_the_attached_runtime_once |
| 181 | feed = CountingFeed() | Assignment / annotation | Updates feed from CountingFeed(). | Evaluated in test_lifespan_starts_and_stops_the_attached_runtime_once; state changes may affect later calls. | feed |
| 182 | app = create_app(Settings(mock_mode=False), feed=feed, run_background=False) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=False), feed=feed, run_background=False). | Evaluated in test_lifespan_starts_and_stops_the_attached_runtime_once; state changes may affect later calls. | app |
| 183 | assert (feed.starts, feed.stops) == (0, 0)  # building the app starts nothing | Assertion | Checks (feed.starts, feed.stops) == (0, 0). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 184 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 185 | client.get("/api/health") | Function or method call | Applies client.get to '/api/health'. | Runs when test_lifespan_starts_and_stops_the_attached_runtime_once reaches the expression. | client.get |
| 186 | assert (feed.starts, feed.stops) == (1, 0) | Assertion | Checks (feed.starts, feed.stops) == (1, 0). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 187 | assert (feed.starts, feed.stops) == (1, 1) | Assertion | Checks (feed.starts, feed.stops) == (1, 1). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | def test_booster_attach_leaves_unitree_untouched(): | Function definition | Binds test_booster_attach_leaves_unitree_untouched with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_attach_leaves_unitree_untouched |
| 191 | loader = RecordingLoader()  # configured interface, spied loader: nothing may be built | Assignment / annotation | Updates loader from RecordingLoader(). | Evaluated in test_booster_attach_leaves_unitree_untouched; state changes may affect later calls. | loader |
| 192 | unitree = UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory( | Assignment / annotation | Updates unitree from UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=UnitreeR1RuntimeConfig(network_interface='r1test0', initialize_dds=True), robot_class_loader=lo…. | Evaluated in test_booster_attach_leaves_unitree_untouched; state changes may affect later calls. | unitree |
| 193 | config=UnitreeR1RuntimeConfig(network_interface="r1test0", initialize_dds=True), robot_class_loader=loader)) | Function or method call | Applies UnitreeR1RuntimeConfig to the configured arguments. | Runs when test_booster_attach_leaves_unitree_untouched reaches the expression. | UnitreeR1RuntimeConfig |
| 194 | registry = FixedActiveRegistry("booster_t2", adapters=[BoosterT2Adapter(), unitree]) | Assignment / annotation | Updates registry from FixedActiveRegistry('booster_t2', adapters=[BoosterT2Adapter(), unitree]). | Evaluated in test_booster_attach_leaves_unitree_untouched; state changes may affect later calls. | registry |
| 195 | app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False, registry=registry) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=True, mock_scenario='idle'), run_background=False, registry=registry). | Evaluated in test_booster_attach_leaves_unitree_untouched; state changes may affect later calls. | app |
| 196 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 197 | client.get("/api/robots/unitree_r1/status") | Function or method call | Applies client.get to '/api/robots/unitree_r1/status'. | Runs when test_booster_attach_leaves_unitree_untouched reaches the expression. | client.get |
| 198 | client.post("/api/robots/unitree_r1/teleop/stop") | Function or method call | Applies client.post to '/api/robots/unitree_r1/teleop/stop'. | Runs when test_booster_attach_leaves_unitree_untouched reaches the expression. | client.post |
| 199 | assert loader.calls == [] and unitree.runtime_loaded is False and unitree.paths.runtime is None | Assertion | Checks loader.calls == [] and unitree.runtime_loaded is False and (unitree.paths.runtime is None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 200 | assert unitree.command_execution_enabled is False | Assertion | Checks unitree.command_execution_enabled is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 | # ---- cross-robot isolation (Stage 08 step 17) --------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | def test_telemetry_reaches_only_the_booster_path(ros_client, monkeypatch): | Function definition | Binds test_telemetry_reaches_only_the_booster_path with arguments ros_client, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_telemetry_reaches_only_the_booster_path |
| 207 | spy = Spy(monkeypatch, _booster(ros_client).paths.telemetry, "snapshot") | Assignment / annotation | Updates spy from Spy(monkeypatch, _booster(ros_client).paths.telemetry, 'snapshot'). | Evaluated in test_telemetry_reaches_only_the_booster_path; state changes may affect later calls. | spy |
| 208 | assert ros_client.get("/api/robots/booster_t2/telemetry").json()["robot_id"] == "booster_t2" | Assertion | Checks ros_client.get('/api/robots/booster_t2/telemetry').json()['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 209 | assert spy.calls == 1 | Assertion | Checks spy.calls == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 210 | assert ros_client.get("/api/robots/unitree_r1/telemetry").status_code == 409 | Assertion | Checks ros_client.get('/api/robots/unitree_r1/telemetry').status_code == 409. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 211 | assert spy.calls == 1  # Booster path not called for Unitree | Assertion | Checks spy.calls == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | def test_teleop_reaches_only_the_booster_path(live_ros_client, ros_feed, monkeypatch): | Function definition | Binds test_teleop_reaches_only_the_booster_path with arguments live_ros_client, ros_feed, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_teleop_reaches_only_the_booster_path |
| 215 | spy = Spy(monkeypatch, _booster(live_ros_client).paths.teleop, "cmd_vel") | Assignment / annotation | Updates spy from Spy(monkeypatch, _booster(live_ros_client).paths.teleop, 'cmd_vel'). | Evaluated in test_teleop_reaches_only_the_booster_path; state changes may affect later calls. | spy |
| 216 | assert live_ros_client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.1}).status_code == 200 | Assertion | Checks live_ros_client.post('/api/robots/booster_t2/teleop/cmd-vel', json={'vx': 0.1}).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 217 | assert spy.calls == 1 and ros_feed.published == [("cmd_vel", 0.1, 0.0, 0.0)] | Assertion | Checks spy.calls == 1 and ros_feed.published == [('cmd_vel', 0.1, 0.0, 0.0)]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 218 | for suffix, body in (("cmd-vel", {"vx": 0.1}), ("deadman", {"held": True}), ("execute-request", {"requested": True})): | Iteration | Binds (suffix, body) for members of (('cmd-vel', {'vx': 0.1}), ('deadman', {'held': True}), ('execute-request', {'requested': True})). | Repeats the enclosed operations in test_teleop_reaches_only_the_booster_path. | Loop body |
| 219 | assert live_ros_client.post(f"/api/robots/unitree_r1/teleop/{suffix}", json=body).status_code == 409 | Assertion | Checks live_ros_client.post(f'/api/robots/unitree_r1/teleop/{suffix}', json=body).status_code == 409. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 220 | assert live_ros_client.post("/api/robots/unitree_r1/teleop/stop").status_code == 409 | Assertion | Checks live_ros_client.post('/api/robots/unitree_r1/teleop/stop').status_code == 409. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 221 | assert spy.calls == 1 and ros_feed.published == [("cmd_vel", 0.1, 0.0, 0.0)]  # Booster publisher unchanged | Assertion | Checks spy.calls == 1 and ros_feed.published == [('cmd_vel', 0.1, 0.0, 0.0)]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | def test_motion_requests_reach_only_the_booster_path(ros_client, monkeypatch): | Function definition | Binds test_motion_requests_reach_only_the_booster_path with arguments ros_client, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_motion_requests_reach_only_the_booster_path |
| 225 | spy = Spy(monkeypatch, _booster(ros_client).paths.motions, "request") | Assignment / annotation | Updates spy from Spy(monkeypatch, _booster(ros_client).paths.motions, 'request'). | Evaluated in test_motion_requests_reach_only_the_booster_path; state changes may affect later calls. | spy |
| 226 | record = ros_client.post("/api/robots/booster_t2/motions/wave_hand/request").json() | Assignment / annotation | Updates record from ros_client.post('/api/robots/booster_t2/motions/wave_hand/request').json(). | Evaluated in test_motion_requests_reach_only_the_booster_path; state changes may affect later calls. | record |
| 227 | assert spy.calls == 1 and record["robot_id"] == "booster_t2" | Assertion | Checks spy.calls == 1 and record['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 228 | log = ros_client.get("/api/robots/booster_t2/motions/log").json() | Assignment / annotation | Updates log from ros_client.get('/api/robots/booster_t2/motions/log').json(). | Evaluated in test_motion_requests_reach_only_the_booster_path; state changes may affect later calls. | log |
| 229 | assert ros_client.post("/api/robots/unitree_r1/motions/wave_hand/request").status_code == 409 | Assertion | Checks ros_client.post('/api/robots/unitree_r1/motions/wave_hand/request').status_code == 409. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 230 | assert spy.calls == 1 | Assertion | Checks spy.calls == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 231 | assert ros_client.get("/api/robots/booster_t2/motions/log").json() == log  # Booster motion log unchanged | Assertion | Checks ros_client.get('/api/robots/booster_t2/motions/log').json() == log. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | def test_booster_paths_cannot_be_reused_by_unitree(monkeypatch): | Function definition | Binds test_booster_paths_cannot_be_reused_by_unitree with arguments monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_paths_cannot_be_reused_by_unitree |
| 235 | """Even if a bug handed Booster's paths to an integrated Unitree adapter, they stay refused.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 236 | unitree = robot_variant("unitree_r1", integration_state="available") | Assignment / annotation | Updates unitree from robot_variant('unitree_r1', integration_state='available'). | Evaluated in test_booster_paths_cannot_be_reused_by_unitree; state changes may affect later calls. | unitree |
| 237 | registry = FixedActiveRegistry("booster_t2", adapters=[BoosterT2Adapter(), unitree]) | Assignment / annotation | Updates registry from FixedActiveRegistry('booster_t2', adapters=[BoosterT2Adapter(), unitree]). | Evaluated in test_booster_paths_cannot_be_reused_by_unitree; state changes may affect later calls. | registry |
| 238 | feed = FakeRosFeed() | Assignment / annotation | Updates feed from FakeRosFeed(). | Evaluated in test_booster_paths_cannot_be_reused_by_unitree; state changes may affect later calls. | feed |
| 239 | app = create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry). | Evaluated in test_booster_paths_cannot_be_reused_by_unitree; state changes may affect later calls. | app |
| 240 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 241 | booster_paths = _booster(client).paths | Assignment / annotation | Updates booster_paths from _booster(client).paths. | Evaluated in test_booster_paths_cannot_be_reused_by_unitree; state changes may affect later calls. | booster_paths |
| 242 | unitree._paths = booster_paths | Assignment / annotation | Updates unitree._paths from booster_paths. | Evaluated in test_booster_paths_cannot_be_reused_by_unitree; state changes may affect later calls. | unitree._paths |
| 243 | spy = Spy(monkeypatch, booster_paths.telemetry, "snapshot") | Assignment / annotation | Updates spy from Spy(monkeypatch, booster_paths.telemetry, 'snapshot'). | Evaluated in test_booster_paths_cannot_be_reused_by_unitree; state changes may affect later calls. | spy |
| 244 | for key in PATH_KEYS: | Iteration | Binds key for members of PATH_KEYS. | Repeats the enclosed operations in test_booster_paths_cannot_be_reused_by_unitree. | Loop body |
| 245 | unsupported = unitree.capability_support(key) == "unsupported" | Assignment / annotation | Updates unsupported from unitree.capability_support(key) == 'unsupported'. | Evaluated in test_booster_paths_cannot_be_reused_by_unitree; state changes may affect later calls. | unsupported |
| 246 | assert unitree.availability(key).error_code == ("CAPABILITY_UNSUPPORTED" if unsupported else "CAPABILITY_UNAVAILABLE") | Assertion | Checks unitree.availability(key).error_code == ('CAPABILITY_UNSUPPORTED' if unsupported else 'CAPABILITY_UNAVAILABLE'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 247 | assert client.get("/api/robots/unitree_r1/telemetry").json()["detail"]["code"] == "CAPABILITY_UNAVAILABLE" | Assertion | Checks client.get('/api/robots/unitree_r1/telemetry').json()['detail']['code'] == 'CAPABILITY_UNAVAILABLE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 248 | assert client.post("/api/robots/unitree_r1/teleop/stop").json()["detail"]["code"] == "CAPABILITY_UNAVAILABLE" | Assertion | Checks client.post('/api/robots/unitree_r1/teleop/stop').json()['detail']['code'] == 'CAPABILITY_UNAVAILABLE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 249 | assert spy.calls == 0 | Assertion | Checks spy.calls == 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 250 | assert feed.published == [] | Assertion | Checks feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 251 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 | # ---- legacy and canonical routes share one adapter path --------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 255 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 256 | @pytest.mark.parametrize( | Function or method call | Applies pytest.mark.parametrize to 'path_key,method,legacy,canonical,body', [('telemetry', 'snapshot', ('GET', '/api/status'), ('GET', '/api/robots/booster_t2/telemetry'), None), …. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 257 | "path_key,method,legacy,canonical,body", | Statement / continuation | Contributes "path_key,method,legacy,canonical,body", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 259 | ("telemetry", "snapshot", ("GET", "/api/status"), ("GET", "/api/robots/booster_t2/telemetry"), None), | Statement / continuation | Contributes ("telemetry", "snapshot", ("GET", "/api/status"), ("GET", "/api/robots/booster_t2/telemetry"), None), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 260 | ("telemetry", "ai_state", ("GET", "/api/ai/state"), None, None), | Statement / continuation | Contributes ("telemetry", "ai_state", ("GET", "/api/ai/state"), None, None), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 261 | ("teleop", "stop", ("POST", "/api/teleop/stop"), ("POST", "/api/robots/booster_t2/teleop/stop"), None), | Statement / continuation | Contributes ("teleop", "stop", ("POST", "/api/teleop/stop"), ("POST", "/api/robots/booster_t2/teleop/stop"), None), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 | ("teleop", "cmd_vel", ("POST", "/api/teleop/cmd-vel"), ("POST", "/api/robots/booster_t2/teleop/cmd-vel"), {"vx": 0.1}), | Statement / continuation | Contributes ("teleop", "cmd_vel", ("POST", "/api/teleop/cmd-vel"), ("POST", "/api/robots/booster_t2/teleop/cmd-vel"), {"vx": 0.1}), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 | ("motions", "catalog", ("GET", "/api/motions/catalog"), ("GET", "/api/robots/booster_t2/motions/catalog"), None), | Statement / continuation | Contributes ("motions", "catalog", ("GET", "/api/motions/catalog"), ("GET", "/api/robots/booster_t2/motions/catalog"), None), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 264 | ("motions", "request", ("POST", "/api/motions/wave_hand/request"), ("POST", "/api/robots/booster_t2/motions/wave_hand/request"), None), | Statement / continuation | Contributes ("motions", "request", ("POST", "/api/motions/wave_hand/request"), ("POST", "/api/robots/booster_t2/motions/wave_hand/request"), None), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 265 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 266 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 267 | def test_legacy_and_canonical_routes_call_the_same_booster_path(live_ros_client, monkeypatch, path_key, method, legacy, canonical, body): | Function definition | Binds test_legacy_and_canonical_routes_call_the_same_booster_path with arguments live_ros_client, monkeypatch, path_key, method, legacy, canonical, body . | Defines the callable during module or class initialization; body runs on invocation. | test_legacy_and_canonical_routes_call_the_same_booster_path |
| 268 | spy = Spy(monkeypatch, _booster(live_ros_client).paths.get(path_key), method) | Assignment / annotation | Updates spy from Spy(monkeypatch, _booster(live_ros_client).paths.get(path_key), method). | Evaluated in test_legacy_and_canonical_routes_call_the_same_booster_path; state changes may affect later calls. | spy |
| 269 | for route in (legacy, canonical): | Iteration | Binds route for members of (legacy, canonical). | Repeats the enclosed operations in test_legacy_and_canonical_routes_call_the_same_booster_path. | Loop body |
| 270 | if route is None: | Conditional | Checks route is None. | Only the matching branch executes in test_legacy_and_canonical_routes_call_the_same_booster_path. | Branch body |
| 271 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in test_legacy_and_canonical_routes_call_the_same_booster_path; effects depend on adjacent lines. | Enclosing construct |
| 272 | before = spy.calls | Assignment / annotation | Updates before from spy.calls. | Evaluated in test_legacy_and_canonical_routes_call_the_same_booster_path; state changes may affect later calls. | before |
| 273 | assert live_ros_client.request(route[0], route[1], json=body).status_code == 200, route | Assertion | Checks live_ros_client.request(route[0], route[1], json=body).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 274 | assert spy.calls == before + 1, route | Assertion | Checks spy.calls == before + 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 275 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 | def test_ai_state_and_config_come_through_the_adapter(ros_client): | Function definition | Binds test_ai_state_and_config_come_through_the_adapter with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_ai_state_and_config_come_through_the_adapter |
| 278 | booster = _booster(ros_client) | Assignment / annotation | Updates booster from _booster(ros_client). | Evaluated in test_ai_state_and_config_come_through_the_adapter; state changes may affect later calls. | booster |
| 279 | assert ros_client.get("/api/ai/state").json() == booster.paths.telemetry.ai_state(100).model_dump(mode="json") | Assertion | Checks ros_client.get('/api/ai/state').json() == booster.paths.telemetry.ai_state(100).model_dump(mode='json'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 280 | execution = ros_client.get("/api/config").json()["execution"] | Assignment / annotation | Updates execution from ros_client.get('/api/config').json()['execution']. | Evaluated in test_ai_state_and_config_come_through_the_adapter; state changes may affect later calls. | execution |
| 281 | catalog = booster.paths.motions.catalog() | Assignment / annotation | Updates catalog from booster.paths.motions.catalog(). | Evaluated in test_ai_state_and_config_come_through_the_adapter; state changes may affect later calls. | catalog |
| 282 | assert execution == { | Assertion | Checks execution == {'physical_execution_enabled': False, 'motion_execution_path': catalog.execution.software_execution, 'detail': catalog.execution.detail}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 283 | "physical_execution_enabled": False, | Statement / continuation | Contributes "physical_execution_enabled": False, to the surrounding expression, declaration or configuration. | Interpreted in test_ai_state_and_config_come_through_the_adapter; effects depend on adjacent lines. | Enclosing construct |
| 284 | "motion_execution_path": catalog.execution.software_execution, | Statement / continuation | Contributes "motion_execution_path": catalog.execution.software_execution, to the surrounding expression, declaration or configuration. | Interpreted in test_ai_state_and_config_come_through_the_adapter; effects depend on adjacent lines. | Enclosing construct |
| 285 | "detail": catalog.execution.detail, | Statement / continuation | Contributes "detail": catalog.execution.detail, to the surrounding expression, declaration or configuration. | Interpreted in test_ai_state_and_config_come_through_the_adapter; effects depend on adjacent lines. | Enclosing construct |
| 286 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 287 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 288 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 289 | # ---- ROS laziness and hardware independence (fresh interpreters) ------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 291 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 292 | def test_metadata_and_capability_reads_load_no_booster_runtime_module(): | Function definition | Binds test_metadata_and_capability_reads_load_no_booster_runtime_module with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_metadata_and_capability_reads_load_no_booster_runtime_module |
| 293 | loaded = _run(''' | Assignment / annotation | Updates loaded from _run('\\nfrom app.robots.registry import RobotRegistry\\nregistry = RobotRegistry()\\nfor robot_id in ("booster_t2", "unitree_r1"):\\n adapter = registry.adapter(r…. | Evaluated in test_metadata_and_capability_reads_load_no_booster_runtime_module; state changes may affect later calls. | loaded |
| 294 | from app.robots.registry import RobotRegistry | Statement / continuation | Contributes from app.robots.registry import RobotRegistry to the surrounding expression, declaration or configuration. | Interpreted in test_metadata_and_capability_reads_load_no_booster_runtime_module; effects depend on adjacent lines. | Enclosing construct |
| 295 | registry = RobotRegistry() | Statement / continuation | Contributes registry = RobotRegistry() to the surrounding expression, declaration or configuration. | Interpreted in test_metadata_and_capability_reads_load_no_booster_runtime_module; effects depend on adjacent lines. | Enclosing construct |
| 296 | for robot_id in ("booster_t2", "unitree_r1"): | Statement / continuation | Contributes for robot_id in ("booster_t2", "unitree_r1"): to the surrounding expression, declaration or configuration. | Interpreted in test_metadata_and_capability_reads_load_no_booster_runtime_module; effects depend on adjacent lines. | Enclosing construct |
| 297 | adapter = registry.adapter(robot_id) | Statement / continuation | Contributes adapter = registry.adapter(robot_id) to the surrounding expression, declaration or configuration. | Interpreted in test_metadata_and_capability_reads_load_no_booster_runtime_module; effects depend on adjacent lines. | Enclosing construct |
| 298 | adapter.descriptor, adapter.capabilities(), adapter.runtime_status() | Statement / continuation | Contributes adapter.descriptor, adapter.capabilities(), adapter.runtime_status() to the surrounding expression, declaration or configuration. | Interpreted in test_metadata_and_capability_reads_load_no_booster_runtime_module; effects depend on adjacent lines. | Enclosing construct |
| 299 | [adapter.availability(key) for key in ("telemetry", "teleop", "motions")] | Statement / continuation | Contributes [adapter.availability(key) for key in ("telemetry", "teleop", "motions")] to the surrounding expression, declaration or configuration. | Interpreted in test_metadata_and_capability_reads_load_no_booster_runtime_module; effects depend on adjacent lines. | Enclosing construct |
| 300 | print(json.dumps(sorted(m for m in sys.modules if m.startswith(("app.robots.booster_t2", "unitree", "rclpy"))))) | Statement / continuation | Contributes print(json.dumps(sorted(m for m in sys.modules if m.startswith(("app.robots.booster_t2", "unitree", "rclpy"))))) to the surrounding expression, declaration or configuration. | Interpreted in test_metadata_and_capability_reads_load_no_booster_runtime_module; effects depend on adjacent lines. | Enclosing construct |
| 301 | ''') | Statement / continuation | Contributes ''') to the surrounding expression, declaration or configuration. | Interpreted in test_metadata_and_capability_reads_load_no_booster_runtime_module; effects depend on adjacent lines. | Enclosing construct |
| 302 | assert loaded == ["app.robots.booster_t2", "app.robots.booster_t2.adapter"] | Assertion | Checks loaded == ['app.robots.booster_t2', 'app.robots.booster_t2.adapter']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 303 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 304 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 305 | def test_mock_mode_runs_without_ros(): | Function definition | Binds test_mock_mode_runs_without_ros with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_mock_mode_runs_without_ros |
| 306 | result = _run(''' | Assignment / annotation | Updates result from _run('\\nfrom fastapi.testclient import TestClient\\nfrom app.config.settings import Settings\\nfrom app.main import create_app\\napp = create_app(Settings(mock_mo…. | Evaluated in test_mock_mode_runs_without_ros; state changes may affect later calls. | result |
| 307 | from fastapi.testclient import TestClient | Statement / continuation | Contributes from fastapi.testclient import TestClient to the surrounding expression, declaration or configuration. | Interpreted in test_mock_mode_runs_without_ros; effects depend on adjacent lines. | Enclosing construct |
| 308 | from app.config.settings import Settings | Statement / continuation | Contributes from app.config.settings import Settings to the surrounding expression, declaration or configuration. | Interpreted in test_mock_mode_runs_without_ros; effects depend on adjacent lines. | Enclosing construct |
| 309 | from app.main import create_app | Statement / continuation | Contributes from app.main import create_app to the surrounding expression, declaration or configuration. | Interpreted in test_mock_mode_runs_without_ros; effects depend on adjacent lines. | Enclosing construct |
| 310 | app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False) | Statement / continuation | Contributes app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False) to the surrounding expression, declaration or configuration. | Interpreted in test_mock_mode_runs_without_ros; effects depend on adjacent lines. | Enclosing construct |
| 311 | with TestClient(app, base_url="http://127.0.0.1:8000", client=("127.0.0.1", 50000)) as c: | Statement / continuation | Contributes with TestClient(app, base_url="http://127.0.0.1:8000", client=("127.0.0.1", 50000)) as c: to the surrounding expression, declaration or configuration. | Interpreted in test_mock_mode_runs_without_ros; effects depend on adjacent lines. | Enclosing construct |
| 312 | codes = [c.get(u).status_code for u in ("/api/health", "/api/robots/booster_t2/telemetry", "/api/ai/state")] | Statement / continuation | Contributes codes = [c.get(u).status_code for u in ("/api/health", "/api/robots/booster_t2/telemetry", "/api/ai/state")] to the surrounding expression, declaration or configuration. | Interpreted in test_mock_mode_runs_without_ros; effects depend on adjacent lines. | Enclosing construct |
| 313 | codes.append(c.post("/api/robots/booster_t2/teleop/stop").status_code) | Statement / continuation | Contributes codes.append(c.post("/api/robots/booster_t2/teleop/stop").status_code) to the surrounding expression, declaration or configuration. | Interpreted in test_mock_mode_runs_without_ros; effects depend on adjacent lines. | Enclosing construct |
| 314 | print(json.dumps({"codes": codes, "modules": sorted(m for m in sys.modules if m.startswith(("rclpy", "app.robots.booster_t2.ros.")))})) | Statement / continuation | Contributes print(json.dumps({"codes": codes, "modules": sorted(m for m in sys.modules if m.startswith(("rclpy", "app.robots.booster_t2.ros.")))})) to the surrounding expression, declaration or configuration. | Interpreted in test_mock_mode_runs_without_ros; effects depend on adjacent lines. | Enclosing construct |
| 315 | ''') | Statement / continuation | Contributes ''') to the surrounding expression, declaration or configuration. | Interpreted in test_mock_mode_runs_without_ros; effects depend on adjacent lines. | Enclosing construct |
| 316 | assert result["codes"] == [200, 200, 200, 200] | Assertion | Checks result['codes'] == [200, 200, 200, 200]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 317 | # Only the plain-Python cache and converters; no ROS manager, bridge or rclpy. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 318 | assert set(result["modules"]) &lt;= {"app.robots.booster_t2.ros.topic_cache", "app.robots.booster_t2.ros.robot_msg_convert"} | Assertion | Checks set(result['modules']) &lt;= {'app.robots.booster_t2.ros.topic_cache', 'app.robots.booster_t2.ros.robot_msg_convert'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 319 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 320 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 321 | def test_ros_mode_without_rclpy_degrades_to_common_errors(): | Function definition | Binds test_ros_mode_without_rclpy_degrades_to_common_errors with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_ros_mode_without_rclpy_degrades_to_common_errors |
| 322 | result = _run(''' | Assignment / annotation | Updates result from _run('\\nfrom fastapi.testclient import TestClient\\nfrom app.config.settings import Settings\\nfrom app.main import create_app\\napp = create_app(Settings(mock_mo…. | Evaluated in test_ros_mode_without_rclpy_degrades_to_common_errors; state changes may affect later calls. | result |
| 323 | from fastapi.testclient import TestClient | Statement / continuation | Contributes from fastapi.testclient import TestClient to the surrounding expression, declaration or configuration. | Interpreted in test_ros_mode_without_rclpy_degrades_to_common_errors; effects depend on adjacent lines. | Enclosing construct |
| 324 | from app.config.settings import Settings | Statement / continuation | Contributes from app.config.settings import Settings to the surrounding expression, declaration or configuration. | Interpreted in test_ros_mode_without_rclpy_degrades_to_common_errors; effects depend on adjacent lines. | Enclosing construct |
| 325 | from app.main import create_app | Statement / continuation | Contributes from app.main import create_app to the surrounding expression, declaration or configuration. | Interpreted in test_ros_mode_without_rclpy_degrades_to_common_errors; effects depend on adjacent lines. | Enclosing construct |
| 326 | app = create_app(Settings(mock_mode=False), run_background=False) | Statement / continuation | Contributes app = create_app(Settings(mock_mode=False), run_background=False) to the surrounding expression, declaration or configuration. | Interpreted in test_ros_mode_without_rclpy_degrades_to_common_errors; effects depend on adjacent lines. | Enclosing construct |
| 327 | with TestClient(app, base_url="http://127.0.0.1:8000", client=("127.0.0.1", 50000)) as c: | Statement / continuation | Contributes with TestClient(app, base_url="http://127.0.0.1:8000", client=("127.0.0.1", 50000)) as c: to the surrounding expression, declaration or configuration. | Interpreted in test_ros_mode_without_rclpy_degrades_to_common_errors; effects depend on adjacent lines. | Enclosing construct |
| 328 | health = c.get("/api/health").json() | Statement / continuation | Contributes health = c.get("/api/health").json() to the surrounding expression, declaration or configuration. | Interpreted in test_ros_mode_without_rclpy_degrades_to_common_errors; effects depend on adjacent lines. | Enclosing construct |
| 329 | stop = c.post("/api/robots/booster_t2/teleop/stop") | Statement / continuation | Contributes stop = c.post("/api/robots/booster_t2/teleop/stop") to the surrounding expression, declaration or configuration. | Interpreted in test_ros_mode_without_rclpy_degrades_to_common_errors; effects depend on adjacent lines. | Enclosing construct |
| 330 | status = c.get("/api/robots/booster_t2/status").json() | Statement / continuation | Contributes status = c.get("/api/robots/booster_t2/status").json() to the surrounding expression, declaration or configuration. | Interpreted in test_ros_mode_without_rclpy_degrades_to_common_errors; effects depend on adjacent lines. | Enclosing construct |
| 331 | print(json.dumps({"health": health, "stop": [stop.status_code, stop.json()], "status": status})) | Statement / continuation | Contributes print(json.dumps({"health": health, "stop": [stop.status_code, stop.json()], "status": status})) to the surrounding expression, declaration or configuration. | Interpreted in test_ros_mode_without_rclpy_degrades_to_common_errors; effects depend on adjacent lines. | Enclosing construct |
| 332 | ''') | Statement / continuation | Contributes ''') to the surrounding expression, declaration or configuration. | Interpreted in test_ros_mode_without_rclpy_degrades_to_common_errors; effects depend on adjacent lines. | Enclosing construct |
| 333 | assert result["health"]["status"] == "ok" and result["health"]["mode"] == "ROS" | Assertion | Checks result['health']['status'] == 'ok' and result['health']['mode'] == 'ROS'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 334 | assert result["health"]["ros_link"] == "ERROR" | Assertion | Checks result['health']['ros_link'] == 'ERROR'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 335 | code, body = result["stop"] | Assignment / annotation | Updates (code, body) from result['stop']. | Evaluated in test_ros_mode_without_rclpy_degrades_to_common_errors; state changes may affect later calls. | (code, body) |
| 336 | assert code == 503 and body["detail"]["code"] == "RUNTIME_UNAVAILABLE" and body["detail"]["robot_id"] == "booster_t2" | Assertion | Checks code == 503 and body['detail']['code'] == 'RUNTIME_UNAVAILABLE' and (body['detail']['robot_id'] == 'booster_t2'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 337 | assert set(body["detail"]) == {"code", "message", "robot_id", "retryable", "details"} | Assertion | Checks set(body['detail']) == {'code', 'message', 'robot_id', 'retryable', 'details'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 338 | assert result["status"]["execution_mode"] == "DRY_RUN" | Assertion | Checks result['status']['execution_mode'] == 'DRY_RUN'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 339 | assert result["status"]["runtime"]["physical_commands_enabled"] is False | Assertion | Checks result['status']['runtime']['physical_commands_enabled'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-5cd0d16919a3db"></a>

#### 10.398 Booster_T2/dashboard/backend/tests/test_booster_motion_simulation.py

- Package and format — · python · test/development. 207 lines.
- Role Stage 18: Booster software motion execution through the common motions API..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/test_common_api.py](#f-1fb83a98629850).
- Referenced by [Booster_T2/dashboard/backend/tests/test_ai_tasks.py](#f-27791be354e15c), [Booster_T2/dashboard/backend/tests/test_command_policy.py](#f-452104616232c8), [Booster_T2/dashboard/backend/tests/test_motion_lifecycle_recovery.py](part_047.md#f-56fb1e356327f3).
- Definitions FakeClock L30, Sim L41, sim L69, test_dry_run_only_validates_and_never_dispatches L77, test_simulate_runs_the_lifecycle_through_the_action_port L83, test_physical_is_refused_and_nothing_is_dispatched L100, test_catalog_offers_simulate_only_where_the_port_allows_it L108, test_validation_and_policy_refusals_never_reach_the_backend L117, test_failures_end_truthfully_and_never_as_completed L134, test_an_unavailable_simulation_is_a_retryable_503_with_nothing_recorded L143, test_one_motion_at_a_time_is_a_conflict L155, test_a_repeated_request_id_returns_the_same_request L163, test_simulation_runs_while_connecting_but_teleop_movement_does_not L179, test_a_robot_switch_moves_no_motion_and_sends_nothing L188, test_unitree_is_not_affected L204, __init__ L31, __call__ L34, advance L37, __init__ L44, __enter__ L54, __exit__ L58, post L61, status L64.

**Original source with line numbers**

```python
    1  """Stage 18: Booster software motion execution through the common motions API.
    2  
    3      POST /api/robots/booster_t2/motions/{id}/request {"mode": "simulate"}
    4        -> MotionRequests (identity) -> RobotScope -> Booster MotionService
    5           (guard, validation) -> BoosterActionPort -> simulation backend
    6  
    7  Deterministic: the port runs on a fake clock and a scripted simulation
    8  backend; nothing reaches a robot.
    9  """
   10  
   11  from __future__ import annotations
   12  
   13  import pytest
   14  from fastapi.testclient import TestClient
   15  
   16  from app.config.settings import Settings
   17  from app.main import create_app
   18  from app.models.status import Link, LinkState
   19  from app.robots.booster_t2 import BoosterT2Adapter
   20  from app.robots.booster_t2.actions import load_action_package
   21  from app.robots.registry import RobotRegistry
   22  from app.robots.unitree_r1 import UnitreeR1Adapter
   23  from tests.conftest import LOCAL, FakeRosFeed, robot_variant
   24  from tests.test_common_api import _error
   25  
   26  actions = load_action_package()
   27  WAVE = actions.APPROVED["wave_hand"]
   28  
   29  
   30  class FakeClock:
   31      def __init__(self) -> None:
   32          self.now = 2_000_000.0
   33  
   34      def __call__(self) -> float:
   35          return self.now
   36  
   37      def advance(self, seconds: float) -> None:
   38          self.now += seconds
   39  
   40  
   41  class Sim:
   42      """An app whose Booster action port runs a scripted simulation on a fake clock."""
   43  
   44      def __init__(self, scenario="success", unitree_selectable=False, **per_action):
   45          self.clock = FakeClock()
   46          self.backend = actions.MockActionBackend(scenario, per_action=per_action or None)
   47          booster = BoosterT2Adapter(action_port_factory=lambda: actions.create_port(simulation=self.backend, clock=self.clock))
   48          unitree = robot_variant("unitree_r1", integration_state="available") if unitree_selectable else UnitreeR1Adapter()
   49          registry = RobotRegistry([booster, unitree])
   50          # A connected robot (Stage 21: movement needs a live robot link; software modes do not).
   51          self.feed = FakeRosFeed().robot_live()
   52          self.app = create_app(Settings(mock_mode=False), feed=self.feed, run_background=False, registry=registry)
   53  
   54      def __enter__(self):
   55          self.client = TestClient(self.app, **LOCAL).__enter__()
   56          return self
   57  
   58      def __exit__(self, *exc):
   59          self.client.__exit__(*exc)
   60  
   61      def post(self, action="wave_hand", mode="simulate", robot="booster_t2", **body):
   62          return self.client.post(f"/api/robots/{robot}/motions/{action}/request", json={"mode": mode, **body})
   63  
   64      def status(self, robot="booster_t2"):
   65          return self.client.get(f"/api/robots/{robot}/motions/status").json()
   66  
   67  
   68  @pytest.fixture
   69  def sim():
   70      with Sim() as s:
   71          yield s
   72  
   73  
   74  # ---- modes ----------------------------------------------------------------------------------------
   75  
   76  
   77  def test_dry_run_only_validates_and_never_dispatches(sim):
   78      record = sim.post(mode="dry_run").json()
   79      assert record["state"] == "VALIDATED" and record["backend"] == "validation" and record["physical"] is False
   80      assert sim.backend.starts == [] and sim.feed.published == []
   81  
   82  
   83  def test_simulate_runs_the_lifecycle_through_the_action_port(sim):
   84      record = sim.post(request_id="sim-1").json()
   85      assert record["state"] == "RUNNING" and record["backend"] == "simulation" and record["mode"] == "simulate"
   86      assert record["started_at"] == record["requested_at"] and record["finished_at"] is None and record["physical"] is False
   87      assert sim.backend.starts == [("sim-1", "wave_hand")]
   88      running = sim.status()
   89      assert running["active"]["request_id"] == "sim-1" and running["active"]["state"] == "RUNNING"
   90  
   91      sim.clock.advance(WAVE.simulated_duration_s + 0.1)
   92      done = sim.status()
   93      assert done["active"] is None and done["last"]["state"] == "COMPLETED"
   94      assert [e["state"] for e in done["last"]["events"]] == ["RUNNING", "COMPLETED"]
   95      assert done["last"]["finished_at"] > done["last"]["started_at"]
   96      assert sim.client.get("/api/robots/booster_t2/motions/log").json()[0]["state"] == "COMPLETED"
   97      assert sim.feed.published == []  # nothing reached ROS
   98  
   99  
  100  def test_physical_is_refused_and_nothing_is_dispatched(sim):
  101      detail = _error(sim.post(mode="physical"), "COMMAND_DISABLED")
  102      assert detail["details"]["reason"] == "physical_execution_disabled"
  103      assert detail["details"]["hardware_acceptance"] == "NOT_ACCEPTED" and detail["details"]["physical_backend_configured"] is False
  104      assert {"backend_configured", "policy_enabled", "hardware_accepted"} <= set(detail["details"]["missing"])
  105      assert sim.backend.starts == [] and sim.client.get("/api/robots/booster_t2/motions/log").json() == []
  106  
  107  
  108  def test_catalog_offers_simulate_only_where_the_port_allows_it(sim):
  109      actions_by_id = {a["id"]: a for a in sim.client.get("/api/robots/booster_t2/motions/catalog").json()["actions"]}
  110      assert actions_by_id["wave_hand"]["modes"] == ["dry_run", "simulate"]
  111      assert actions_by_id["mode_damping"]["modes"] == ["dry_run"] and "Protected" in actions_by_id["mode_damping"]["mode_detail"]
  112      assert actions_by_id["gripper_open_left"]["modes"] == ["dry_run", "simulate"]
  113      assert actions_by_id["dance"]["modes"] == ["dry_run"] and actions_by_id["dance"]["mode_detail"] is None
  114      assert all("physical" not in a["modes"] for a in actions_by_id.values())
  115  
  116  
  117  def test_validation_and_policy_refusals_never_reach_the_backend(sim):
  118      rejected = sim.post("dance").json()  # not supported on T2: validation rejects it, as for a dry run
  119      assert rejected["state"] == "REJECTED" and rejected["backend"] == "validation"
  120      assert _error(sim.post("mode_damping"), "COMMAND_DISABLED")["details"]["reason"] == "protected"
  121      assert sim.backend.starts == []
  122  
  123  
  124  # ---- outcomes -------------------------------------------------------------------------------------------
  125  
  126  
  127  @pytest.mark.parametrize("scenario,after,state,accepted", [
  128      ("fail", WAVE.simulated_duration_s + 0.1, "FAILED", True),
  129      ("hang", WAVE.timeout_s + 0.1, "TIMED_OUT", True),
  130      ("reject", 0.0, "REJECTED", False),
  131      ("no_response", 0.0, "UNCONFIRMED", True),
  132      ("contact_lost", WAVE.simulated_duration_s, "UNCONFIRMED", True),
  133  ])
  134  def test_failures_end_truthfully_and_never_as_completed(scenario, after, state, accepted):
  135      with Sim(scenario) as s:
  136          s.post(request_id="r")
  137          s.clock.advance(after)
  138          last = s.status()["last"]
  139          assert last["state"] == state and last["accepted"] is accepted and last["finished_at"] is not None
  140          assert "COMPLETED" not in [e["state"] for e in last["events"]]
  141  
  142  
  143  def test_an_unavailable_simulation_is_a_retryable_503_with_nothing_recorded():
  144      with Sim("unavailable") as s:
  145          assert _error(s.post(), "RUNTIME_UNAVAILABLE")["details"]["reason"] == "action_interface_unavailable"
  146          assert s.client.get("/api/robots/booster_t2/motions/log").json() == []
  147          catalog = s.client.get("/api/robots/booster_t2/motions/catalog").json()
  148          assert catalog["execution"]["simulation"] is False
  149          assert {a["id"]: a["modes"] for a in catalog["actions"]}["wave_hand"] == ["dry_run"]
  150  
  151  
  152  # ---- concurrency and identity -----------------------------------------------------------------------------
  153  
  154  
  155  def test_one_motion_at_a_time_is_a_conflict(sim):
  156      sim.post("dance_charleston", request_id="a")
  157      detail = _error(sim.post(request_id="b"), "MOTION_CONFLICT")
  158      assert detail["details"] == {"reason": "busy", "active_request_id": "a"}
  159      assert sim.post(mode="dry_run").json()["state"] == "VALIDATED"  # validation is not blocked
  160      assert len(sim.backend.starts) == 1
  161  
  162  
  163  def test_a_repeated_request_id_returns_the_same_request(sim):
  164      first = sim.post(request_id="dup").json()
  165      again = sim.post(request_id="dup").json()
  166      assert again["seq"] == first["seq"] and sim.backend.starts == [("dup", "wave_hand")]
  167      sim.clock.advance(WAVE.simulated_duration_s + 0.1)
  168      assert sim.post(request_id="dup").json()["state"] == "COMPLETED"  # retried after completion: no new run
  169      assert len(sim.client.get("/api/robots/booster_t2/motions/log").json()) == 1
  170      detail = _error(sim.post("handshake", request_id="dup"), "REQUEST_ID_CONFLICT")
  171      assert detail["details"]["action_id"] == "wave_hand"
  172      _error(sim.post(mode="dry_run", request_id="dup"), "REQUEST_ID_CONFLICT")
  173      assert sim.backend.starts == [("dup", "wave_hand")]
  174  
  175  
  176  # ---- guards and robots ------------------------------------------------------------------------------------
  177  
  178  
  179  def test_simulation_runs_while_connecting_but_teleop_movement_does_not(sim):
  180      """Stage 21: simulation is software-only; a robot link that is still connecting refuses movement only."""
  181      sim.feed.link = Link(state=LinkState.UNKNOWN, detail="Discovering ROS graph")
  182      assert sim.post(request_id="s1").json()["state"] == "RUNNING"
  183      detail = _error(sim.client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.1}), "RUNTIME_UNAVAILABLE")
  184      assert detail["details"] == {"reason": "connecting", "connection_state": "CONNECTING"}
  185      assert sim.backend.starts == [("s1", "wave_hand")] and sim.feed.published == []
  186  
  187  
  188  def test_a_robot_switch_moves_no_motion_and_sends_nothing():
  189      with Sim(unitree_selectable=True) as s:
  190          s.post("dance_charleston", request_id="a-1")
  191          assert s.client.post("/api/robots/active/unitree_r1").status_code == 200
  192          # Booster still owns its running action; the new robot never shows it.
  193          assert s.status()["active"]["request_id"] == "a-1"
  194          _error(s.client.get("/api/robots/unitree_r1/motions/status"), "CAPABILITY_UNAVAILABLE")
  195          # Booster requests after the switch are refused, never redirected.
  196          _error(s.post(request_id="a-2"), "ROBOT_COMMAND_TARGET_MISMATCH")
  197          _error(s.post(robot="unitree_r1"), "CAPABILITY_UNAVAILABLE")
  198          # No implicit stop or cancel: the action finishes on its own robot.
  199          s.clock.advance(actions.APPROVED["dance_charleston"].simulated_duration_s + 0.1)
  200          assert s.status()["last"]["state"] == "COMPLETED"
  201          assert s.backend.starts == [("a-1", "dance_charleston")] and s.feed.published == []
  202  
  203  
  204  def test_unitree_is_not_affected(sim):
  205      for mode in ("dry_run", "simulate", "physical"):
  206          _error(sim.post("stance", robot="unitree_r1", mode=mode), "ROBOT_COMMAND_TARGET_MISMATCH")  # not active
  207      assert sim.backend.starts == [] and sim.client.get("/api/robots/unitree_r1/motions/log").json() == []
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 18: Booster software motion execution through the common motions API. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | POST /api/robots/booster_t2/motions/{id}/request {"mode": "simulate"} | Statement / continuation | Contributes POST /api/robots/booster_t2/motions/{id}/request {"mode": "simulate"} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | -&gt; MotionRequests (identity) -&gt; RobotScope -&gt; Booster MotionService | Statement / continuation | Contributes -&gt; MotionRequests (identity) -&gt; RobotScope -&gt; Booster MotionService to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | (guard, validation) -&gt; BoosterActionPort -&gt; simulation backend | Statement / continuation | Contributes (guard, validation) -&gt; BoosterActionPort -&gt; simulation backend to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | Deterministic: the port runs on a fake clock and a scripted simulation | Statement / continuation | Contributes Deterministic: the port runs on a fake clock and a scripted simulation to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | backend; nothing reaches a robot. | Statement / continuation | Contributes backend; nothing reaches a robot. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.models.status import Link, LinkState | Python import | from app.models.status import Link, LinkState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from app.robots.booster_t2.actions import load_action_package | Python import | from app.robots.booster_t2.actions import load_action_package | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.robots.unitree_r1 import UnitreeR1Adapter | Python import | from app.robots.unitree_r1 import UnitreeR1Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from tests.conftest import LOCAL, FakeRosFeed, robot_variant | Python import | from tests.conftest import LOCAL, FakeRosFeed, robot_variant | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from tests.test_common_api import _error | Python import | from tests.test_common_api import _error | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | actions = load_action_package() | Assignment / annotation | Updates actions from load_action_package(). | Evaluated in module / file scope; state changes may affect later calls. | actions |
| 27 | WAVE = actions.APPROVED["wave_hand"] | Assignment / annotation | Updates WAVE from actions.APPROVED['wave_hand']. | Evaluated in module / file scope; state changes may affect later calls. | WAVE |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | class FakeClock: | Class definition | Binds FakeClock with bases object. | Class body is evaluated when the definition is reached. | FakeClock |
| 31 | def __init__(self) -&gt; None: | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 32 | self.now = 2_000_000.0 | Assignment / annotation | Updates self.now from 2000000.0. | Evaluated in FakeClock.__init__; state changes may affect later calls. | self.now |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | def __call__(self) -&gt; float: | Function definition | Binds __call__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __call__ |
| 35 | return self.now | Return | Exits with self.now. | Control and any result return to the caller. | Caller |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | def advance(self, seconds: float) -&gt; None: | Function definition | Binds advance with arguments self, seconds: float . | Defines the callable during module or class initialization; body runs on invocation. | advance |
| 38 | self.now += seconds | Assignment / annotation | Updates self.now from seconds. | Evaluated in FakeClock.advance; state changes may affect later calls. | self.now |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | class Sim: | Class definition | Binds Sim with bases object. | Class body is evaluated when the definition is reached. | Sim |
| 42 | """An app whose Booster action port runs a scripted simulation on a fake clock.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | def __init__(self, scenario="success", unitree_selectable=False, **per_action): | Function definition | Binds __init__ with arguments self, scenario='success', unitree_selectable=False, **per_action . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 45 | self.clock = FakeClock() | Assignment / annotation | Updates self.clock from FakeClock(). | Evaluated in Sim.__init__; state changes may affect later calls. | self.clock |
| 46 | self.backend = actions.MockActionBackend(scenario, per_action=per_action or None) | Assignment / annotation | Updates self.backend from actions.MockActionBackend(scenario, per_action=per_action or None). | Evaluated in Sim.__init__; state changes may affect later calls. | self.backend |
| 47 | booster = BoosterT2Adapter(action_port_factory=lambda: actions.create_port(simulation=self.backend, clock=self.clock)) | Assignment / annotation | Updates booster from BoosterT2Adapter(action_port_factory=lambda: actions.create_port(simulation=self.backend, clock=self.clock)). | Evaluated in Sim.__init__; state changes may affect later calls. | booster |
| 48 | unitree = robot_variant("unitree_r1", integration_state="available") if unitree_selectable else UnitreeR1Adapter() | Assignment / annotation | Updates unitree from robot_variant('unitree_r1', integration_state='available') if unitree_selectable else UnitreeR1Adapter(). | Evaluated in Sim.__init__; state changes may affect later calls. | unitree |
| 49 | registry = RobotRegistry([booster, unitree]) | Assignment / annotation | Updates registry from RobotRegistry([booster, unitree]). | Evaluated in Sim.__init__; state changes may affect later calls. | registry |
| 50 | # A connected robot (Stage 21: movement needs a live robot link; software modes do not). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 51 | self.feed = FakeRosFeed().robot_live() | Assignment / annotation | Updates self.feed from FakeRosFeed().robot_live(). | Evaluated in Sim.__init__; state changes may affect later calls. | self.feed |
| 52 | self.app = create_app(Settings(mock_mode=False), feed=self.feed, run_background=False, registry=registry) | Assignment / annotation | Updates self.app from create_app(Settings(mock_mode=False), feed=self.feed, run_background=False, registry=registry). | Evaluated in Sim.__init__; state changes may affect later calls. | self.app |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | def __enter__(self): | Function definition | Binds __enter__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __enter__ |
| 55 | self.client = TestClient(self.app, **LOCAL).__enter__() | Assignment / annotation | Updates self.client from TestClient(self.app, **LOCAL).__enter__(). | Evaluated in Sim.__enter__; state changes may affect later calls. | self.client |
| 56 | return self | Return | Exits with self. | Control and any result return to the caller. | Caller |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | def __exit__(self, *exc): | Function definition | Binds __exit__ with arguments self, *exc . | Defines the callable during module or class initialization; body runs on invocation. | __exit__ |
| 59 | self.client.__exit__(*exc) | Function or method call | Applies self.client.__exit__ to *exc. | Runs when Sim.__exit__ reaches the expression. | self.client.__exit__ |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | def post(self, action="wave_hand", mode="simulate", robot="booster_t2", **body): | Function definition | Binds post with arguments self, action='wave_hand', mode='simulate', robot='booster_t2', **body . | Defines the callable during module or class initialization; body runs on invocation. | post |
| 62 | return self.client.post(f"/api/robots/{robot}/motions/{action}/request", json={"mode": mode, **body}) | Return | Exits with self.client.post(f'/api/robots/{robot}/motions/{action}/request', json={'mode': mode, **body}). | Control and any result return to the caller. | Caller |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def status(self, robot="booster_t2"): | Function definition | Binds status with arguments self, robot='booster_t2' . | Defines the callable during module or class initialization; body runs on invocation. | status |
| 65 | return self.client.get(f"/api/robots/{robot}/motions/status").json() | Return | Exits with self.client.get(f'/api/robots/{robot}/motions/status').json(). | Control and any result return to the caller. | Caller |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | @pytest.fixture | Statement / continuation | Contributes @pytest.fixture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | def sim(): | Function definition | Binds sim with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | sim |
| 70 | with Sim() as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 71 | yield s | Statement / continuation | Contributes yield s to the surrounding expression, declaration or configuration. | Interpreted in sim; effects depend on adjacent lines. | Enclosing construct |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | # ---- modes ---------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | def test_dry_run_only_validates_and_never_dispatches(sim): | Function definition | Binds test_dry_run_only_validates_and_never_dispatches with arguments sim . | Defines the callable during module or class initialization; body runs on invocation. | test_dry_run_only_validates_and_never_dispatches |
| 78 | record = sim.post(mode="dry_run").json() | Assignment / annotation | Updates record from sim.post(mode='dry_run').json(). | Evaluated in test_dry_run_only_validates_and_never_dispatches; state changes may affect later calls. | record |
| 79 | assert record["state"] == "VALIDATED" and record["backend"] == "validation" and record["physical"] is False | Assertion | Checks record['state'] == 'VALIDATED' and record['backend'] == 'validation' and (record['physical'] is False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 80 | assert sim.backend.starts == [] and sim.feed.published == [] | Assertion | Checks sim.backend.starts == [] and sim.feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | def test_simulate_runs_the_lifecycle_through_the_action_port(sim): | Function definition | Binds test_simulate_runs_the_lifecycle_through_the_action_port with arguments sim . | Defines the callable during module or class initialization; body runs on invocation. | test_simulate_runs_the_lifecycle_through_the_action_port |
| 84 | record = sim.post(request_id="sim-1").json() | Assignment / annotation | Updates record from sim.post(request_id='sim-1').json(). | Evaluated in test_simulate_runs_the_lifecycle_through_the_action_port; state changes may affect later calls. | record |
| 85 | assert record["state"] == "RUNNING" and record["backend"] == "simulation" and record["mode"] == "simulate" | Assertion | Checks record['state'] == 'RUNNING' and record['backend'] == 'simulation' and (record['mode'] == 'simulate'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 86 | assert record["started_at"] == record["requested_at"] and record["finished_at"] is None and record["physical"] is False | Assertion | Checks record['started_at'] == record['requested_at'] and record['finished_at'] is None and (record['physical'] is False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 87 | assert sim.backend.starts == [("sim-1", "wave_hand")] | Assertion | Checks sim.backend.starts == [('sim-1', 'wave_hand')]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 88 | running = sim.status() | Assignment / annotation | Updates running from sim.status(). | Evaluated in test_simulate_runs_the_lifecycle_through_the_action_port; state changes may affect later calls. | running |
| 89 | assert running["active"]["request_id"] == "sim-1" and running["active"]["state"] == "RUNNING" | Assertion | Checks running['active']['request_id'] == 'sim-1' and running['active']['state'] == 'RUNNING'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | sim.clock.advance(WAVE.simulated_duration_s + 0.1) | Function or method call | Applies sim.clock.advance to WAVE.simulated_duration_s + 0.1. | Runs when test_simulate_runs_the_lifecycle_through_the_action_port reaches the expression. | sim.clock.advance |
| 92 | done = sim.status() | Assignment / annotation | Updates done from sim.status(). | Evaluated in test_simulate_runs_the_lifecycle_through_the_action_port; state changes may affect later calls. | done |
| 93 | assert done["active"] is None and done["last"]["state"] == "COMPLETED" | Assertion | Checks done['active'] is None and done['last']['state'] == 'COMPLETED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 94 | assert [e["state"] for e in done["last"]["events"]] == ["RUNNING", "COMPLETED"] | Assertion | Checks [e['state'] for e in done['last']['events']] == ['RUNNING', 'COMPLETED']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 95 | assert done["last"]["finished_at"] &gt; done["last"]["started_at"] | Assertion | Checks done['last']['finished_at'] &gt; done['last']['started_at']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 96 | assert sim.client.get("/api/robots/booster_t2/motions/log").json()[0]["state"] == "COMPLETED" | Assertion | Checks sim.client.get('/api/robots/booster_t2/motions/log').json()[0]['state'] == 'COMPLETED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 97 | assert sim.feed.published == []  # nothing reached ROS | Assertion | Checks sim.feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | def test_physical_is_refused_and_nothing_is_dispatched(sim): | Function definition | Binds test_physical_is_refused_and_nothing_is_dispatched with arguments sim . | Defines the callable during module or class initialization; body runs on invocation. | test_physical_is_refused_and_nothing_is_dispatched |
| 101 | detail = _error(sim.post(mode="physical"), "COMMAND_DISABLED") | Assignment / annotation | Updates detail from _error(sim.post(mode='physical'), 'COMMAND_DISABLED'). | Evaluated in test_physical_is_refused_and_nothing_is_dispatched; state changes may affect later calls. | detail |
| 102 | assert detail["details"]["reason"] == "physical_execution_disabled" | Assertion | Checks detail['details']['reason'] == 'physical_execution_disabled'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 103 | assert detail["details"]["hardware_acceptance"] == "NOT_ACCEPTED" and detail["details"]["physical_backend_configured"] is False | Assertion | Checks detail['details']['hardware_acceptance'] == 'NOT_ACCEPTED' and detail['details']['physical_backend_configured'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 104 | assert {"backend_configured", "policy_enabled", "hardware_accepted"} &lt;= set(detail["details"]["missing"]) | Assertion | Checks {'backend_configured', 'policy_enabled', 'hardware_accepted'} &lt;= set(detail['details']['missing']). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 105 | assert sim.backend.starts == [] and sim.client.get("/api/robots/booster_t2/motions/log").json() == [] | Assertion | Checks sim.backend.starts == [] and sim.client.get('/api/robots/booster_t2/motions/log').json() == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | def test_catalog_offers_simulate_only_where_the_port_allows_it(sim): | Function definition | Binds test_catalog_offers_simulate_only_where_the_port_allows_it with arguments sim . | Defines the callable during module or class initialization; body runs on invocation. | test_catalog_offers_simulate_only_where_the_port_allows_it |
| 109 | actions_by_id = {a["id"]: a for a in sim.client.get("/api/robots/booster_t2/motions/catalog").json()["actions"]} | Assignment / annotation | Updates actions_by_id from {a['id']: a for a in sim.client.get('/api/robots/booster_t2/motions/catalog').json()['actions']}. | Evaluated in test_catalog_offers_simulate_only_where_the_port_allows_it; state changes may affect later calls. | actions_by_id |
| 110 | assert actions_by_id["wave_hand"]["modes"] == ["dry_run", "simulate"] | Assertion | Checks actions_by_id['wave_hand']['modes'] == ['dry_run', 'simulate']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 111 | assert actions_by_id["mode_damping"]["modes"] == ["dry_run"] and "Protected" in actions_by_id["mode_damping"]["mode_detail"] | Assertion | Checks actions_by_id['mode_damping']['modes'] == ['dry_run'] and 'Protected' in actions_by_id['mode_damping']['mode_detail']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 112 | assert actions_by_id["gripper_open_left"]["modes"] == ["dry_run", "simulate"] | Assertion | Checks actions_by_id['gripper_open_left']['modes'] == ['dry_run', 'simulate']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 113 | assert actions_by_id["dance"]["modes"] == ["dry_run"] and actions_by_id["dance"]["mode_detail"] is None | Assertion | Checks actions_by_id['dance']['modes'] == ['dry_run'] and actions_by_id['dance']['mode_detail'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 114 | assert all("physical" not in a["modes"] for a in actions_by_id.values()) | Assertion | Checks all(('physical' not in a['modes'] for a in actions_by_id.values())). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | def test_validation_and_policy_refusals_never_reach_the_backend(sim): | Function definition | Binds test_validation_and_policy_refusals_never_reach_the_backend with arguments sim . | Defines the callable during module or class initialization; body runs on invocation. | test_validation_and_policy_refusals_never_reach_the_backend |
| 118 | rejected = sim.post("dance").json()  # not supported on T2: validation rejects it, as for a dry run | Assignment / annotation | Updates rejected from sim.post('dance').json(). | Evaluated in test_validation_and_policy_refusals_never_reach_the_backend; state changes may affect later calls. | rejected |
| 119 | assert rejected["state"] == "REJECTED" and rejected["backend"] == "validation" | Assertion | Checks rejected['state'] == 'REJECTED' and rejected['backend'] == 'validation'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 120 | assert _error(sim.post("mode_damping"), "COMMAND_DISABLED")["details"]["reason"] == "protected" | Assertion | Checks _error(sim.post('mode_damping'), 'COMMAND_DISABLED')['details']['reason'] == 'protected'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 121 | assert sim.backend.starts == [] | Assertion | Checks sim.backend.starts == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | # ---- outcomes ------------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | @pytest.mark.parametrize("scenario,after,state,accepted", [ | Function or method call | Applies pytest.mark.parametrize to 'scenario,after,state,accepted', [('fail', WAVE.simulated_duration_s + 0.1, 'FAILED', True), ('hang', WAVE.timeout_s + 0.1, 'TIMED_OUT', True), …. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 128 | ("fail", WAVE.simulated_duration_s + 0.1, "FAILED", True), | Statement / continuation | Contributes ("fail", WAVE.simulated_duration_s + 0.1, "FAILED", True), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | ("hang", WAVE.timeout_s + 0.1, "TIMED_OUT", True), | Statement / continuation | Contributes ("hang", WAVE.timeout_s + 0.1, "TIMED_OUT", True), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | ("reject", 0.0, "REJECTED", False), | Statement / continuation | Contributes ("reject", 0.0, "REJECTED", False), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | ("no_response", 0.0, "UNCONFIRMED", True), | Statement / continuation | Contributes ("no_response", 0.0, "UNCONFIRMED", True), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | ("contact_lost", WAVE.simulated_duration_s, "UNCONFIRMED", True), | Statement / continuation | Contributes ("contact_lost", WAVE.simulated_duration_s, "UNCONFIRMED", True), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | def test_failures_end_truthfully_and_never_as_completed(scenario, after, state, accepted): | Function definition | Binds test_failures_end_truthfully_and_never_as_completed with arguments scenario, after, state, accepted . | Defines the callable during module or class initialization; body runs on invocation. | test_failures_end_truthfully_and_never_as_completed |
| 135 | with Sim(scenario) as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 136 | s.post(request_id="r") | Function or method call | Applies s.post to the configured arguments. | Runs when test_failures_end_truthfully_and_never_as_completed reaches the expression. | s.post |
| 137 | s.clock.advance(after) | Function or method call | Applies s.clock.advance to after. | Runs when test_failures_end_truthfully_and_never_as_completed reaches the expression. | s.clock.advance |
| 138 | last = s.status()["last"] | Assignment / annotation | Updates last from s.status()['last']. | Evaluated in test_failures_end_truthfully_and_never_as_completed; state changes may affect later calls. | last |
| 139 | assert last["state"] == state and last["accepted"] is accepted and last["finished_at"] is not None | Assertion | Checks last['state'] == state and last['accepted'] is accepted and (last['finished_at'] is not None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 140 | assert "COMPLETED" not in [e["state"] for e in last["events"]] | Assertion | Checks 'COMPLETED' not in [e['state'] for e in last['events']]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | def test_an_unavailable_simulation_is_a_retryable_503_with_nothing_recorded(): | Function definition | Binds test_an_unavailable_simulation_is_a_retryable_503_with_nothing_recorded with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_an_unavailable_simulation_is_a_retryable_503_with_nothing_recorded |
| 144 | with Sim("unavailable") as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 145 | assert _error(s.post(), "RUNTIME_UNAVAILABLE")["details"]["reason"] == "action_interface_unavailable" | Assertion | Checks _error(s.post(), 'RUNTIME_UNAVAILABLE')['details']['reason'] == 'action_interface_unavailable'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 146 | assert s.client.get("/api/robots/booster_t2/motions/log").json() == [] | Assertion | Checks s.client.get('/api/robots/booster_t2/motions/log').json() == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 147 | catalog = s.client.get("/api/robots/booster_t2/motions/catalog").json() | Assignment / annotation | Updates catalog from s.client.get('/api/robots/booster_t2/motions/catalog').json(). | Evaluated in test_an_unavailable_simulation_is_a_retryable_503_with_nothing_recorded; state changes may affect later calls. | catalog |
| 148 | assert catalog["execution"]["simulation"] is False | Assertion | Checks catalog['execution']['simulation'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 149 | assert {a["id"]: a["modes"] for a in catalog["actions"]}["wave_hand"] == ["dry_run"] | Assertion | Checks {a['id']: a['modes'] for a in catalog['actions']}['wave_hand'] == ['dry_run']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | # ---- concurrency and identity ----------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | def test_one_motion_at_a_time_is_a_conflict(sim): | Function definition | Binds test_one_motion_at_a_time_is_a_conflict with arguments sim . | Defines the callable during module or class initialization; body runs on invocation. | test_one_motion_at_a_time_is_a_conflict |
| 156 | sim.post("dance_charleston", request_id="a") | Function or method call | Applies sim.post to 'dance_charleston'. | Runs when test_one_motion_at_a_time_is_a_conflict reaches the expression. | sim.post |
| 157 | detail = _error(sim.post(request_id="b"), "MOTION_CONFLICT") | Assignment / annotation | Updates detail from _error(sim.post(request_id='b'), 'MOTION_CONFLICT'). | Evaluated in test_one_motion_at_a_time_is_a_conflict; state changes may affect later calls. | detail |
| 158 | assert detail["details"] == {"reason": "busy", "active_request_id": "a"} | Assertion | Checks detail['details'] == {'reason': 'busy', 'active_request_id': 'a'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 159 | assert sim.post(mode="dry_run").json()["state"] == "VALIDATED"  # validation is not blocked | Assertion | Checks sim.post(mode='dry_run').json()['state'] == 'VALIDATED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 160 | assert len(sim.backend.starts) == 1 | Assertion | Checks len(sim.backend.starts) == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | def test_a_repeated_request_id_returns_the_same_request(sim): | Function definition | Binds test_a_repeated_request_id_returns_the_same_request with arguments sim . | Defines the callable during module or class initialization; body runs on invocation. | test_a_repeated_request_id_returns_the_same_request |
| 164 | first = sim.post(request_id="dup").json() | Assignment / annotation | Updates first from sim.post(request_id='dup').json(). | Evaluated in test_a_repeated_request_id_returns_the_same_request; state changes may affect later calls. | first |
| 165 | again = sim.post(request_id="dup").json() | Assignment / annotation | Updates again from sim.post(request_id='dup').json(). | Evaluated in test_a_repeated_request_id_returns_the_same_request; state changes may affect later calls. | again |
| 166 | assert again["seq"] == first["seq"] and sim.backend.starts == [("dup", "wave_hand")] | Assertion | Checks again['seq'] == first['seq'] and sim.backend.starts == [('dup', 'wave_hand')]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 167 | sim.clock.advance(WAVE.simulated_duration_s + 0.1) | Function or method call | Applies sim.clock.advance to WAVE.simulated_duration_s + 0.1. | Runs when test_a_repeated_request_id_returns_the_same_request reaches the expression. | sim.clock.advance |
| 168 | assert sim.post(request_id="dup").json()["state"] == "COMPLETED"  # retried after completion: no new run | Assertion | Checks sim.post(request_id='dup').json()['state'] == 'COMPLETED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 169 | assert len(sim.client.get("/api/robots/booster_t2/motions/log").json()) == 1 | Assertion | Checks len(sim.client.get('/api/robots/booster_t2/motions/log').json()) == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 170 | detail = _error(sim.post("handshake", request_id="dup"), "REQUEST_ID_CONFLICT") | Assignment / annotation | Updates detail from _error(sim.post('handshake', request_id='dup'), 'REQUEST_ID_CONFLICT'). | Evaluated in test_a_repeated_request_id_returns_the_same_request; state changes may affect later calls. | detail |
| 171 | assert detail["details"]["action_id"] == "wave_hand" | Assertion | Checks detail['details']['action_id'] == 'wave_hand'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 172 | _error(sim.post(mode="dry_run", request_id="dup"), "REQUEST_ID_CONFLICT") | Function or method call | Applies _error to sim.post(mode='dry_run', request_id='dup'), 'REQUEST_ID_CONFLICT'. | Runs when test_a_repeated_request_id_returns_the_same_request reaches the expression. | _error |
| 173 | assert sim.backend.starts == [("dup", "wave_hand")] | Assertion | Checks sim.backend.starts == [('dup', 'wave_hand')]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | # ---- guards and robots ------------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | def test_simulation_runs_while_connecting_but_teleop_movement_does_not(sim): | Function definition | Binds test_simulation_runs_while_connecting_but_teleop_movement_does_not with arguments sim . | Defines the callable during module or class initialization; body runs on invocation. | test_simulation_runs_while_connecting_but_teleop_movement_does_not |
| 180 | """Stage 21: simulation is software-only; a robot link that is still connecting refuses movement only.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 181 | sim.feed.link = Link(state=LinkState.UNKNOWN, detail="Discovering ROS graph") | Assignment / annotation | Updates sim.feed.link from Link(state=LinkState.UNKNOWN, detail='Discovering ROS graph'). | Evaluated in test_simulation_runs_while_connecting_but_teleop_movement_does_not; state changes may affect later calls. | sim.feed.link |
| 182 | assert sim.post(request_id="s1").json()["state"] == "RUNNING" | Assertion | Checks sim.post(request_id='s1').json()['state'] == 'RUNNING'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 183 | detail = _error(sim.client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.1}), "RUNTIME_UNAVAILABLE") | Assignment / annotation | Updates detail from _error(sim.client.post('/api/robots/booster_t2/teleop/cmd-vel', json={'vx': 0.1}), 'RUNTIME_UNAVAILABLE'). | Evaluated in test_simulation_runs_while_connecting_but_teleop_movement_does_not; state changes may affect later calls. | detail |
| 184 | assert detail["details"] == {"reason": "connecting", "connection_state": "CONNECTING"} | Assertion | Checks detail['details'] == {'reason': 'connecting', 'connection_state': 'CONNECTING'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 185 | assert sim.backend.starts == [("s1", "wave_hand")] and sim.feed.published == [] | Assertion | Checks sim.backend.starts == [('s1', 'wave_hand')] and sim.feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | def test_a_robot_switch_moves_no_motion_and_sends_nothing(): | Function definition | Binds test_a_robot_switch_moves_no_motion_and_sends_nothing with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_robot_switch_moves_no_motion_and_sends_nothing |
| 189 | with Sim(unitree_selectable=True) as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 190 | s.post("dance_charleston", request_id="a-1") | Function or method call | Applies s.post to 'dance_charleston'. | Runs when test_a_robot_switch_moves_no_motion_and_sends_nothing reaches the expression. | s.post |
| 191 | assert s.client.post("/api/robots/active/unitree_r1").status_code == 200 | Assertion | Checks s.client.post('/api/robots/active/unitree_r1').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 192 | # Booster still owns its running action; the new robot never shows it. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 193 | assert s.status()["active"]["request_id"] == "a-1" | Assertion | Checks s.status()['active']['request_id'] == 'a-1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 194 | _error(s.client.get("/api/robots/unitree_r1/motions/status"), "CAPABILITY_UNAVAILABLE") | Function or method call | Applies _error to s.client.get('/api/robots/unitree_r1/motions/status'), 'CAPABILITY_UNAVAILABLE'. | Runs when test_a_robot_switch_moves_no_motion_and_sends_nothing reaches the expression. | _error |
| 195 | # Booster requests after the switch are refused, never redirected. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 196 | _error(s.post(request_id="a-2"), "ROBOT_COMMAND_TARGET_MISMATCH") | Function or method call | Applies _error to s.post(request_id='a-2'), 'ROBOT_COMMAND_TARGET_MISMATCH'. | Runs when test_a_robot_switch_moves_no_motion_and_sends_nothing reaches the expression. | _error |
| 197 | _error(s.post(robot="unitree_r1"), "CAPABILITY_UNAVAILABLE") | Function or method call | Applies _error to s.post(robot='unitree_r1'), 'CAPABILITY_UNAVAILABLE'. | Runs when test_a_robot_switch_moves_no_motion_and_sends_nothing reaches the expression. | _error |
| 198 | # No implicit stop or cancel: the action finishes on its own robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 199 | s.clock.advance(actions.APPROVED["dance_charleston"].simulated_duration_s + 0.1) | Function or method call | Applies s.clock.advance to actions.APPROVED['dance_charleston'].simulated_duration_s + 0.1. | Runs when test_a_robot_switch_moves_no_motion_and_sends_nothing reaches the expression. | s.clock.advance |
| 200 | assert s.status()["last"]["state"] == "COMPLETED" | Assertion | Checks s.status()['last']['state'] == 'COMPLETED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 201 | assert s.backend.starts == [("a-1", "dance_charleston")] and s.feed.published == [] | Assertion | Checks s.backend.starts == [('a-1', 'dance_charleston')] and s.feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | def test_unitree_is_not_affected(sim): | Function definition | Binds test_unitree_is_not_affected with arguments sim . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_is_not_affected |
| 205 | for mode in ("dry_run", "simulate", "physical"): | Iteration | Binds mode for members of ('dry_run', 'simulate', 'physical'). | Repeats the enclosed operations in test_unitree_is_not_affected. | Loop body |
| 206 | _error(sim.post("stance", robot="unitree_r1", mode=mode), "ROBOT_COMMAND_TARGET_MISMATCH")  # not active | Function or method call | Applies _error to sim.post('stance', robot='unitree_r1', mode=mode), 'ROBOT_COMMAND_TARGET_MISMATCH'. | Runs when test_unitree_is_not_affected reaches the expression. | _error |
| 207 | assert sim.backend.starts == [] and sim.client.get("/api/robots/unitree_r1/motions/log").json() == [] | Assertion | Checks sim.backend.starts == [] and sim.client.get('/api/robots/unitree_r1/motions/log').json() == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-1eac67a6508c79"></a>

#### 10.399 Booster_T2/dashboard/backend/tests/test_booster_sdk_motion_wiring.py

- Package and format — · python · test/development. 52 lines.
- Role Exercise every supported catalog action through HTTP with a recording SDK hop..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_catalog.py](part_038.md#f-4983490160a7bd), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/python/booster_t2_actions/catalog.py](part_076.md#f-a59af477ce8769), [Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/catalog.py](part_013.md#f-0e1886ac927b62).
- Referenced by No incoming static filename match.
- Definitions SdkFeed L11, test_supported_button_reaches_sdk L21, test_robot_errors_are_not_reported_as_success L46, __init__ L12, motion_rpc L16.

**Original source with line numbers**

```python
    1  """Exercise every supported catalog action through HTTP with a recording SDK hop."""
    2  import json
    3  import pytest
    4  from fastapi.testclient import TestClient
    5  from app.config.settings import Settings
    6  from app.main import create_app
    7  from app.robots.booster_t2.motion_catalog import MOTION_CATALOG, T2Support
    8  from tests.conftest import FakeRosFeed, LOCAL
    9  from booster_t2_actions.catalog import APPROVED
   10  
   11  class SdkFeed(FakeRosFeed):
   12      def __init__(self, rc=0):
   13          super().__init__()
   14          self.calls = []
   15          self.rc = rc
   16      def motion_rpc(self, api_id, body, timeout):
   17          self.calls.append((api_id, json.loads(body) if body else {}))
   18          return self.rc, ""
   19  
   20  @pytest.mark.parametrize('action', [a for a in MOTION_CATALOG if a.support == T2Support.SUPPORTED], ids=lambda a: a.id)
   21  def test_supported_button_reaches_sdk(action):
   22      feed = SdkFeed().robot_live()
   23      app = create_app(Settings(mock_mode=False), feed=feed, run_background=False)
   24      with TestClient(app, **LOCAL) as client:
   25          catalog = client.get('/api/robots/booster_t2/motions/catalog').json()
   26          item = next(a for a in catalog['actions'] if a['id'] == action.id)
   27          assert 'physical' in item['modes']
   28          body = {'mode': 'physical', 'request_id': 'sdk-test'}
   29          if action.param:
   30              body['closure'] = 0.5
   31          url = f'/api/robots/booster_t2/motions/{action.id}/request'
   32          response = client.post(url, json=body)
   33          assert response.status_code == 200, response.text
   34          assert response.json()['state'] == 'ACKNOWLEDGED'
   35          assert response.json()['physical'] is True
   36          assert response.json()['execution_mode'] == 'PHYSICAL'
   37          assert feed.calls[0][0] == APPROVED[action.id].api_id
   38          if action.param:
   39              assert all(f['angle'] == 675 for f in feed.calls[0][1]['finger_params'])
   40          else:
   41              assert feed.calls[0][1] == dict(APPROVED[action.id].body)
   42          assert client.post(url, json=body).json() == response.json()
   43          assert len(feed.calls) == 1
   44  
   45  @pytest.mark.parametrize('rc,state', [(100,'UNCONFIRMED'), (501,'REJECTED'), (500,'FAILED')])
   46  def test_robot_errors_are_not_reported_as_success(rc, state):
   47      feed = SdkFeed(rc).robot_live()
   48      with TestClient(create_app(Settings(mock_mode=False), feed=feed, run_background=False), **LOCAL) as client:
   49          r = client.post('/api/robots/booster_t2/motions/wave_hand/request', json={'mode':'physical'})
   50          assert r.status_code == 200, r.text
   51          assert r.json()['state'] == state
   52          assert len(feed.calls) == 1
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Exercise every supported catalog action through HTTP with a recording SDK hop.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 3 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from app.robots.booster_t2.motion_catalog import MOTION_CATALOG, T2Support | Python import | from app.robots.booster_t2.motion_catalog import MOTION_CATALOG, T2Support | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from tests.conftest import FakeRosFeed, LOCAL | Python import | from tests.conftest import FakeRosFeed, LOCAL | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from booster_t2_actions.catalog import APPROVED | Python import | from booster_t2_actions.catalog import APPROVED | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | class SdkFeed(FakeRosFeed): | Class definition | Binds SdkFeed with bases FakeRosFeed. | Class body is evaluated when the definition is reached. | SdkFeed |
| 12 | def __init__(self, rc=0): | Function definition | Binds __init__ with arguments self, rc=0 . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 13 | super().__init__() | Function or method call | Applies super().__init__ to the configured arguments. | Runs when SdkFeed.__init__ reaches the expression. | super().__init__ |
| 14 | self.calls = [] | Assignment / annotation | Updates self.calls from []. | Evaluated in SdkFeed.__init__; state changes may affect later calls. | self.calls |
| 15 | self.rc = rc | Assignment / annotation | Updates self.rc from rc. | Evaluated in SdkFeed.__init__; state changes may affect later calls. | self.rc |
| 16 | def motion_rpc(self, api_id, body, timeout): | Function definition | Binds motion_rpc with arguments self, api_id, body, timeout . | Defines the callable during module or class initialization; body runs on invocation. | motion_rpc |
| 17 | self.calls.append((api_id, json.loads(body) if body else {})) | Function or method call | Applies self.calls.append to (api_id, json.loads(body) if body else {}). | Runs when SdkFeed.motion_rpc reaches the expression. | self.calls.append |
| 18 | return self.rc, "" | Return | Exits with (self.rc, ''). | Control and any result return to the caller. | Caller |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | @pytest.mark.parametrize('action', [a for a in MOTION_CATALOG if a.support == T2Support.SUPPORTED], ids=lambda a: a.id) | Function or method call | Applies pytest.mark.parametrize to 'action', [a for a in MOTION_CATALOG if a.support == T2Support.SUPPORTED]. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 21 | def test_supported_button_reaches_sdk(action): | Function definition | Binds test_supported_button_reaches_sdk with arguments action . | Defines the callable during module or class initialization; body runs on invocation. | test_supported_button_reaches_sdk |
| 22 | feed = SdkFeed().robot_live() | Assignment / annotation | Updates feed from SdkFeed().robot_live(). | Evaluated in test_supported_button_reaches_sdk; state changes may affect later calls. | feed |
| 23 | app = create_app(Settings(mock_mode=False), feed=feed, run_background=False) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=False), feed=feed, run_background=False). | Evaluated in test_supported_button_reaches_sdk; state changes may affect later calls. | app |
| 24 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 25 | catalog = client.get('/api/robots/booster_t2/motions/catalog').json() | Assignment / annotation | Updates catalog from client.get('/api/robots/booster_t2/motions/catalog').json(). | Evaluated in test_supported_button_reaches_sdk; state changes may affect later calls. | catalog |
| 26 | item = next(a for a in catalog['actions'] if a['id'] == action.id) | Assignment / annotation | Updates item from next((a for a in catalog['actions'] if a['id'] == action.id)). | Evaluated in test_supported_button_reaches_sdk; state changes may affect later calls. | item |
| 27 | assert 'physical' in item['modes'] | Assertion | Checks 'physical' in item['modes']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 28 | body = {'mode': 'physical', 'request_id': 'sdk-test'} | Assignment / annotation | Updates body from {'mode': 'physical', 'request_id': 'sdk-test'}. | Evaluated in test_supported_button_reaches_sdk; state changes may affect later calls. | body |
| 29 | if action.param: | Conditional | Checks action.param. | Only the matching branch executes in test_supported_button_reaches_sdk. | Branch body |
| 30 | body['closure'] = 0.5 | Assignment / annotation | Updates body['closure'] from 0.5. | Evaluated in test_supported_button_reaches_sdk; state changes may affect later calls. | body['closure'] |
| 31 | url = f'/api/robots/booster_t2/motions/{action.id}/request' | Assignment / annotation | Updates url from f'/api/robots/booster_t2/motions/{action.id}/request'. | Evaluated in test_supported_button_reaches_sdk; state changes may affect later calls. | url |
| 32 | response = client.post(url, json=body) | Assignment / annotation | Updates response from client.post(url, json=body). | Evaluated in test_supported_button_reaches_sdk; state changes may affect later calls. | response |
| 33 | assert response.status_code == 200, response.text | Assertion | Checks response.status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 34 | assert response.json()['state'] == 'ACKNOWLEDGED' | Assertion | Checks response.json()['state'] == 'ACKNOWLEDGED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 35 | assert response.json()['physical'] is True | Assertion | Checks response.json()['physical'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 36 | assert response.json()['execution_mode'] == 'PHYSICAL' | Assertion | Checks response.json()['execution_mode'] == 'PHYSICAL'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 37 | assert feed.calls[0][0] == APPROVED[action.id].api_id | Assertion | Checks feed.calls[0][0] == APPROVED[action.id].api_id. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 38 | if action.param: | Conditional | Checks action.param. | Only the matching branch executes in test_supported_button_reaches_sdk. | Branch body |
| 39 | assert all(f['angle'] == 675 for f in feed.calls[0][1]['finger_params']) | Assertion | Checks all((f['angle'] == 675 for f in feed.calls[0][1]['finger_params'])). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 40 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in test_supported_button_reaches_sdk; effects depend on adjacent lines. | Enclosing construct |
| 41 | assert feed.calls[0][1] == dict(APPROVED[action.id].body) | Assertion | Checks feed.calls[0][1] == dict(APPROVED[action.id].body). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 42 | assert client.post(url, json=body).json() == response.json() | Assertion | Checks client.post(url, json=body).json() == response.json(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 43 | assert len(feed.calls) == 1 | Assertion | Checks len(feed.calls) == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | @pytest.mark.parametrize('rc,state', [(100,'UNCONFIRMED'), (501,'REJECTED'), (500,'FAILED')]) | Function or method call | Applies pytest.mark.parametrize to 'rc,state', [(100, 'UNCONFIRMED'), (501, 'REJECTED'), (500, 'FAILED')]. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 46 | def test_robot_errors_are_not_reported_as_success(rc, state): | Function definition | Binds test_robot_errors_are_not_reported_as_success with arguments rc, state . | Defines the callable during module or class initialization; body runs on invocation. | test_robot_errors_are_not_reported_as_success |
| 47 | feed = SdkFeed(rc).robot_live() | Assignment / annotation | Updates feed from SdkFeed(rc).robot_live(). | Evaluated in test_robot_errors_are_not_reported_as_success; state changes may affect later calls. | feed |
| 48 | with TestClient(create_app(Settings(mock_mode=False), feed=feed, run_background=False), **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 49 | r = client.post('/api/robots/booster_t2/motions/wave_hand/request', json={'mode':'physical'}) | Assignment / annotation | Updates r from client.post('/api/robots/booster_t2/motions/wave_hand/request', json={'mode': 'physical'}). | Evaluated in test_robot_errors_are_not_reported_as_success; state changes may affect later calls. | r |
| 50 | assert r.status_code == 200, r.text | Assertion | Checks r.status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 51 | assert r.json()['state'] == state | Assertion | Checks r.json()['state'] == state. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 52 | assert len(feed.calls) == 1 | Assertion | Checks len(feed.calls) == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-bc3212385b0926"></a>

#### 10.400 Booster_T2/dashboard/backend/tests/test_cameras.py

- Package and format — · python · test/development. 224 lines.
- Role Teleop camera streams: the store, the message relay and the robot-scoped routes..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/cameras.py](part_036.md#f-a7e417b2c9e6ca), [Booster_T2/dashboard/backend/app/robots/booster_t2/cameras.py](part_038.md#f-abac149eb6bc3d).
- Referenced by No incoming static filename match.
- Definitions store L36, by_key L40, jpeg L44, png L51, depth_msg L56, test_topics_are_grouped_into_cameras_by_path L64, test_compressed_is_preferred_and_only_restricts L73, test_other_names_still_classify L81, test_streams_are_ordered_head_then_waist_colour_first L88, test_nothing_discovered_yet_is_explained L93, test_a_stream_is_added_once L99, test_streams_wait_until_the_robot_sends_frames L108, test_live_then_stale L120, test_raw_streams_have_no_mjpeg_url L134, test_a_broken_stream_reports_why L142, test_raw_images_are_rate_limited_but_every_message_counts L150, test_jpeg_is_relayed_unchanged_with_its_size L161, test_png_is_relayed_unchanged_with_its_size L168, test_unknown_compressed_format_is_an_error L173, test_raw_image_keeps_its_layout L178, test_raw_image_errors L184, test_mock_mode_shows_no_camera_images L196, test_ros_mode_serves_the_latest_frames L203.

**Original source with line numbers**

```python
    1  """Teleop camera streams: the store, the message relay and the robot-scoped routes."""
    2  
    3  from __future__ import annotations
    4  
    5  import struct
    6  import zlib
    7  from types import SimpleNamespace
    8  
    9  import pytest
   10  
   11  from app.models.cameras import CameraFrameMedia, CameraList, CameraStreamState
   12  from app.robots.booster_t2.cameras import (
   13      COMPRESSED_TYPE,
   14      IMAGE_TYPE,
   15      MAX_RAW_HZ,
   16      STALE_MS,
   17      CameraStore,
   18      classify_topic,
   19      compressed_frame,
   20      discover_cameras,
   21      raw_frame,
   22  )
   23  
   24  PREFIX = "/api/robots/booster_t2/cameras"
   25  
   26  # The fake T2's image topics (Fake_booster_t2 config/simulator.yaml), as ROS 2 lists them.
   27  GRAPH = [
   28      ("/camera/head/color/image_raw/compressed", [COMPRESSED_TYPE]),
   29      ("/camera/head/aligned_depth_to_color/image_raw", [IMAGE_TYPE]),
   30      ("/camera/waist/color/image_raw/compressed", [COMPRESSED_TYPE]),
   31      ("/camera/waist/aligned_depth_to_color/image_raw", [IMAGE_TYPE]),
   32      ("/low_state", ["booster_interface/msg/LowState"]),
   33  ]
   34  
   35  
   36  def store() -> CameraStore:
   37      return CameraStore(discover_cameras(GRAPH))
   38  
   39  
   40  def by_key(snap: CameraList) -> dict:
   41      return {c.key: c for c in snap.cameras}
   42  
   43  
   44  def jpeg(width: int, height: int) -> bytes:
   45      """A minimal JPEG header: SOI, an APP0 segment, then SOF0 with the size (enough for the size parser)."""
   46      app0 = b"\xff\xe0" + struct.pack(">H", 16) + b"JFIF\x00" + b"\x01\x01\x00\x00\x01\x00\x01\x00\x00"
   47      sof0 = b"\xff\xc0" + struct.pack(">HBHHB", 11, 8, height, width, 1) + b"\x01\x11\x00"
   48      return b"\xff\xd8" + app0 + sof0 + b"\xff\xd9"
   49  
   50  
   51  def png(width: int, height: int) -> bytes:
   52      ihdr = struct.pack(">IIBBBBB", width, height, 8, 0, 0, 0, 0)
   53      return b"\x89PNG\r\n\x1a\n" + struct.pack(">I", 13) + b"IHDR" + ihdr + struct.pack(">I", zlib.crc32(b"IHDR" + ihdr))
   54  
   55  
   56  def depth_msg(width: int = 4, height: int = 2, step: int | None = None):  # type: ignore[no-untyped-def]
   57      step = step if step is not None else width * 2
   58      return SimpleNamespace(width=width, height=height, encoding="16UC1", is_bigendian=0, step=step, data=bytes(step * height))
   59  
   60  
   61  # ---- discovery -----------------------------------------------------------------------------------
   62  
   63  
   64  def test_topics_are_grouped_into_cameras_by_path():
   65      specs = {s.key: s for s in discover_cameras(GRAPH)}
   66      assert set(specs) == {"head_color", "head_depth", "waist_color", "waist_depth"}
   67      assert specs["waist_depth"].topic == "/camera/waist/aligned_depth_to_color/image_raw"
   68      assert (specs["waist_depth"].kind, specs["waist_depth"].position, specs["waist_depth"].camera_label) == ("depth", "waist", "Waist camera")
   69      assert specs["head_color"].compressed and not specs["head_depth"].compressed
   70      assert specs["head_color"].label == "Head camera (color)"
   71  
   72  
   73  def test_compressed_is_preferred_and_only_restricts():
   74      graph = [("/camera/head/color/image_raw", [IMAGE_TYPE]), ("/camera/head/color/image_raw/compressed", [COMPRESSED_TYPE])]
   75      (spec,) = discover_cameras(graph)
   76      assert spec.topic.endswith("/compressed")
   77      only = {"/camera/head/color/image_raw"}
   78      assert [s.topic for s in discover_cameras(graph, only)] == ["/camera/head/color/image_raw"]
   79  
   80  
   81  def test_other_names_still_classify():
   82      spec = classify_topic("/front_cam/image_raw", IMAGE_TYPE)
   83      assert (spec.camera, spec.kind, spec.position, spec.label) == ("front_cam", "color", "other", "Front cam camera (color)")
   84      assert classify_topic("/camera/waist/depth/image_rect_raw", IMAGE_TYPE).key == "waist_depth"
   85      assert classify_topic("/low_state", "booster_interface/msg/LowState") is None
   86  
   87  
   88  def test_streams_are_ordered_head_then_waist_colour_first():
   89      snap = store().snapshot("booster_t2", PREFIX)
   90      assert [c.key for c in snap.cameras] == ["head_color", "head_depth", "waist_color", "waist_depth"]
   91  
   92  
   93  def test_nothing_discovered_yet_is_explained():
   94      snap = CameraStore().snapshot("booster_t2", PREFIX)
   95      assert snap.available and snap.cameras == []
   96      assert "No camera image topic" in snap.detail
   97  
   98  
   99  def test_a_stream_is_added_once():
  100      s = CameraStore()
  101      (spec,) = discover_cameras(GRAPH[:1])
  102      assert s.add(spec) and not s.add(spec)
  103  
  104  
  105  # ---- store -------------------------------------------------------------------------------------
  106  
  107  
  108  def test_streams_wait_until_the_robot_sends_frames():
  109      s = store()
  110      s.set_publishers("head_color", 0)
  111      cams = by_key(s.snapshot("booster_t2", PREFIX, now=10.0))
  112      assert set(cams) == {"head_color", "head_depth", "waist_color", "waist_depth"}
  113      assert cams["head_color"].state == CameraStreamState.WAITING
  114      assert "No publisher on /camera/head/color/image_raw/compressed" in cams["head_color"].detail
  115      assert cams["head_depth"].state == CameraStreamState.WAITING
  116      assert cams["head_color"].media is None and cams["head_color"].stream_url is None
  117      assert s.frame("head_color") is None
  118  
  119  
  120  def test_live_then_stale():
  121      s = store()
  122      s.arrival("head_color", now=1.0)
  123      s.put("head_color", compressed_frame(SimpleNamespace(format="jpeg", data=jpeg(640, 480))), now=1.0)
  124      cam = by_key(s.snapshot("booster_t2", PREFIX, now=1.1))["head_color"]
  125      assert cam.state == CameraStreamState.LIVE
  126      assert (cam.width, cam.height, cam.fps, cam.media) == (640, 480, 1.0, CameraFrameMedia.COMPRESSED)
  127      assert cam.stream_url == f"{PREFIX}/head_color/stream.mjpg"
  128      assert s.frame("head_color").seq == 1
  129      cam = by_key(s.snapshot("booster_t2", PREFIX, now=1.0 + STALE_MS / 1000 + 0.5))["head_color"]
  130      assert cam.state == CameraStreamState.STALE
  131      assert cam.fps == 0.0
  132  
  133  
  134  def test_raw_streams_have_no_mjpeg_url():
  135      s = store()
  136      s.put("head_depth", raw_frame(depth_msg()))
  137      cam = by_key(s.snapshot("booster_t2", PREFIX))["head_depth"]
  138      assert cam.media == CameraFrameMedia.RAW and cam.stream_url is None
  139      assert cam.frame_url == f"{PREFIX}/head_depth/frame"
  140  
  141  
  142  def test_a_broken_stream_reports_why():
  143      s = store()
  144      s.fail("head_depth", "Cannot show frames from /x: unsupported image encoding 8UC3")
  145      cam = by_key(s.snapshot("booster_t2", PREFIX))["head_depth"]
  146      assert cam.state == CameraStreamState.ERROR
  147      assert "8UC3" in cam.detail
  148  
  149  
  150  def test_raw_images_are_rate_limited_but_every_message_counts():
  151      s = store()
  152      period = 1.0 / MAX_RAW_HZ
  153      assert s.arrival("head_depth", now=5.0)
  154      assert not s.arrival("head_depth", now=5.0 + period / 2)
  155      assert s.arrival("head_depth", now=5.0 + period * 1.01)
  156  
  157  
  158  # ---- relay (no image processing) ------------------------------------------------------------------
  159  
  160  
  161  def test_jpeg_is_relayed_unchanged_with_its_size():
  162      data = jpeg(1280, 720)
  163      frame = compressed_frame(SimpleNamespace(format="jpeg", data=data))
  164      assert frame["data"] == data and frame["content_type"] == "image/jpeg"
  165      assert (frame["width"], frame["height"]) == (1280, 720)
  166  
  167  
  168  def test_png_is_relayed_unchanged_with_its_size():
  169      frame = compressed_frame(SimpleNamespace(format="png", data=png(320, 240)))
  170      assert frame["content_type"] == "image/png" and (frame["width"], frame["height"]) == (320, 240)
  171  
  172  
  173  def test_unknown_compressed_format_is_an_error():
  174      with pytest.raises(ValueError, match="JPEG or PNG"):
  175          compressed_frame(SimpleNamespace(format="h264", data=b"\x00\x00\x00\x01"))
  176  
  177  
  178  def test_raw_image_keeps_its_layout():
  179      frame = raw_frame(depth_msg(width=4, height=2, step=12))  # padded rows
  180      assert (frame["media"], frame["encoding"], frame["step"], frame["big_endian"]) == (CameraFrameMedia.RAW, "16uc1", 12, False)
  181      assert len(frame["data"]) == 24
  182  
  183  
  184  def test_raw_image_errors():
  185      with pytest.raises(ValueError, match="unsupported image encoding"):
  186          raw_frame(SimpleNamespace(width=2, height=2, encoding="8UC3", is_bigendian=0, step=6, data=bytes(12)))
  187      short = depth_msg()
  188      short.data = bytes(3)
  189      with pytest.raises(ValueError, match="too short"):
  190          raw_frame(short)
  191  
  192  
  193  # ---- routes ------------------------------------------------------------------------------------
  194  
  195  
  196  def test_mock_mode_shows_no_camera_images(mock_client):
  197      snap = CameraList.model_validate(mock_client.get(PREFIX).json())
  198      assert not snap.available and snap.cameras == []
  199      assert "Mock mode" in snap.detail
  200      assert mock_client.get(f"{PREFIX}/head_color/frame").status_code == 404
  201  
  202  
  203  def test_ros_mode_serves_the_latest_frames(ros_client, ros_feed):
  204      ros_feed.cameras = store()
  205      data = jpeg(640, 480)
  206      ros_feed.cameras.put("head_color", compressed_frame(SimpleNamespace(format="jpeg", data=data)))
  207      ros_feed.cameras.put("head_depth", raw_frame(depth_msg(width=4, height=2)))
  208      ros_feed.cameras.put("waist_depth", raw_frame(depth_msg(width=4, height=2)))
  209      snap = CameraList.model_validate(ros_client.get("/api/robots/active/cameras").json())
  210      assert snap.available and snap.robot_id == "booster_t2"
  211      assert by_key(snap)["head_color"].state == CameraStreamState.LIVE
  212      assert by_key(snap)["waist_depth"].state == CameraStreamState.LIVE
  213      assert by_key(snap)["waist_color"].state == CameraStreamState.WAITING
  214  
  215      resp = ros_client.get(f"{PREFIX}/head_color/frame")
  216      assert resp.status_code == 200 and resp.headers["content-type"] == "image/jpeg"
  217      assert resp.content == data
  218      assert resp.headers["x-robot-id"] == "booster_t2"  # identity of a binary route (test_identity_contract)
  219  
  220      raw = ros_client.get(f"{PREFIX}/head_depth/frame")
  221      assert raw.headers["content-type"] == "application/octet-stream" and len(raw.content) == 16
  222      assert (raw.headers["x-image-width"], raw.headers["x-image-height"], raw.headers["x-image-encoding"],
  223              raw.headers["x-image-step"], raw.headers["x-image-big-endian"]) == ("4", "2", "16uc1", "8", "0")
  224      assert ros_client.get(f"{PREFIX}/nope/frame").status_code == 404
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Teleop camera streams: the store, the message relay and the robot-scoped routes.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import struct | Python import | import struct | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import zlib | Python import | import zlib | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from types import SimpleNamespace | Python import | from types import SimpleNamespace | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from app.models.cameras import CameraFrameMedia, CameraList, CameraStreamState | Python import | from app.models.cameras import CameraFrameMedia, CameraList, CameraStreamState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from app.robots.booster_t2.cameras import ( | Python import | from app.robots.booster_t2.cameras import COMPRESSED_TYPE, IMAGE_TYPE, MAX_RAW_HZ, STALE_MS, CameraStore, classify_topic, compressed_frame, discover_cameras, raw_frame | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | COMPRESSED_TYPE, | Statement / continuation | Contributes COMPRESSED_TYPE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | IMAGE_TYPE, | Statement / continuation | Contributes IMAGE_TYPE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | MAX_RAW_HZ, | Statement / continuation | Contributes MAX_RAW_HZ, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | STALE_MS, | Statement / continuation | Contributes STALE_MS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | CameraStore, | Statement / continuation | Contributes CameraStore, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | classify_topic, | Statement / continuation | Contributes classify_topic, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | compressed_frame, | Statement / continuation | Contributes compressed_frame, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | discover_cameras, | Statement / continuation | Contributes discover_cameras, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | raw_frame, | Statement / continuation | Contributes raw_frame, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | PREFIX = "/api/robots/booster_t2/cameras" | Assignment / annotation | Updates PREFIX from '/api/robots/booster_t2/cameras'. | Evaluated in module / file scope; state changes may affect later calls. | PREFIX |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | # The fake T2's image topics (Fake_booster_t2 config/simulator.yaml), as ROS 2 lists them. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | GRAPH = [ | Assignment / annotation | Updates GRAPH from [('/camera/head/color/image_raw/compressed', [COMPRESSED_TYPE]), ('/camera/head/aligned_depth_to_color/image_raw', [IMAGE_TYPE]), ('/camera/waist/color/image_r…. | Evaluated in module / file scope; state changes may affect later calls. | GRAPH |
| 28 | ("/camera/head/color/image_raw/compressed", [COMPRESSED_TYPE]), | Statement / continuation | Contributes ("/camera/head/color/image_raw/compressed", [COMPRESSED_TYPE]), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | ("/camera/head/aligned_depth_to_color/image_raw", [IMAGE_TYPE]), | Statement / continuation | Contributes ("/camera/head/aligned_depth_to_color/image_raw", [IMAGE_TYPE]), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | ("/camera/waist/color/image_raw/compressed", [COMPRESSED_TYPE]), | Statement / continuation | Contributes ("/camera/waist/color/image_raw/compressed", [COMPRESSED_TYPE]), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | ("/camera/waist/aligned_depth_to_color/image_raw", [IMAGE_TYPE]), | Statement / continuation | Contributes ("/camera/waist/aligned_depth_to_color/image_raw", [IMAGE_TYPE]), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | ("/low_state", ["booster_interface/msg/LowState"]), | Statement / continuation | Contributes ("/low_state", ["booster_interface/msg/LowState"]), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | def store() -&gt; CameraStore: | Function definition | Binds store with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | store |
| 37 | return CameraStore(discover_cameras(GRAPH)) | Return | Exits with CameraStore(discover_cameras(GRAPH)). | Control and any result return to the caller. | Caller |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | def by_key(snap: CameraList) -&gt; dict: | Function definition | Binds by_key with arguments snap: CameraList . | Defines the callable during module or class initialization; body runs on invocation. | by_key |
| 41 | return {c.key: c for c in snap.cameras} | Return | Exits with {c.key: c for c in snap.cameras}. | Control and any result return to the caller. | Caller |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | def jpeg(width: int, height: int) -&gt; bytes: | Function definition | Binds jpeg with arguments width: int, height: int . | Defines the callable during module or class initialization; body runs on invocation. | jpeg |
| 45 | """A minimal JPEG header: SOI, an APP0 segment, then SOF0 with the size (enough for the size parser).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 46 | app0 = b"\\xff\\xe0" + struct.pack("&gt;H", 16) + b"JFIF\\x00" + b"\\x01\\x01\\x00\\x00\\x01\\x00\\x01\\x00\\x00" | Assignment / annotation | Updates app0 from b'\\xff\\xe0' + struct.pack('&gt;H', 16) + b'JFIF\\x00' + b'\\x01\\x01\\x00\\x00\\x01\\x00\\x01\\x00\\x00'. | Evaluated in jpeg; state changes may affect later calls. | app0 |
| 47 | sof0 = b"\\xff\\xc0" + struct.pack("&gt;HBHHB", 11, 8, height, width, 1) + b"\\x01\\x11\\x00" | Assignment / annotation | Updates sof0 from b'\\xff\\xc0' + struct.pack('&gt;HBHHB', 11, 8, height, width, 1) + b'\\x01\\x11\\x00'. | Evaluated in jpeg; state changes may affect later calls. | sof0 |
| 48 | return b"\\xff\\xd8" + app0 + sof0 + b"\\xff\\xd9" | Return | Exits with b'\\xff\\xd8' + app0 + sof0 + b'\\xff\\xd9'. | Control and any result return to the caller. | Caller |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | def png(width: int, height: int) -&gt; bytes: | Function definition | Binds png with arguments width: int, height: int . | Defines the callable during module or class initialization; body runs on invocation. | png |
| 52 | ihdr = struct.pack("&gt;IIBBBBB", width, height, 8, 0, 0, 0, 0) | Assignment / annotation | Updates ihdr from struct.pack('&gt;IIBBBBB', width, height, 8, 0, 0, 0, 0). | Evaluated in png; state changes may affect later calls. | ihdr |
| 53 | return b"\\x89PNG\\r\\n\\x1a\\n" + struct.pack("&gt;I", 13) + b"IHDR" + ihdr + struct.pack("&gt;I", zlib.crc32(b"IHDR" + ihdr)) | Return | Exits with b'\\x89PNG\\r\\n\\x1a\\n' + struct.pack('&gt;I', 13) + b'IHDR' + ihdr + struct.pack('&gt;I', zlib.crc32(b'IHDR' + ihdr)). | Control and any result return to the caller. | Caller |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | def depth_msg(width: int = 4, height: int = 2, step: int \| None = None):  # type: ignore[no-untyped-def] | Function definition | Binds depth_msg with arguments width: int=4, height: int=2, step: int \| None=None . | Defines the callable during module or class initialization; body runs on invocation. | depth_msg |
| 57 | step = step if step is not None else width * 2 | Assignment / annotation | Updates step from step if step is not None else width * 2. | Evaluated in depth_msg; state changes may affect later calls. | step |
| 58 | return SimpleNamespace(width=width, height=height, encoding="16UC1", is_bigendian=0, step=step, data=bytes(step * height)) | Return | Exits with SimpleNamespace(width=width, height=height, encoding='16UC1', is_bigendian=0, step=step, data=bytes(step * height)). | Control and any result return to the caller. | Caller |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | # ---- discovery ----------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def test_topics_are_grouped_into_cameras_by_path(): | Function definition | Binds test_topics_are_grouped_into_cameras_by_path with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_topics_are_grouped_into_cameras_by_path |
| 65 | specs = {s.key: s for s in discover_cameras(GRAPH)} | Assignment / annotation | Updates specs from {s.key: s for s in discover_cameras(GRAPH)}. | Evaluated in test_topics_are_grouped_into_cameras_by_path; state changes may affect later calls. | specs |
| 66 | assert set(specs) == {"head_color", "head_depth", "waist_color", "waist_depth"} | Assertion | Checks set(specs) == {'head_color', 'head_depth', 'waist_color', 'waist_depth'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 67 | assert specs["waist_depth"].topic == "/camera/waist/aligned_depth_to_color/image_raw" | Assertion | Checks specs['waist_depth'].topic == '/camera/waist/aligned_depth_to_color/image_raw'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 68 | assert (specs["waist_depth"].kind, specs["waist_depth"].position, specs["waist_depth"].camera_label) == ("depth", "waist", "Waist camera") | Assertion | Checks (specs['waist_depth'].kind, specs['waist_depth'].position, specs['waist_depth'].camera_label) == ('depth', 'waist', 'Waist camera'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 69 | assert specs["head_color"].compressed and not specs["head_depth"].compressed | Assertion | Checks specs['head_color'].compressed and (not specs['head_depth'].compressed). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 70 | assert specs["head_color"].label == "Head camera (color)" | Assertion | Checks specs['head_color'].label == 'Head camera (color)'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | def test_compressed_is_preferred_and_only_restricts(): | Function definition | Binds test_compressed_is_preferred_and_only_restricts with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_compressed_is_preferred_and_only_restricts |
| 74 | graph = [("/camera/head/color/image_raw", [IMAGE_TYPE]), ("/camera/head/color/image_raw/compressed", [COMPRESSED_TYPE])] | Assignment / annotation | Updates graph from [('/camera/head/color/image_raw', [IMAGE_TYPE]), ('/camera/head/color/image_raw/compressed', [COMPRESSED_TYPE])]. | Evaluated in test_compressed_is_preferred_and_only_restricts; state changes may affect later calls. | graph |
| 75 | (spec,) = discover_cameras(graph) | Assignment / annotation | Updates (spec,) from discover_cameras(graph). | Evaluated in test_compressed_is_preferred_and_only_restricts; state changes may affect later calls. | (spec,) |
| 76 | assert spec.topic.endswith("/compressed") | Assertion | Checks spec.topic.endswith('/compressed'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 77 | only = {"/camera/head/color/image_raw"} | Assignment / annotation | Updates only from {'/camera/head/color/image_raw'}. | Evaluated in test_compressed_is_preferred_and_only_restricts; state changes may affect later calls. | only |
| 78 | assert [s.topic for s in discover_cameras(graph, only)] == ["/camera/head/color/image_raw"] | Assertion | Checks [s.topic for s in discover_cameras(graph, only)] == ['/camera/head/color/image_raw']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | def test_other_names_still_classify(): | Function definition | Binds test_other_names_still_classify with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_other_names_still_classify |
| 82 | spec = classify_topic("/front_cam/image_raw", IMAGE_TYPE) | Assignment / annotation | Updates spec from classify_topic('/front_cam/image_raw', IMAGE_TYPE). | Evaluated in test_other_names_still_classify; state changes may affect later calls. | spec |
| 83 | assert (spec.camera, spec.kind, spec.position, spec.label) == ("front_cam", "color", "other", "Front cam camera (color)") | Assertion | Checks (spec.camera, spec.kind, spec.position, spec.label) == ('front_cam', 'color', 'other', 'Front cam camera (color)'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 84 | assert classify_topic("/camera/waist/depth/image_rect_raw", IMAGE_TYPE).key == "waist_depth" | Assertion | Checks classify_topic('/camera/waist/depth/image_rect_raw', IMAGE_TYPE).key == 'waist_depth'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 85 | assert classify_topic("/low_state", "booster_interface/msg/LowState") is None | Assertion | Checks classify_topic('/low_state', 'booster_interface/msg/LowState') is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | def test_streams_are_ordered_head_then_waist_colour_first(): | Function definition | Binds test_streams_are_ordered_head_then_waist_colour_first with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_streams_are_ordered_head_then_waist_colour_first |
| 89 | snap = store().snapshot("booster_t2", PREFIX) | Assignment / annotation | Updates snap from store().snapshot('booster_t2', PREFIX). | Evaluated in test_streams_are_ordered_head_then_waist_colour_first; state changes may affect later calls. | snap |
| 90 | assert [c.key for c in snap.cameras] == ["head_color", "head_depth", "waist_color", "waist_depth"] | Assertion | Checks [c.key for c in snap.cameras] == ['head_color', 'head_depth', 'waist_color', 'waist_depth']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | def test_nothing_discovered_yet_is_explained(): | Function definition | Binds test_nothing_discovered_yet_is_explained with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_nothing_discovered_yet_is_explained |
| 94 | snap = CameraStore().snapshot("booster_t2", PREFIX) | Assignment / annotation | Updates snap from CameraStore().snapshot('booster_t2', PREFIX). | Evaluated in test_nothing_discovered_yet_is_explained; state changes may affect later calls. | snap |
| 95 | assert snap.available and snap.cameras == [] | Assertion | Checks snap.available and snap.cameras == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 96 | assert "No camera image topic" in snap.detail | Assertion | Checks 'No camera image topic' in snap.detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | def test_a_stream_is_added_once(): | Function definition | Binds test_a_stream_is_added_once with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_stream_is_added_once |
| 100 | s = CameraStore() | Assignment / annotation | Updates s from CameraStore(). | Evaluated in test_a_stream_is_added_once; state changes may affect later calls. | s |
| 101 | (spec,) = discover_cameras(GRAPH[:1]) | Assignment / annotation | Updates (spec,) from discover_cameras(GRAPH[:1]). | Evaluated in test_a_stream_is_added_once; state changes may affect later calls. | (spec,) |
| 102 | assert s.add(spec) and not s.add(spec) | Assertion | Checks s.add(spec) and (not s.add(spec)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | # ---- store ------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | def test_streams_wait_until_the_robot_sends_frames(): | Function definition | Binds test_streams_wait_until_the_robot_sends_frames with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_streams_wait_until_the_robot_sends_frames |
| 109 | s = store() | Assignment / annotation | Updates s from store(). | Evaluated in test_streams_wait_until_the_robot_sends_frames; state changes may affect later calls. | s |
| 110 | s.set_publishers("head_color", 0) | Function or method call | Applies s.set_publishers to 'head_color', 0. | Runs when test_streams_wait_until_the_robot_sends_frames reaches the expression. | s.set_publishers |
| 111 | cams = by_key(s.snapshot("booster_t2", PREFIX, now=10.0)) | Assignment / annotation | Updates cams from by_key(s.snapshot('booster_t2', PREFIX, now=10.0)). | Evaluated in test_streams_wait_until_the_robot_sends_frames; state changes may affect later calls. | cams |
| 112 | assert set(cams) == {"head_color", "head_depth", "waist_color", "waist_depth"} | Assertion | Checks set(cams) == {'head_color', 'head_depth', 'waist_color', 'waist_depth'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 113 | assert cams["head_color"].state == CameraStreamState.WAITING | Assertion | Checks cams['head_color'].state == CameraStreamState.WAITING. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 114 | assert "No publisher on /camera/head/color/image_raw/compressed" in cams["head_color"].detail | Assertion | Checks 'No publisher on /camera/head/color/image_raw/compressed' in cams['head_color'].detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 115 | assert cams["head_depth"].state == CameraStreamState.WAITING | Assertion | Checks cams['head_depth'].state == CameraStreamState.WAITING. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 116 | assert cams["head_color"].media is None and cams["head_color"].stream_url is None | Assertion | Checks cams['head_color'].media is None and cams['head_color'].stream_url is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 117 | assert s.frame("head_color") is None | Assertion | Checks s.frame('head_color') is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | def test_live_then_stale(): | Function definition | Binds test_live_then_stale with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_live_then_stale |
| 121 | s = store() | Assignment / annotation | Updates s from store(). | Evaluated in test_live_then_stale; state changes may affect later calls. | s |
| 122 | s.arrival("head_color", now=1.0) | Function or method call | Applies s.arrival to 'head_color'. | Runs when test_live_then_stale reaches the expression. | s.arrival |
| 123 | s.put("head_color", compressed_frame(SimpleNamespace(format="jpeg", data=jpeg(640, 480))), now=1.0) | Function or method call | Applies s.put to 'head_color', compressed_frame(SimpleNamespace(format='jpeg', data=jpeg(640, 480))). | Runs when test_live_then_stale reaches the expression. | s.put |
| 124 | cam = by_key(s.snapshot("booster_t2", PREFIX, now=1.1))["head_color"] | Assignment / annotation | Updates cam from by_key(s.snapshot('booster_t2', PREFIX, now=1.1))['head_color']. | Evaluated in test_live_then_stale; state changes may affect later calls. | cam |
| 125 | assert cam.state == CameraStreamState.LIVE | Assertion | Checks cam.state == CameraStreamState.LIVE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 126 | assert (cam.width, cam.height, cam.fps, cam.media) == (640, 480, 1.0, CameraFrameMedia.COMPRESSED) | Assertion | Checks (cam.width, cam.height, cam.fps, cam.media) == (640, 480, 1.0, CameraFrameMedia.COMPRESSED). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 127 | assert cam.stream_url == f"{PREFIX}/head_color/stream.mjpg" | Assertion | Checks cam.stream_url == f'{PREFIX}/head_color/stream.mjpg'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 128 | assert s.frame("head_color").seq == 1 | Assertion | Checks s.frame('head_color').seq == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 129 | cam = by_key(s.snapshot("booster_t2", PREFIX, now=1.0 + STALE_MS / 1000 + 0.5))["head_color"] | Assignment / annotation | Updates cam from by_key(s.snapshot('booster_t2', PREFIX, now=1.0 + STALE_MS / 1000 + 0.5))['head_color']. | Evaluated in test_live_then_stale; state changes may affect later calls. | cam |
| 130 | assert cam.state == CameraStreamState.STALE | Assertion | Checks cam.state == CameraStreamState.STALE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 131 | assert cam.fps == 0.0 | Assertion | Checks cam.fps == 0.0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | def test_raw_streams_have_no_mjpeg_url(): | Function definition | Binds test_raw_streams_have_no_mjpeg_url with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_raw_streams_have_no_mjpeg_url |
| 135 | s = store() | Assignment / annotation | Updates s from store(). | Evaluated in test_raw_streams_have_no_mjpeg_url; state changes may affect later calls. | s |
| 136 | s.put("head_depth", raw_frame(depth_msg())) | Function or method call | Applies s.put to 'head_depth', raw_frame(depth_msg()). | Runs when test_raw_streams_have_no_mjpeg_url reaches the expression. | s.put |
| 137 | cam = by_key(s.snapshot("booster_t2", PREFIX))["head_depth"] | Assignment / annotation | Updates cam from by_key(s.snapshot('booster_t2', PREFIX))['head_depth']. | Evaluated in test_raw_streams_have_no_mjpeg_url; state changes may affect later calls. | cam |
| 138 | assert cam.media == CameraFrameMedia.RAW and cam.stream_url is None | Assertion | Checks cam.media == CameraFrameMedia.RAW and cam.stream_url is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 139 | assert cam.frame_url == f"{PREFIX}/head_depth/frame" | Assertion | Checks cam.frame_url == f'{PREFIX}/head_depth/frame'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | def test_a_broken_stream_reports_why(): | Function definition | Binds test_a_broken_stream_reports_why with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_broken_stream_reports_why |
| 143 | s = store() | Assignment / annotation | Updates s from store(). | Evaluated in test_a_broken_stream_reports_why; state changes may affect later calls. | s |
| 144 | s.fail("head_depth", "Cannot show frames from /x: unsupported image encoding 8UC3") | Function or method call | Applies s.fail to 'head_depth', 'Cannot show frames from /x: unsupported image encoding 8UC3'. | Runs when test_a_broken_stream_reports_why reaches the expression. | s.fail |
| 145 | cam = by_key(s.snapshot("booster_t2", PREFIX))["head_depth"] | Assignment / annotation | Updates cam from by_key(s.snapshot('booster_t2', PREFIX))['head_depth']. | Evaluated in test_a_broken_stream_reports_why; state changes may affect later calls. | cam |
| 146 | assert cam.state == CameraStreamState.ERROR | Assertion | Checks cam.state == CameraStreamState.ERROR. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 147 | assert "8UC3" in cam.detail | Assertion | Checks '8UC3' in cam.detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | def test_raw_images_are_rate_limited_but_every_message_counts(): | Function definition | Binds test_raw_images_are_rate_limited_but_every_message_counts with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_raw_images_are_rate_limited_but_every_message_counts |
| 151 | s = store() | Assignment / annotation | Updates s from store(). | Evaluated in test_raw_images_are_rate_limited_but_every_message_counts; state changes may affect later calls. | s |
| 152 | period = 1.0 / MAX_RAW_HZ | Assignment / annotation | Updates period from 1.0 / MAX_RAW_HZ. | Evaluated in test_raw_images_are_rate_limited_but_every_message_counts; state changes may affect later calls. | period |
| 153 | assert s.arrival("head_depth", now=5.0) | Assertion | Checks s.arrival('head_depth', now=5.0). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 154 | assert not s.arrival("head_depth", now=5.0 + period / 2) | Assertion | Checks not s.arrival('head_depth', now=5.0 + period / 2). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 155 | assert s.arrival("head_depth", now=5.0 + period * 1.01) | Assertion | Checks s.arrival('head_depth', now=5.0 + period * 1.01). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | # ---- relay (no image processing) ------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | def test_jpeg_is_relayed_unchanged_with_its_size(): | Function definition | Binds test_jpeg_is_relayed_unchanged_with_its_size with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_jpeg_is_relayed_unchanged_with_its_size |
| 162 | data = jpeg(1280, 720) | Assignment / annotation | Updates data from jpeg(1280, 720). | Evaluated in test_jpeg_is_relayed_unchanged_with_its_size; state changes may affect later calls. | data |
| 163 | frame = compressed_frame(SimpleNamespace(format="jpeg", data=data)) | Assignment / annotation | Updates frame from compressed_frame(SimpleNamespace(format='jpeg', data=data)). | Evaluated in test_jpeg_is_relayed_unchanged_with_its_size; state changes may affect later calls. | frame |
| 164 | assert frame["data"] == data and frame["content_type"] == "image/jpeg" | Assertion | Checks frame['data'] == data and frame['content_type'] == 'image/jpeg'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 165 | assert (frame["width"], frame["height"]) == (1280, 720) | Assertion | Checks (frame['width'], frame['height']) == (1280, 720). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | def test_png_is_relayed_unchanged_with_its_size(): | Function definition | Binds test_png_is_relayed_unchanged_with_its_size with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_png_is_relayed_unchanged_with_its_size |
| 169 | frame = compressed_frame(SimpleNamespace(format="png", data=png(320, 240))) | Assignment / annotation | Updates frame from compressed_frame(SimpleNamespace(format='png', data=png(320, 240))). | Evaluated in test_png_is_relayed_unchanged_with_its_size; state changes may affect later calls. | frame |
| 170 | assert frame["content_type"] == "image/png" and (frame["width"], frame["height"]) == (320, 240) | Assertion | Checks frame['content_type'] == 'image/png' and (frame['width'], frame['height']) == (320, 240). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | def test_unknown_compressed_format_is_an_error(): | Function definition | Binds test_unknown_compressed_format_is_an_error with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unknown_compressed_format_is_an_error |
| 174 | with pytest.raises(ValueError, match="JPEG or PNG"): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 175 | compressed_frame(SimpleNamespace(format="h264", data=b"\\x00\\x00\\x00\\x01")) | Function or method call | Applies compressed_frame to SimpleNamespace(format='h264', data=b'\\x00\\x00\\x00\\x01'). | Runs when test_unknown_compressed_format_is_an_error reaches the expression. | compressed_frame |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | def test_raw_image_keeps_its_layout(): | Function definition | Binds test_raw_image_keeps_its_layout with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_raw_image_keeps_its_layout |
| 179 | frame = raw_frame(depth_msg(width=4, height=2, step=12))  # padded rows | Assignment / annotation | Updates frame from raw_frame(depth_msg(width=4, height=2, step=12)). | Evaluated in test_raw_image_keeps_its_layout; state changes may affect later calls. | frame |
| 180 | assert (frame["media"], frame["encoding"], frame["step"], frame["big_endian"]) == (CameraFrameMedia.RAW, "16uc1", 12, False) | Assertion | Checks (frame['media'], frame['encoding'], frame['step'], frame['big_endian']) == (CameraFrameMedia.RAW, '16uc1', 12, False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 181 | assert len(frame["data"]) == 24 | Assertion | Checks len(frame['data']) == 24. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | def test_raw_image_errors(): | Function definition | Binds test_raw_image_errors with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_raw_image_errors |
| 185 | with pytest.raises(ValueError, match="unsupported image encoding"): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 186 | raw_frame(SimpleNamespace(width=2, height=2, encoding="8UC3", is_bigendian=0, step=6, data=bytes(12))) | Function or method call | Applies raw_frame to SimpleNamespace(width=2, height=2, encoding='8UC3', is_bigendian=0, step=6, data=bytes(12)). | Runs when test_raw_image_errors reaches the expression. | raw_frame |
| 187 | short = depth_msg() | Assignment / annotation | Updates short from depth_msg(). | Evaluated in test_raw_image_errors; state changes may affect later calls. | short |
| 188 | short.data = bytes(3) | Assignment / annotation | Updates short.data from bytes(3). | Evaluated in test_raw_image_errors; state changes may affect later calls. | short.data |
| 189 | with pytest.raises(ValueError, match="too short"): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 190 | raw_frame(short) | Function or method call | Applies raw_frame to short. | Runs when test_raw_image_errors reaches the expression. | raw_frame |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 | # ---- routes ------------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | def test_mock_mode_shows_no_camera_images(mock_client): | Function definition | Binds test_mock_mode_shows_no_camera_images with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_mock_mode_shows_no_camera_images |
| 197 | snap = CameraList.model_validate(mock_client.get(PREFIX).json()) | Assignment / annotation | Updates snap from CameraList.model_validate(mock_client.get(PREFIX).json()). | Evaluated in test_mock_mode_shows_no_camera_images; state changes may affect later calls. | snap |
| 198 | assert not snap.available and snap.cameras == [] | Assertion | Checks not snap.available and snap.cameras == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 199 | assert "Mock mode" in snap.detail | Assertion | Checks 'Mock mode' in snap.detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 200 | assert mock_client.get(f"{PREFIX}/head_color/frame").status_code == 404 | Assertion | Checks mock_client.get(f'{PREFIX}/head_color/frame').status_code == 404. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 | def test_ros_mode_serves_the_latest_frames(ros_client, ros_feed): | Function definition | Binds test_ros_mode_serves_the_latest_frames with arguments ros_client, ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_ros_mode_serves_the_latest_frames |
| 204 | ros_feed.cameras = store() | Assignment / annotation | Updates ros_feed.cameras from store(). | Evaluated in test_ros_mode_serves_the_latest_frames; state changes may affect later calls. | ros_feed.cameras |
| 205 | data = jpeg(640, 480) | Assignment / annotation | Updates data from jpeg(640, 480). | Evaluated in test_ros_mode_serves_the_latest_frames; state changes may affect later calls. | data |
| 206 | ros_feed.cameras.put("head_color", compressed_frame(SimpleNamespace(format="jpeg", data=data))) | Function or method call | Applies ros_feed.cameras.put to 'head_color', compressed_frame(SimpleNamespace(format='jpeg', data=data)). | Runs when test_ros_mode_serves_the_latest_frames reaches the expression. | ros_feed.cameras.put |
| 207 | ros_feed.cameras.put("head_depth", raw_frame(depth_msg(width=4, height=2))) | Function or method call | Applies ros_feed.cameras.put to 'head_depth', raw_frame(depth_msg(width=4, height=2)). | Runs when test_ros_mode_serves_the_latest_frames reaches the expression. | ros_feed.cameras.put |
| 208 | ros_feed.cameras.put("waist_depth", raw_frame(depth_msg(width=4, height=2))) | Function or method call | Applies ros_feed.cameras.put to 'waist_depth', raw_frame(depth_msg(width=4, height=2)). | Runs when test_ros_mode_serves_the_latest_frames reaches the expression. | ros_feed.cameras.put |
| 209 | snap = CameraList.model_validate(ros_client.get("/api/robots/active/cameras").json()) | Assignment / annotation | Updates snap from CameraList.model_validate(ros_client.get('/api/robots/active/cameras').json()). | Evaluated in test_ros_mode_serves_the_latest_frames; state changes may affect later calls. | snap |
| 210 | assert snap.available and snap.robot_id == "booster_t2" | Assertion | Checks snap.available and snap.robot_id == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 211 | assert by_key(snap)["head_color"].state == CameraStreamState.LIVE | Assertion | Checks by_key(snap)['head_color'].state == CameraStreamState.LIVE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 212 | assert by_key(snap)["waist_depth"].state == CameraStreamState.LIVE | Assertion | Checks by_key(snap)['waist_depth'].state == CameraStreamState.LIVE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 213 | assert by_key(snap)["waist_color"].state == CameraStreamState.WAITING | Assertion | Checks by_key(snap)['waist_color'].state == CameraStreamState.WAITING. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 | resp = ros_client.get(f"{PREFIX}/head_color/frame") | Assignment / annotation | Updates resp from ros_client.get(f'{PREFIX}/head_color/frame'). | Evaluated in test_ros_mode_serves_the_latest_frames; state changes may affect later calls. | resp |
| 216 | assert resp.status_code == 200 and resp.headers["content-type"] == "image/jpeg" | Assertion | Checks resp.status_code == 200 and resp.headers['content-type'] == 'image/jpeg'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 217 | assert resp.content == data | Assertion | Checks resp.content == data. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 218 | assert resp.headers["x-robot-id"] == "booster_t2"  # identity of a binary route (test_identity_contract) | Assertion | Checks resp.headers['x-robot-id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | raw = ros_client.get(f"{PREFIX}/head_depth/frame") | Assignment / annotation | Updates raw from ros_client.get(f'{PREFIX}/head_depth/frame'). | Evaluated in test_ros_mode_serves_the_latest_frames; state changes may affect later calls. | raw |
| 221 | assert raw.headers["content-type"] == "application/octet-stream" and len(raw.content) == 16 | Assertion | Checks raw.headers['content-type'] == 'application/octet-stream' and len(raw.content) == 16. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 222 | assert (raw.headers["x-image-width"], raw.headers["x-image-height"], raw.headers["x-image-encoding"], | Assertion | Checks (raw.headers['x-image-width'], raw.headers['x-image-height'], raw.headers['x-image-encoding'], raw.headers['x-image-step'], raw.headers['x-image-big-…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 223 | raw.headers["x-image-step"], raw.headers["x-image-big-endian"]) == ("4", "2", "16uc1", "8", "0") | Statement / continuation | Contributes raw.headers["x-image-step"], raw.headers["x-image-big-endian"]) == ("4", "2", "16uc1", "8", "0") to the surrounding expression, declaration or configuration. | Interpreted in test_ros_mode_serves_the_latest_frames; effects depend on adjacent lines. | Enclosing construct |
| 224 | assert ros_client.get(f"{PREFIX}/nope/frame").status_code == 404 | Assertion | Checks ros_client.get(f'{PREFIX}/nope/frame').status_code == 404. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-452104616232c8"></a>

#### 10.401 Booster_T2/dashboard/backend/tests/test_command_policy.py

- Package and format — · python · test/development. 365 lines.
- Role Stage 21: one command-permission policy (G49)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/runtime.py](part_037.md#f-4448b6ac67adf6), [Booster_T2/dashboard/backend/app/robots/booster_t2/status_service.py](part_039.md#f-6af06d793df7de), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](part_040.md#f-283b9e3d572616), [Booster_T2/dashboard/backend/app/services/command_policy.py](part_041.md#f-57b5b05689db41), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/test_booster_motion_simulation.py](#f-5cd0d16919a3db), [Booster_T2/dashboard/backend/tests/test_common_api.py](#f-1fb83a98629850).
- Referenced by No incoming static filename match.
- Definitions expected L45, test_every_cell_of_the_permission_matrix L66, test_g49_offline_stale_and_error_never_allow_movement L74, test_only_command_path_hops_decide_movement L81, test_motion_modes_map_to_kinds L89, _force L96, _commands L110, test_every_command_kind_for_every_runtime_and_connection_state L121, test_switching_refuses_every_kind L139, _permissions L150, _age L155, test_recovery_offline_connecting_connected_changes_permission_each_step L164, _frozen_status_clock L180, _age_at L191, test_stale_boundaries_follow_the_stage11_thresholds L200, test_recovery_connected_stale_reconnecting_connected L216, test_error_and_degraded_links_from_the_ros_hop L228, test_a_command_is_judged_only_by_its_own_robots_state L239, test_no_command_escapes_injected_failures L257, test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process L269, test_unitree_simulation_coexists_with_rclpy_in_one_process L301, test_the_runtime_snapshot_reports_one_permission_per_kind L318, test_every_command_path_goes_through_the_guard_with_an_explicit_kind L334, test_no_command_path_decides_on_connection_states_itself L345, test_the_manager_delegates_to_the_policy L361, evidence L101.

**Original source with line numbers**

```python
    1  """Stage 21: one command-permission policy (G49).
    2  
    3  * The policy matrix itself (command_policy.command_refusal), every cell.
    4  * The same matrix through HTTP for every command kind: teleop movement,
    5    teleop STOP, motion dry run, motion simulate, motion physical.
    6  * Real link transitions from the (fake) ROS feed, the STALE boundary from
    7    the Stage 11 freshness threshold, recovery sequences, cross-robot
    8    isolation, failure injection, structured reasons, and an architecture
    9    guard that no command path bypasses the policy.
   10  """
   11  
   12  from __future__ import annotations
   13  
   14  import ast
   15  import dataclasses
   16  import itertools
   17  import json
   18  import subprocess
   19  import sys
   20  import time
   21  from pathlib import Path
   22  
   23  import pytest
   24  
   25  from app.models.runtime import ConnectionHop, ConnectionState, RuntimeState
   26  from app.services.command_policy import (
   27      CONNECTION_REASONS,
   28      CommandConditions,
   29      CommandKind,
   30      CommandReason,
   31      command_kind,
   32      command_path_connection,
   33      command_refusal,
   34  )
   35  from tests.conftest import FakeRosFeed
   36  from tests.test_booster_motion_simulation import Sim
   37  from tests.test_common_api import _error
   38  
   39  K, R, C = CommandKind, RuntimeState, ConnectionState
   40  BACKEND = Path(__file__).resolve().parents[1]
   41  APP = BACKEND / "app"
   42  SWITCHING = ("booster_t2", "unitree_r1")
   43  
   44  
   45  def expected(kind: CommandKind, runtime: RuntimeState, link: ConnectionState, switching: bool):
   46      """The documented matrix (docs/stage21_runtime_command_guard.md), written out."""
   47      if switching:
   48          return CommandReason.SWITCHING
   49      if kind == K.SOFTWARE:
   50          return None
   51      if runtime == R.FAILED:
   52          return CommandReason.RUNTIME_FAILED
   53      if runtime != R.RUNNING:
   54          return CommandReason.RUNTIME_UNAVAILABLE
   55      if kind == K.STOP or link == C.CONNECTED:
   56          return None
   57      return {C.DEGRADED: CommandReason.COMMAND_PATH_DEGRADED, C.CONNECTING: CommandReason.CONNECTING,
   58              C.RECONNECTING: CommandReason.RECONNECTING, C.STALE: CommandReason.TELEMETRY_STALE,
   59              C.OFFLINE: CommandReason.ROBOT_OFFLINE, C.ERROR: CommandReason.CONNECTION_ERROR}[link]
   60  
   61  
   62  # ---- the policy ---------------------------------------------------------------------------------------
   63  
   64  
   65  @pytest.mark.parametrize("kind,runtime,link,switching", list(itertools.product(K, R, C, (False, True))))
   66  def test_every_cell_of_the_permission_matrix(kind, runtime, link, switching):
   67      refusal = command_refusal("booster_t2", "cmd", kind, CommandConditions(runtime, link, SWITCHING if switching else None))
   68      want = expected(kind, runtime, link, switching)
   69      assert (refusal.reason if refusal else None) == want
   70      if refusal is not None:
   71          assert refusal.message.startswith("cmd refused") and "Traceback" not in refusal.message
   72  
   73  
   74  def test_g49_offline_stale_and_error_never_allow_movement():
   75      for link in (C.OFFLINE, C.STALE, C.ERROR, C.CONNECTING, C.RECONNECTING, C.DEGRADED):
   76          refusal = command_refusal("booster_t2", "cmd_vel", K.MOVEMENT, CommandConditions(R.RUNNING, link))
   77          assert refusal is not None and refusal.reason == CONNECTION_REASONS[link]
   78          assert refusal.details == {"connection_state": link.value}
   79  
   80  
   81  def test_only_command_path_hops_decide_movement():
   82      optional = ConnectionHop(key="camera", label="Camera", state=C.DEGRADED, command_path=False)
   83      command = ConnectionHop(key="ros", label="ROS 2", state=C.CONNECTED)
   84      assert command_path_connection([command, optional], C.DEGRADED) == C.CONNECTED  # optional degradation: allowed
   85      assert command_path_connection([command.model_copy(update={"state": C.DEGRADED}), optional], C.CONNECTED) == C.DEGRADED
   86      assert command_path_connection([], C.STALE) == C.STALE  # no hop reported: the robot-level state
   87  
   88  
   89  def test_motion_modes_map_to_kinds():
   90      assert [command_kind(m) for m in ("dry_run", "simulate", "physical")] == [K.SOFTWARE, K.SOFTWARE, K.MOVEMENT]
   91  
   92  
   93  # ---- every command kind through HTTP --------------------------------------------------------------------
   94  
   95  
   96  def _force(s: Sim, monkeypatch, link: ConnectionState, runtime: RuntimeState = R.RUNNING):
   97      """Booster's runtime record and command-path hops at the given states (the real guard decides)."""
   98      adapter = s.app.state.services.registry.adapter("booster_t2")
   99      original = type(adapter).runtime_evidence
  100  
  101      def evidence(self=adapter):
  102          e = original(self)
  103          return e.model_copy(update={"connection": link, "hops": [h.model_copy(update={"state": link}) for h in e.hops]})
  104  
  105      monkeypatch.setattr(adapter, "runtime_evidence", evidence)
  106      manager = s.app.state.services.runtime_manager
  107      manager._records["booster_t2"] = dataclasses.replace(manager._records["booster_t2"], state=runtime)
  108  
  109  
  110  def _commands(s: Sim, i: int):
  111      return {
  112          "teleop movement": (K.MOVEMENT, s.client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.05})),
  113          "teleop stop": (K.STOP, s.client.post("/api/robots/booster_t2/teleop/stop")),
  114          "dry_run": (K.SOFTWARE, s.post("head_center", mode="dry_run", request_id=f"d{i}")),
  115          "simulate": (K.SOFTWARE, s.post("head_center", mode="simulate", request_id=f"s{i}")),
  116          "physical": (K.MOVEMENT, s.post("head_center", mode="physical", request_id=f"p{i}")),
  117      }
  118  
  119  
  120  @pytest.mark.parametrize("runtime", list(R))
  121  def test_every_command_kind_for_every_runtime_and_connection_state(runtime, monkeypatch):
  122      with Sim() as s:
  123          for i, link in enumerate(C):
  124              _force(s, monkeypatch, link, runtime)
  125              for name, (kind, response) in _commands(s, i).items():
  126                  want = expected(kind, runtime, link, False)
  127                  if want is not None:
  128                      assert _error(response, "RUNTIME_UNAVAILABLE")["details"]["reason"] == want.value, (name, runtime, link)
  129                  elif name == "physical":
  130                      # Passed the guard: refused by the physical execution policy, never executed.
  131                      assert _error(response, "COMMAND_DISABLED")["details"]["reason"] == "physical_execution_disabled", link
  132                  else:
  133                      assert response.status_code == 200, (name, runtime, link, response.text)
  134              s.clock.advance(5.0)  # the simulated action ends before the next round
  135          moving = [p for p in s.feed.published if p not in (("cmd_vel", 0.0, 0.0, 0.0), ("deadman", False), ("execute", False))]
  136          assert moving == ([("cmd_vel", 0.05, 0.0, 0.0)] if runtime == R.RUNNING else [])  # movement only when CONNECTED
  137  
  138  
  139  def test_switching_refuses_every_kind(monkeypatch):
  140      with Sim() as s:
  141          monkeypatch.setattr(s.app.state.services.runtime_manager, "_switching", SWITCHING)
  142          for name, (_, response) in _commands(s, 0).items():
  143              assert _error(response, "RUNTIME_UNAVAILABLE")["details"]["reason"] == "switching", name
  144          assert s.feed.published == [] and s.backend.starts == []
  145  
  146  
  147  # ---- real link transitions ---------------------------------------------------------------------------------
  148  
  149  
  150  def _permissions(s: Sim) -> dict:
  151      snap = s.client.get("/api/robots/booster_t2/runtime").json()
  152      return {p["kind"]: (p["allowed"], p["reason"]) for p in snap["command_permissions"]}
  153  
  154  
  155  def _age(feed: FakeRosFeed, seconds: float):
  156      """The robot's state topics were last received ``seconds`` ago (fake clock on the cache)."""
  157      feed.robot_live(False)
  158      for topic in list(feed.cache._entries):
  159          if topic in ("/low_state", "/robot_states"):
  160              m = feed.cache._entries[topic]
  161              feed.cache._entries[topic] = dataclasses.replace(m, received_mono=time.monotonic() - seconds)
  162  
  163  
  164  def test_recovery_offline_connecting_connected_changes_permission_each_step():
  165      with Sim() as s:
  166          s.feed.robot_live(False)
  167          s.feed.cache.clear()  # the robot has sent nothing: robot hop OFFLINE
  168          assert _permissions(s)["movement"] == (True, None)
  169          assert s.client.get("/api/robots/booster_t2/runtime").json()["connection_state"] == "OFFLINE"
  170          assert s.client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.05}).status_code == 200
  171          assert s.feed.published[-1] == ("cmd_vel", 0.05, 0.0, 0.0)
  172          s.feed.robot_live()
  173          s.feed.link = s.feed.link.model_copy(update={"state": "UNKNOWN", "detail": "Discovering ROS graph"})
  174          assert _permissions(s)["movement"] == (False, "connecting")
  175          s.feed.link = s.feed.link.model_copy(update={"state": "CONNECTED", "detail": "test"})
  176          assert _permissions(s)["movement"] == (True, None)  # no cached permission
  177          assert s.client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.05}).status_code == 200
  178  
  179  
  180  def _frozen_status_clock(monkeypatch) -> list[float]:
  181      """Pin the clock the Booster status service reads freshness with (no real-time margin in the test)."""
  182      from types import SimpleNamespace
  183  
  184      from app.robots.booster_t2 import status_service
  185  
  186      clock = [time.monotonic()]
  187      monkeypatch.setattr(status_service, "time", SimpleNamespace(monotonic=lambda: clock[0], time=time.time))
  188      return clock
  189  
  190  
  191  def _age_at(feed: FakeRosFeed, now: float, seconds: float):
  192      """As ``_age``, measured from the pinned clock ``now``."""
  193      feed.robot_live(False)
  194      for topic in list(feed.cache._entries):
  195          if topic in ("/low_state", "/robot_states"):
  196              m = feed.cache._entries[topic]
  197              feed.cache._entries[topic] = dataclasses.replace(m, received_mono=now - seconds)
  198  
  199  
  200  def test_stale_boundaries_follow_the_stage11_thresholds(monkeypatch):
  201      low_state, robot_states = 1.0, 3.0  # Settings.robot_stale_ms, robot_states_stale_ms
  202      with Sim() as s:
  203          clock = _frozen_status_clock(monkeypatch)
  204          _age_at(s.feed, clock[0], low_state - 0.2)
  205          assert _permissions(s)["movement"] == (True, None)
  206          _age_at(s.feed, clock[0], low_state + 0.2)  # low_state stale, /robot_states still fresh: the robot hop is DEGRADED
  207          assert _permissions(s)["movement"] == (True, None)
  208          _age_at(s.feed, clock[0], robot_states + 0.2)  # all robot data stopped: STALE
  209          assert _permissions(s)["movement"] == (True, None)
  210          assert _permissions(s)["stop"] == (True, None) and _permissions(s)["software"] == (True, None)
  211          s.feed.robot_live()  # data again: connected
  212          clock[0] = time.monotonic()
  213          assert _permissions(s)["movement"] == (True, None)
  214  
  215  
  216  def test_recovery_connected_stale_reconnecting_connected(monkeypatch):
  217      with Sim() as s:
  218          assert _permissions(s)["movement"] == (True, None)
  219          _age(s.feed, 5.0)
  220          assert _permissions(s)["movement"] == (True, None)
  221          _force(s, monkeypatch, C.RECONNECTING)  # no adapter reports RECONNECTING today: forced on the hops
  222          assert _permissions(s)["movement"] == (False, "reconnecting") and _permissions(s)["stop"] == (True, None)
  223          monkeypatch.undo()
  224          s.feed.robot_live()
  225          assert _permissions(s)["movement"] == (True, None)
  226  
  227  
  228  def test_error_and_degraded_links_from_the_ros_hop():
  229      with Sim() as s:
  230          for state, reason in (("ERROR", "connection_error"), ("DEGRADED", "command_path_degraded"), ("DISCONNECTED", "robot_offline")):
  231              s.feed.link = s.feed.link.model_copy(update={"state": state})
  232              assert _permissions(s)["movement"] == (False, reason), state
  233              assert _permissions(s)["software"] == (True, None)
  234  
  235  
  236  # ---- cross-robot ------------------------------------------------------------------------------------------------
  237  
  238  
  239  def test_a_command_is_judged_only_by_its_own_robots_state(monkeypatch):
  240      with Sim(unitree_selectable=True) as s:
  241          unitree = s.app.state.services.registry.adapter("unitree_r1")
  242          calls = []
  243          original = unitree.runtime_evidence
  244          monkeypatch.setattr(unitree, "runtime_evidence", lambda: calls.append(1) or original())
  245          assert s.client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.05}).status_code == 200
  246          assert calls == []  # Unitree's state is never consulted for a Booster command
  247          manager = s.app.state.services.runtime_manager
  248          # Unitree's own (unloaded) runtime decides its movement, whatever Booster's state.
  249          block = manager.command_block("unitree_r1", "physical", K.MOVEMENT)
  250          assert block.details["reason"] == "runtime_unavailable" and block.robot_id == "unitree_r1"
  251          assert manager.command_block("unitree_r1", "dry run", K.SOFTWARE) is None
  252  
  253  
  254  # ---- failure injection ------------------------------------------------------------------------------------------
  255  
  256  
  257  def test_no_command_escapes_injected_failures(monkeypatch):
  258      with Sim("unavailable") as s:
  259          assert _error(s.post(request_id="u"), "RUNTIME_UNAVAILABLE")["details"]["reason"] == "action_interface_unavailable"
  260          for link, runtime in ((C.ERROR, R.RUNNING), (C.STALE, R.RUNNING), (C.CONNECTED, R.FAILED)):
  261              _force(s, monkeypatch, link, runtime)
  262              for name in ("teleop movement", "physical"):
  263                  assert _commands(s, 0)[name][1].status_code == 503, (name, link, runtime)
  264          # Only STOP reached ROS (zero velocity, releases): no movement escaped.
  265          assert all(p in (("cmd_vel", 0.0, 0.0, 0.0), ("deadman", False), ("execute", False)) for p in s.feed.published)
  266          assert s.backend.starts == []
  267  
  268  
  269  def test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process():
  270      """Software modes no longer need Unitree's runtime; its own gate (enabled / initialized / armed) still decides."""
  271      code = (
  272          "import sys, json; sys.path.insert(0, %r)\n"
  273          "from fastapi.testclient import TestClient\n"
  274          "from app.config.settings import Settings\n"
  275          "from app.main import create_app\n"
  276          "from app.robots.booster_t2 import BoosterT2Adapter\n"
  277          "from app.robots.registry import RobotRegistry\n"
  278          "from app.robots.unitree_r1 import UnitreeR1Adapter\n"
  279          "from app.robots.unitree_r1.simulation import UnitreeSimulationConfig\n"
  280          "from tests.conftest import LOCAL, FakeRosFeed\n"
  281          "out = {}\n"
  282          "for session in ('disabled', 'armed'):\n"
  283          "    u = UnitreeR1Adapter(simulation=UnitreeSimulationConfig(session=session, posture='DAMP'))\n"
  284          "    app = create_app(Settings(mock_mode=False), feed=FakeRosFeed().robot_live(), run_background=False,\n"
  285          "                     registry=RobotRegistry([BoosterT2Adapter(), u]))\n"
  286          "    with TestClient(app, **LOCAL) as c:\n"
  287          "        c.post('/api/robots/active/unitree_r1')\n"
  288          "        r = c.post('/api/robots/unitree_r1/motions/stance/request', json={'mode': 'simulate'}).json()\n"
  289          "        p = c.post('/api/robots/unitree_r1/motions/stance/request', json={'mode': 'physical'}).json()\n"
  290          "        out[session] = [r['state'], r['message'], p['detail']['details']['reason']]\n"
  291          "print(json.dumps(out))" % str(BACKEND)
  292      )
  293      run = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, cwd=BACKEND, timeout=180)
  294      assert run.returncode == 0, run.stderr[-2000:]
  295      out = json.loads(run.stdout.strip().splitlines()[-1])
  296      assert out["disabled"][0] == "REJECTED" and "enable_commands=False" in out["disabled"][1]
  297      assert out["armed"][0] == "ACKNOWLEDGED"
  298      assert out["disabled"][2] == out["armed"][2] == "runtime_unavailable"  # physical: Unitree's runtime is not running
  299  
  300  
  301  def test_unitree_simulation_coexists_with_rclpy_in_one_process():
  302      pytest.importorskip("rclpy")
  303      code = (
  304          "import sys; sys.path.insert(0, %r)\n"
  305          "import rclpy; rclpy.init(); node = rclpy.create_node('coexist_probe')\n"
  306          "from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig\n"
  307          "from app.robots.unitree_r1.simulation import SimulatedR1Rpc, UnitreeSimulationConfig, build_simulated_manager\n"
  308          "m = build_simulated_manager(str(UnitreeR1RuntimeConfig().source_dir), UnitreeSimulationConfig(session='armed', posture='DAMP'), SimulatedR1Rpc())\n"
  309          "print(m.execute('stance')); node.destroy_node(); rclpy.shutdown()" % str(BACKEND)
  310      )
  311      run = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, cwd=BACKEND, timeout=180)
  312      assert run.returncode == 0 and run.stdout.strip().endswith("0"), run.stderr[-2000:]
  313  
  314  
  315  # ---- snapshot and architecture ------------------------------------------------------------------------------------
  316  
  317  
  318  def test_the_runtime_snapshot_reports_one_permission_per_kind():
  319      with Sim() as s:
  320          snap = s.client.get("/api/robots/booster_t2/runtime").json()
  321          assert [p["kind"] for p in snap["command_permissions"]] == ["movement", "stop", "software"]
  322          assert snap["commands_enabled"] is snap["command_permissions"][0]["allowed"]
  323          unitree = s.client.get("/api/robots/unitree_r1/runtime").json()["command_permissions"]
  324          assert {p["kind"]: p["reason"] for p in unitree} == {"movement": "commands_disabled", "stop": "commands_disabled", "software": "commands_disabled"}
  325  
  326  
  327  COMMAND_PATHS = {
  328      "robots/booster_t2/teleop_service.py": ("cmd_vel", "deadman", "execute_request", "stop"),
  329      "robots/booster_t2/motion_service.py": ("request",),
  330      "robots/unitree_r1/motions.py": ("request",),
  331  }
  332  
  333  
  334  def test_every_command_path_goes_through_the_guard_with_an_explicit_kind():
  335      for module, methods in COMMAND_PATHS.items():
  336          tree = ast.parse((APP / module).read_text())
  337          functions = {n.name: n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
  338          guard_calls = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, "id", None) == "ensure_command_target"]
  339          assert guard_calls and all(len(c.args) == 4 for c in guard_calls), module  # target, robot, command, kind
  340          for name in methods:
  341              body = ast.unparse(functions[name])
  342              assert "ensure_command_target" in body or "self._guard(" in body, (module, name)
  343  
  344  
  345  def test_no_command_path_decides_on_connection_states_itself():
  346      """Only the policy (and the evidence / health that report states) compare connection states."""
  347      # safety_service (Stage 24) only maps states to display statuses; it decides no command.
  348      allowed = {"services/command_policy.py", "services/runtime_manager.py", "services/health_service.py", "robots/base.py",
  349                 "services/safety_service.py",
  350                 "models/runtime.py", "models/health.py", "robots/booster_t2/evidence.py", "robots/unitree_r1/lifecycle.py"}
  351      for path in sorted(APP.rglob("*.py")):
  352          rel = path.relative_to(APP).as_posix()
  353          if rel in allowed:
  354              continue
  355          tree = ast.parse(path.read_text())
  356          uses = [ast.unparse(n) for n in ast.walk(tree) if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name)
  357                  and n.value.id == "ConnectionState" and n.attr in {"OFFLINE", "STALE", "ERROR", "CONNECTING", "RECONNECTING", "DEGRADED"}]
  358          assert uses == [], (rel, uses)
  359  
  360  
  361  def test_the_manager_delegates_to_the_policy():
  362      tree = ast.parse((APP / "services" / "runtime_manager.py").read_text())
  363      block = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "_lifecycle_block")
  364      assert "command_refusal(" in ast.unparse(block)
  365      assert "_TRANSITIONAL_LINKS" not in (APP / "services" / "runtime_manager.py").read_text()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 21: one command-permission policy (G49). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | * The policy matrix itself (command_policy.command_refusal), every cell. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * The same matrix through HTTP for every command kind: teleop movement, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | teleop STOP, motion dry run, motion simulate, motion physical. | Statement / continuation | Contributes teleop STOP, motion dry run, motion simulate, motion physical. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | * Real link transitions from the (fake) ROS feed, the STALE boundary from | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | the Stage 11 freshness threshold, recovery sequences, cross-robot | Statement / continuation | Contributes the Stage 11 freshness threshold, recovery sequences, cross-robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | isolation, failure injection, structured reasons, and an architecture | Statement / continuation | Contributes isolation, failure injection, structured reasons, and an architecture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | guard that no command path bypasses the policy. | Statement / continuation | Contributes guard that no command path bypasses the policy. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | import dataclasses | Python import | import dataclasses | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | import itertools | Python import | import itertools | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | import subprocess | Python import | import subprocess | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | from app.models.runtime import ConnectionHop, ConnectionState, RuntimeState | Python import | from app.models.runtime import ConnectionHop, ConnectionState, RuntimeState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.services.command_policy import ( | Python import | from app.services.command_policy import CONNECTION_REASONS, CommandConditions, CommandKind, CommandReason, command_kind, command_path_connection, command_refusal | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | CONNECTION_REASONS, | Statement / continuation | Contributes CONNECTION_REASONS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | CommandConditions, | Statement / continuation | Contributes CommandConditions, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | CommandKind, | Statement / continuation | Contributes CommandKind, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | CommandReason, | Statement / continuation | Contributes CommandReason, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | command_kind, | Statement / continuation | Contributes command_kind, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | command_path_connection, | Statement / continuation | Contributes command_path_connection, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | command_refusal, | Statement / continuation | Contributes command_refusal, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | from tests.conftest import FakeRosFeed | Python import | from tests.conftest import FakeRosFeed | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 36 | from tests.test_booster_motion_simulation import Sim | Python import | from tests.test_booster_motion_simulation import Sim | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 37 | from tests.test_common_api import _error | Python import | from tests.test_common_api import _error | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | K, R, C = CommandKind, RuntimeState, ConnectionState | Assignment / annotation | Updates (K, R, C) from (CommandKind, RuntimeState, ConnectionState). | Evaluated in module / file scope; state changes may affect later calls. | (K, R, C) |
| 40 | BACKEND = Path(__file__).resolve().parents[1] | Assignment / annotation | Updates BACKEND from Path(__file__).resolve().parents[1]. | Evaluated in module / file scope; state changes may affect later calls. | BACKEND |
| 41 | APP = BACKEND / "app" | Assignment / annotation | Updates APP from BACKEND / 'app'. | Evaluated in module / file scope; state changes may affect later calls. | APP |
| 42 | SWITCHING = ("booster_t2", "unitree_r1") | Assignment / annotation | Updates SWITCHING from ('booster_t2', 'unitree_r1'). | Evaluated in module / file scope; state changes may affect later calls. | SWITCHING |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | def expected(kind: CommandKind, runtime: RuntimeState, link: ConnectionState, switching: bool): | Function definition | Binds expected with arguments kind: CommandKind, runtime: RuntimeState, link: ConnectionState, switching: bool . | Defines the callable during module or class initialization; body runs on invocation. | expected |
| 46 | """The documented matrix (docs/stage21_runtime_command_guard.md), written out.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 47 | if switching: | Conditional | Checks switching. | Only the matching branch executes in expected. | Branch body |
| 48 | return CommandReason.SWITCHING | Return | Exits with CommandReason.SWITCHING. | Control and any result return to the caller. | Caller |
| 49 | if kind == K.SOFTWARE: | Conditional | Checks kind == K.SOFTWARE. | Only the matching branch executes in expected. | Branch body |
| 50 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 51 | if runtime == R.FAILED: | Conditional | Checks runtime == R.FAILED. | Only the matching branch executes in expected. | Branch body |
| 52 | return CommandReason.RUNTIME_FAILED | Return | Exits with CommandReason.RUNTIME_FAILED. | Control and any result return to the caller. | Caller |
| 53 | if runtime != R.RUNNING: | Conditional | Checks runtime != R.RUNNING. | Only the matching branch executes in expected. | Branch body |
| 54 | return CommandReason.RUNTIME_UNAVAILABLE | Return | Exits with CommandReason.RUNTIME_UNAVAILABLE. | Control and any result return to the caller. | Caller |
| 55 | if kind == K.STOP or link == C.CONNECTED: | Conditional | Checks kind == K.STOP or link == C.CONNECTED. | Only the matching branch executes in expected. | Branch body |
| 56 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 57 | return {C.DEGRADED: CommandReason.COMMAND_PATH_DEGRADED, C.CONNECTING: CommandReason.CONNECTING, | Return | Exits with {C.DEGRADED: CommandReason.COMMAND_PATH_DEGRADED, C.CONNECTING: CommandReason.CONNECTING, C.RECONNECTING: CommandReason.RECONNECTING, C.STALE: C…. | Control and any result return to the caller. | Caller |
| 58 | C.RECONNECTING: CommandReason.RECONNECTING, C.STALE: CommandReason.TELEMETRY_STALE, | Statement / continuation | Contributes C.RECONNECTING: CommandReason.RECONNECTING, C.STALE: CommandReason.TELEMETRY_STALE, to the surrounding expression, declaration or configuration. | Interpreted in expected; effects depend on adjacent lines. | Enclosing construct |
| 59 | C.OFFLINE: CommandReason.ROBOT_OFFLINE, C.ERROR: CommandReason.CONNECTION_ERROR}[link] | Statement / continuation | Contributes C.OFFLINE: CommandReason.ROBOT_OFFLINE, C.ERROR: CommandReason.CONNECTION_ERROR}[link] to the surrounding expression, declaration or configuration. | Interpreted in expected; effects depend on adjacent lines. | Enclosing construct |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | # ---- the policy --------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | @pytest.mark.parametrize("kind,runtime,link,switching", list(itertools.product(K, R, C, (False, True)))) | Function or method call | Applies pytest.mark.parametrize to 'kind,runtime,link,switching', list(itertools.product(K, R, C, (False, True))). | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 66 | def test_every_cell_of_the_permission_matrix(kind, runtime, link, switching): | Function definition | Binds test_every_cell_of_the_permission_matrix with arguments kind, runtime, link, switching . | Defines the callable during module or class initialization; body runs on invocation. | test_every_cell_of_the_permission_matrix |
| 67 | refusal = command_refusal("booster_t2", "cmd", kind, CommandConditions(runtime, link, SWITCHING if switching else None)) | Assignment / annotation | Updates refusal from command_refusal('booster_t2', 'cmd', kind, CommandConditions(runtime, link, SWITCHING if switching else None)). | Evaluated in test_every_cell_of_the_permission_matrix; state changes may affect later calls. | refusal |
| 68 | want = expected(kind, runtime, link, switching) | Assignment / annotation | Updates want from expected(kind, runtime, link, switching). | Evaluated in test_every_cell_of_the_permission_matrix; state changes may affect later calls. | want |
| 69 | assert (refusal.reason if refusal else None) == want | Assertion | Checks (refusal.reason if refusal else None) == want. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 70 | if refusal is not None: | Conditional | Checks refusal is not None. | Only the matching branch executes in test_every_cell_of_the_permission_matrix. | Branch body |
| 71 | assert refusal.message.startswith("cmd refused") and "Traceback" not in refusal.message | Assertion | Checks refusal.message.startswith('cmd refused') and 'Traceback' not in refusal.message. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | def test_g49_offline_stale_and_error_never_allow_movement(): | Function definition | Binds test_g49_offline_stale_and_error_never_allow_movement with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_g49_offline_stale_and_error_never_allow_movement |
| 75 | for link in (C.OFFLINE, C.STALE, C.ERROR, C.CONNECTING, C.RECONNECTING, C.DEGRADED): | Iteration | Binds link for members of (C.OFFLINE, C.STALE, C.ERROR, C.CONNECTING, C.RECONNECTING, C.DEGRADED). | Repeats the enclosed operations in test_g49_offline_stale_and_error_never_allow_movement. | Loop body |
| 76 | refusal = command_refusal("booster_t2", "cmd_vel", K.MOVEMENT, CommandConditions(R.RUNNING, link)) | Assignment / annotation | Updates refusal from command_refusal('booster_t2', 'cmd_vel', K.MOVEMENT, CommandConditions(R.RUNNING, link)). | Evaluated in test_g49_offline_stale_and_error_never_allow_movement; state changes may affect later calls. | refusal |
| 77 | assert refusal is not None and refusal.reason == CONNECTION_REASONS[link] | Assertion | Checks refusal is not None and refusal.reason == CONNECTION_REASONS[link]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 78 | assert refusal.details == {"connection_state": link.value} | Assertion | Checks refusal.details == {'connection_state': link.value}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | def test_only_command_path_hops_decide_movement(): | Function definition | Binds test_only_command_path_hops_decide_movement with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_only_command_path_hops_decide_movement |
| 82 | optional = ConnectionHop(key="camera", label="Camera", state=C.DEGRADED, command_path=False) | Assignment / annotation | Updates optional from ConnectionHop(key='camera', label='Camera', state=C.DEGRADED, command_path=False). | Evaluated in test_only_command_path_hops_decide_movement; state changes may affect later calls. | optional |
| 83 | command = ConnectionHop(key="ros", label="ROS 2", state=C.CONNECTED) | Assignment / annotation | Updates command from ConnectionHop(key='ros', label='ROS 2', state=C.CONNECTED). | Evaluated in test_only_command_path_hops_decide_movement; state changes may affect later calls. | command |
| 84 | assert command_path_connection([command, optional], C.DEGRADED) == C.CONNECTED  # optional degradation: allowed | Assertion | Checks command_path_connection([command, optional], C.DEGRADED) == C.CONNECTED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 85 | assert command_path_connection([command.model_copy(update={"state": C.DEGRADED}), optional], C.CONNECTED) == C.DEGRADED | Assertion | Checks command_path_connection([command.model_copy(update={'state': C.DEGRADED}), optional], C.CONNECTED) == C.DEGRADED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 86 | assert command_path_connection([], C.STALE) == C.STALE  # no hop reported: the robot-level state | Assertion | Checks command_path_connection([], C.STALE) == C.STALE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | def test_motion_modes_map_to_kinds(): | Function definition | Binds test_motion_modes_map_to_kinds with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_motion_modes_map_to_kinds |
| 90 | assert [command_kind(m) for m in ("dry_run", "simulate", "physical")] == [K.SOFTWARE, K.SOFTWARE, K.MOVEMENT] | Assertion | Checks [command_kind(m) for m in ('dry_run', 'simulate', 'physical')] == [K.SOFTWARE, K.SOFTWARE, K.MOVEMENT]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | # ---- every command kind through HTTP -------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | def _force(s: Sim, monkeypatch, link: ConnectionState, runtime: RuntimeState = R.RUNNING): | Function definition | Binds _force with arguments s: Sim, monkeypatch, link: ConnectionState, runtime: RuntimeState=R.RUNNING . | Defines the callable during module or class initialization; body runs on invocation. | _force |
| 97 | """Booster's runtime record and command-path hops at the given states (the real guard decides).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 98 | adapter = s.app.state.services.registry.adapter("booster_t2") | Assignment / annotation | Updates adapter from s.app.state.services.registry.adapter('booster_t2'). | Evaluated in _force; state changes may affect later calls. | adapter |
| 99 | original = type(adapter).runtime_evidence | Assignment / annotation | Updates original from type(adapter).runtime_evidence. | Evaluated in _force; state changes may affect later calls. | original |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | def evidence(self=adapter): | Function definition | Binds evidence with arguments self=adapter . | Defines the callable during module or class initialization; body runs on invocation. | evidence |
| 102 | e = original(self) | Assignment / annotation | Updates e from original(self). | Evaluated in _force.evidence; state changes may affect later calls. | e |
| 103 | return e.model_copy(update={"connection": link, "hops": [h.model_copy(update={"state": link}) for h in e.hops]}) | Return | Exits with e.model_copy(update={'connection': link, 'hops': [h.model_copy(update={'state': link}) for h in e.hops]}). | Control and any result return to the caller. | Caller |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | monkeypatch.setattr(adapter, "runtime_evidence", evidence) | Function or method call | Applies monkeypatch.setattr to adapter, 'runtime_evidence', evidence. | Runs when _force reaches the expression. | monkeypatch.setattr |
| 106 | manager = s.app.state.services.runtime_manager | Assignment / annotation | Updates manager from s.app.state.services.runtime_manager. | Evaluated in _force; state changes may affect later calls. | manager |
| 107 | manager._records["booster_t2"] = dataclasses.replace(manager._records["booster_t2"], state=runtime) | Assignment / annotation | Updates manager._records['booster_t2'] from dataclasses.replace(manager._records['booster_t2'], state=runtime). | Evaluated in _force; state changes may affect later calls. | manager._records['booster_t2'] |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | def _commands(s: Sim, i: int): | Function definition | Binds _commands with arguments s: Sim, i: int . | Defines the callable during module or class initialization; body runs on invocation. | _commands |
| 111 | return { | Return | Exits with {'teleop movement': (K.MOVEMENT, s.client.post('/api/robots/booster_t2/teleop/cmd-vel', json={'vx': 0.05})), 'teleop stop': (K.STOP, s.client.po…. | Control and any result return to the caller. | Caller |
| 112 | "teleop movement": (K.MOVEMENT, s.client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.05})), | Function or method call | Applies s.client.post to '/api/robots/booster_t2/teleop/cmd-vel'. | Runs when _commands reaches the expression. | s.client.post |
| 113 | "teleop stop": (K.STOP, s.client.post("/api/robots/booster_t2/teleop/stop")), | Function or method call | Applies s.client.post to '/api/robots/booster_t2/teleop/stop'. | Runs when _commands reaches the expression. | s.client.post |
| 114 | "dry_run": (K.SOFTWARE, s.post("head_center", mode="dry_run", request_id=f"d{i}")), | Function or method call | Applies s.post to 'head_center'. | Runs when _commands reaches the expression. | s.post |
| 115 | "simulate": (K.SOFTWARE, s.post("head_center", mode="simulate", request_id=f"s{i}")), | Function or method call | Applies s.post to 'head_center'. | Runs when _commands reaches the expression. | s.post |
| 116 | "physical": (K.MOVEMENT, s.post("head_center", mode="physical", request_id=f"p{i}")), | Function or method call | Applies s.post to 'head_center'. | Runs when _commands reaches the expression. | s.post |
| 117 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | @pytest.mark.parametrize("runtime", list(R)) | Function or method call | Applies pytest.mark.parametrize to 'runtime', list(R). | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 121 | def test_every_command_kind_for_every_runtime_and_connection_state(runtime, monkeypatch): | Function definition | Binds test_every_command_kind_for_every_runtime_and_connection_state with arguments runtime, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_every_command_kind_for_every_runtime_and_connection_state |
| 122 | with Sim() as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 123 | for i, link in enumerate(C): | Iteration | Binds (i, link) for members of enumerate(C). | Repeats the enclosed operations in test_every_command_kind_for_every_runtime_and_connection_state. | Loop body |
| 124 | _force(s, monkeypatch, link, runtime) | Function or method call | Applies _force to s, monkeypatch, link, runtime. | Runs when test_every_command_kind_for_every_runtime_and_connection_state reaches the expression. | _force |
| 125 | for name, (kind, response) in _commands(s, i).items(): | Iteration | Binds (name, (kind, response)) for members of _commands(s, i).items(). | Repeats the enclosed operations in test_every_command_kind_for_every_runtime_and_connection_state. | Loop body |
| 126 | want = expected(kind, runtime, link, False) | Assignment / annotation | Updates want from expected(kind, runtime, link, False). | Evaluated in test_every_command_kind_for_every_runtime_and_connection_state; state changes may affect later calls. | want |
| 127 | if want is not None: | Conditional | Checks want is not None. | Only the matching branch executes in test_every_command_kind_for_every_runtime_and_connection_state. | Branch body |
| 128 | assert _error(response, "RUNTIME_UNAVAILABLE")["details"]["reason"] == want.value, (name, runtime, link) | Assertion | Checks _error(response, 'RUNTIME_UNAVAILABLE')['details']['reason'] == want.value. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 129 | elif name == "physical": | Conditional | Checks name == 'physical'. | Only the matching branch executes in test_every_command_kind_for_every_runtime_and_connection_state. | Branch body |
| 130 | # Passed the guard: refused by the physical execution policy, never executed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 131 | assert _error(response, "COMMAND_DISABLED")["details"]["reason"] == "physical_execution_disabled", link | Assertion | Checks _error(response, 'COMMAND_DISABLED')['details']['reason'] == 'physical_execution_disabled'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 132 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in test_every_command_kind_for_every_runtime_and_connection_state; effects depend on adjacent lines. | Enclosing construct |
| 133 | assert response.status_code == 200, (name, runtime, link, response.text) | Assertion | Checks response.status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 134 | s.clock.advance(5.0)  # the simulated action ends before the next round | Function or method call | Applies s.clock.advance to 5.0. | Runs when test_every_command_kind_for_every_runtime_and_connection_state reaches the expression. | s.clock.advance |
| 135 | moving = [p for p in s.feed.published if p not in (("cmd_vel", 0.0, 0.0, 0.0), ("deadman", False), ("execute", False))] | Assignment / annotation | Updates moving from [p for p in s.feed.published if p not in (('cmd_vel', 0.0, 0.0, 0.0), ('deadman', False), ('execute', False))]. | Evaluated in test_every_command_kind_for_every_runtime_and_connection_state; state changes may affect later calls. | moving |
| 136 | assert moving == ([("cmd_vel", 0.05, 0.0, 0.0)] if runtime == R.RUNNING else [])  # movement only when CONNECTED | Assertion | Checks moving == ([('cmd_vel', 0.05, 0.0, 0.0)] if runtime == R.RUNNING else []). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | def test_switching_refuses_every_kind(monkeypatch): | Function definition | Binds test_switching_refuses_every_kind with arguments monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_switching_refuses_every_kind |
| 140 | with Sim() as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 141 | monkeypatch.setattr(s.app.state.services.runtime_manager, "_switching", SWITCHING) | Function or method call | Applies monkeypatch.setattr to s.app.state.services.runtime_manager, '_switching', SWITCHING. | Runs when test_switching_refuses_every_kind reaches the expression. | monkeypatch.setattr |
| 142 | for name, (_, response) in _commands(s, 0).items(): | Iteration | Binds (name, (_, response)) for members of _commands(s, 0).items(). | Repeats the enclosed operations in test_switching_refuses_every_kind. | Loop body |
| 143 | assert _error(response, "RUNTIME_UNAVAILABLE")["details"]["reason"] == "switching", name | Assertion | Checks _error(response, 'RUNTIME_UNAVAILABLE')['details']['reason'] == 'switching'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 144 | assert s.feed.published == [] and s.backend.starts == [] | Assertion | Checks s.feed.published == [] and s.backend.starts == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | # ---- real link transitions --------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | def _permissions(s: Sim) -&gt; dict: | Function definition | Binds _permissions with arguments s: Sim . | Defines the callable during module or class initialization; body runs on invocation. | _permissions |
| 151 | snap = s.client.get("/api/robots/booster_t2/runtime").json() | Assignment / annotation | Updates snap from s.client.get('/api/robots/booster_t2/runtime').json(). | Evaluated in _permissions; state changes may affect later calls. | snap |
| 152 | return {p["kind"]: (p["allowed"], p["reason"]) for p in snap["command_permissions"]} | Return | Exits with {p['kind']: (p['allowed'], p['reason']) for p in snap['command_permissions']}. | Control and any result return to the caller. | Caller |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | def _age(feed: FakeRosFeed, seconds: float): | Function definition | Binds _age with arguments feed: FakeRosFeed, seconds: float . | Defines the callable during module or class initialization; body runs on invocation. | _age |
| 156 | """The robot's state topics were last received ``seconds`` ago (fake clock on the cache).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 157 | feed.robot_live(False) | Function or method call | Applies feed.robot_live to False. | Runs when _age reaches the expression. | feed.robot_live |
| 158 | for topic in list(feed.cache._entries): | Iteration | Binds topic for members of list(feed.cache._entries). | Repeats the enclosed operations in _age. | Loop body |
| 159 | if topic in ("/low_state", "/robot_states"): | Conditional | Checks topic in ('/low_state', '/robot_states'). | Only the matching branch executes in _age. | Branch body |
| 160 | m = feed.cache._entries[topic] | Assignment / annotation | Updates m from feed.cache._entries[topic]. | Evaluated in _age; state changes may affect later calls. | m |
| 161 | feed.cache._entries[topic] = dataclasses.replace(m, received_mono=time.monotonic() - seconds) | Assignment / annotation | Updates feed.cache._entries[topic] from dataclasses.replace(m, received_mono=time.monotonic() - seconds). | Evaluated in _age; state changes may affect later calls. | feed.cache._entries[topic] |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | def test_recovery_offline_connecting_connected_changes_permission_each_step(): | Function definition | Binds test_recovery_offline_connecting_connected_changes_permission_each_step with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_recovery_offline_connecting_connected_changes_permission_each_step |
| 165 | with Sim() as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 166 | s.feed.robot_live(False) | Function or method call | Applies s.feed.robot_live to False. | Runs when test_recovery_offline_connecting_connected_changes_permission_each_step reaches the expression. | s.feed.robot_live |
| 167 | s.feed.cache.clear()  # the robot has sent nothing: robot hop OFFLINE | Function or method call | Applies s.feed.cache.clear to the configured arguments. | Runs when test_recovery_offline_connecting_connected_changes_permission_each_step reaches the expression. | s.feed.cache.clear |
| 168 | assert _permissions(s)["movement"] == (True, None) | Assertion | Checks _permissions(s)['movement'] == (True, None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 169 | assert s.client.get("/api/robots/booster_t2/runtime").json()["connection_state"] == "OFFLINE" | Assertion | Checks s.client.get('/api/robots/booster_t2/runtime').json()['connection_state'] == 'OFFLINE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 170 | assert s.client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.05}).status_code == 200 | Assertion | Checks s.client.post('/api/robots/booster_t2/teleop/cmd-vel', json={'vx': 0.05}).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 171 | assert s.feed.published[-1] == ("cmd_vel", 0.05, 0.0, 0.0) | Assertion | Checks s.feed.published[-1] == ('cmd_vel', 0.05, 0.0, 0.0). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 172 | s.feed.robot_live() | Function or method call | Applies s.feed.robot_live to the configured arguments. | Runs when test_recovery_offline_connecting_connected_changes_permission_each_step reaches the expression. | s.feed.robot_live |
| 173 | s.feed.link = s.feed.link.model_copy(update={"state": "UNKNOWN", "detail": "Discovering ROS graph"}) | Assignment / annotation | Updates s.feed.link from s.feed.link.model_copy(update={'state': 'UNKNOWN', 'detail': 'Discovering ROS graph'}). | Evaluated in test_recovery_offline_connecting_connected_changes_permission_each_step; state changes may affect later calls. | s.feed.link |
| 174 | assert _permissions(s)["movement"] == (False, "connecting") | Assertion | Checks _permissions(s)['movement'] == (False, 'connecting'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 175 | s.feed.link = s.feed.link.model_copy(update={"state": "CONNECTED", "detail": "test"}) | Assignment / annotation | Updates s.feed.link from s.feed.link.model_copy(update={'state': 'CONNECTED', 'detail': 'test'}). | Evaluated in test_recovery_offline_connecting_connected_changes_permission_each_step; state changes may affect later calls. | s.feed.link |
| 176 | assert _permissions(s)["movement"] == (True, None)  # no cached permission | Assertion | Checks _permissions(s)['movement'] == (True, None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 177 | assert s.client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.05}).status_code == 200 | Assertion | Checks s.client.post('/api/robots/booster_t2/teleop/cmd-vel', json={'vx': 0.05}).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | def _frozen_status_clock(monkeypatch) -&gt; list[float]: | Function definition | Binds _frozen_status_clock with arguments monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | _frozen_status_clock |
| 181 | """Pin the clock the Booster status service reads freshness with (no real-time margin in the test).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 182 | from types import SimpleNamespace | Python import | from types import SimpleNamespace | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | from app.robots.booster_t2 import status_service | Python import | from app.robots.booster_t2 import status_service | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | clock = [time.monotonic()] | Assignment / annotation | Updates clock from [time.monotonic()]. | Evaluated in _frozen_status_clock; state changes may affect later calls. | clock |
| 187 | monkeypatch.setattr(status_service, "time", SimpleNamespace(monotonic=lambda: clock[0], time=time.time)) | Function or method call | Applies monkeypatch.setattr to status_service, 'time', SimpleNamespace(monotonic=lambda: clock[0], time=time.time). | Runs when _frozen_status_clock reaches the expression. | monkeypatch.setattr |
| 188 | return clock | Return | Exits with clock. | Control and any result return to the caller. | Caller |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 191 | def _age_at(feed: FakeRosFeed, now: float, seconds: float): | Function definition | Binds _age_at with arguments feed: FakeRosFeed, now: float, seconds: float . | Defines the callable during module or class initialization; body runs on invocation. | _age_at |
| 192 | """As ``_age``, measured from the pinned clock ``now``.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 193 | feed.robot_live(False) | Function or method call | Applies feed.robot_live to False. | Runs when _age_at reaches the expression. | feed.robot_live |
| 194 | for topic in list(feed.cache._entries): | Iteration | Binds topic for members of list(feed.cache._entries). | Repeats the enclosed operations in _age_at. | Loop body |
| 195 | if topic in ("/low_state", "/robot_states"): | Conditional | Checks topic in ('/low_state', '/robot_states'). | Only the matching branch executes in _age_at. | Branch body |
| 196 | m = feed.cache._entries[topic] | Assignment / annotation | Updates m from feed.cache._entries[topic]. | Evaluated in _age_at; state changes may affect later calls. | m |
| 197 | feed.cache._entries[topic] = dataclasses.replace(m, received_mono=now - seconds) | Assignment / annotation | Updates feed.cache._entries[topic] from dataclasses.replace(m, received_mono=now - seconds). | Evaluated in _age_at; state changes may affect later calls. | feed.cache._entries[topic] |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | def test_stale_boundaries_follow_the_stage11_thresholds(monkeypatch): | Function definition | Binds test_stale_boundaries_follow_the_stage11_thresholds with arguments monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_stale_boundaries_follow_the_stage11_thresholds |
| 201 | low_state, robot_states = 1.0, 3.0  # Settings.robot_stale_ms, robot_states_stale_ms | Assignment / annotation | Updates (low_state, robot_states) from (1.0, 3.0). | Evaluated in test_stale_boundaries_follow_the_stage11_thresholds; state changes may affect later calls. | (low_state, robot_states) |
| 202 | with Sim() as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 203 | clock = _frozen_status_clock(monkeypatch) | Assignment / annotation | Updates clock from _frozen_status_clock(monkeypatch). | Evaluated in test_stale_boundaries_follow_the_stage11_thresholds; state changes may affect later calls. | clock |
| 204 | _age_at(s.feed, clock[0], low_state - 0.2) | Function or method call | Applies _age_at to s.feed, clock[0], low_state - 0.2. | Runs when test_stale_boundaries_follow_the_stage11_thresholds reaches the expression. | _age_at |
| 205 | assert _permissions(s)["movement"] == (True, None) | Assertion | Checks _permissions(s)['movement'] == (True, None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 206 | _age_at(s.feed, clock[0], low_state + 0.2)  # low_state stale, /robot_states still fresh: the robot hop is DEGRADED | Function or method call | Applies _age_at to s.feed, clock[0], low_state + 0.2. | Runs when test_stale_boundaries_follow_the_stage11_thresholds reaches the expression. | _age_at |
| 207 | assert _permissions(s)["movement"] == (True, None) | Assertion | Checks _permissions(s)['movement'] == (True, None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 208 | _age_at(s.feed, clock[0], robot_states + 0.2)  # all robot data stopped: STALE | Function or method call | Applies _age_at to s.feed, clock[0], robot_states + 0.2. | Runs when test_stale_boundaries_follow_the_stage11_thresholds reaches the expression. | _age_at |
| 209 | assert _permissions(s)["movement"] == (True, None) | Assertion | Checks _permissions(s)['movement'] == (True, None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 210 | assert _permissions(s)["stop"] == (True, None) and _permissions(s)["software"] == (True, None) | Assertion | Checks _permissions(s)['stop'] == (True, None) and _permissions(s)['software'] == (True, None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 211 | s.feed.robot_live()  # data again: connected | Function or method call | Applies s.feed.robot_live to the configured arguments. | Runs when test_stale_boundaries_follow_the_stage11_thresholds reaches the expression. | s.feed.robot_live |
| 212 | clock[0] = time.monotonic() | Assignment / annotation | Updates clock[0] from time.monotonic(). | Evaluated in test_stale_boundaries_follow_the_stage11_thresholds; state changes may affect later calls. | clock[0] |
| 213 | assert _permissions(s)["movement"] == (True, None) | Assertion | Checks _permissions(s)['movement'] == (True, None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | def test_recovery_connected_stale_reconnecting_connected(monkeypatch): | Function definition | Binds test_recovery_connected_stale_reconnecting_connected with arguments monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_recovery_connected_stale_reconnecting_connected |
| 217 | with Sim() as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 218 | assert _permissions(s)["movement"] == (True, None) | Assertion | Checks _permissions(s)['movement'] == (True, None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 219 | _age(s.feed, 5.0) | Function or method call | Applies _age to s.feed, 5.0. | Runs when test_recovery_connected_stale_reconnecting_connected reaches the expression. | _age |
| 220 | assert _permissions(s)["movement"] == (True, None) | Assertion | Checks _permissions(s)['movement'] == (True, None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 221 | _force(s, monkeypatch, C.RECONNECTING)  # no adapter reports RECONNECTING today: forced on the hops | Function or method call | Applies _force to s, monkeypatch, C.RECONNECTING. | Runs when test_recovery_connected_stale_reconnecting_connected reaches the expression. | _force |
| 222 | assert _permissions(s)["movement"] == (False, "reconnecting") and _permissions(s)["stop"] == (True, None) | Assertion | Checks _permissions(s)['movement'] == (False, 'reconnecting') and _permissions(s)['stop'] == (True, None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 223 | monkeypatch.undo() | Function or method call | Applies monkeypatch.undo to the configured arguments. | Runs when test_recovery_connected_stale_reconnecting_connected reaches the expression. | monkeypatch.undo |
| 224 | s.feed.robot_live() | Function or method call | Applies s.feed.robot_live to the configured arguments. | Runs when test_recovery_connected_stale_reconnecting_connected reaches the expression. | s.feed.robot_live |
| 225 | assert _permissions(s)["movement"] == (True, None) | Assertion | Checks _permissions(s)['movement'] == (True, None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | def test_error_and_degraded_links_from_the_ros_hop(): | Function definition | Binds test_error_and_degraded_links_from_the_ros_hop with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_error_and_degraded_links_from_the_ros_hop |
| 229 | with Sim() as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 230 | for state, reason in (("ERROR", "connection_error"), ("DEGRADED", "command_path_degraded"), ("DISCONNECTED", "robot_offline")): | Iteration | Binds (state, reason) for members of (('ERROR', 'connection_error'), ('DEGRADED', 'command_path_degraded'), ('DISCONNECTED', 'robot_offline')). | Repeats the enclosed operations in test_error_and_degraded_links_from_the_ros_hop. | Loop body |
| 231 | s.feed.link = s.feed.link.model_copy(update={"state": state}) | Assignment / annotation | Updates s.feed.link from s.feed.link.model_copy(update={'state': state}). | Evaluated in test_error_and_degraded_links_from_the_ros_hop; state changes may affect later calls. | s.feed.link |
| 232 | assert _permissions(s)["movement"] == (False, reason), state | Assertion | Checks _permissions(s)['movement'] == (False, reason). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 233 | assert _permissions(s)["software"] == (True, None) | Assertion | Checks _permissions(s)['software'] == (True, None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | # ---- cross-robot ------------------------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | def test_a_command_is_judged_only_by_its_own_robots_state(monkeypatch): | Function definition | Binds test_a_command_is_judged_only_by_its_own_robots_state with arguments monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_a_command_is_judged_only_by_its_own_robots_state |
| 240 | with Sim(unitree_selectable=True) as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 241 | unitree = s.app.state.services.registry.adapter("unitree_r1") | Assignment / annotation | Updates unitree from s.app.state.services.registry.adapter('unitree_r1'). | Evaluated in test_a_command_is_judged_only_by_its_own_robots_state; state changes may affect later calls. | unitree |
| 242 | calls = [] | Assignment / annotation | Updates calls from []. | Evaluated in test_a_command_is_judged_only_by_its_own_robots_state; state changes may affect later calls. | calls |
| 243 | original = unitree.runtime_evidence | Assignment / annotation | Updates original from unitree.runtime_evidence. | Evaluated in test_a_command_is_judged_only_by_its_own_robots_state; state changes may affect later calls. | original |
| 244 | monkeypatch.setattr(unitree, "runtime_evidence", lambda: calls.append(1) or original()) | Function or method call | Applies monkeypatch.setattr to unitree, 'runtime_evidence', lambda: calls.append(1) or original(). | Runs when test_a_command_is_judged_only_by_its_own_robots_state reaches the expression. | monkeypatch.setattr |
| 245 | assert s.client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.05}).status_code == 200 | Assertion | Checks s.client.post('/api/robots/booster_t2/teleop/cmd-vel', json={'vx': 0.05}).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 246 | assert calls == []  # Unitree's state is never consulted for a Booster command | Assertion | Checks calls == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 247 | manager = s.app.state.services.runtime_manager | Assignment / annotation | Updates manager from s.app.state.services.runtime_manager. | Evaluated in test_a_command_is_judged_only_by_its_own_robots_state; state changes may affect later calls. | manager |
| 248 | # Unitree's own (unloaded) runtime decides its movement, whatever Booster's state. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 249 | block = manager.command_block("unitree_r1", "physical", K.MOVEMENT) | Assignment / annotation | Updates block from manager.command_block('unitree_r1', 'physical', K.MOVEMENT). | Evaluated in test_a_command_is_judged_only_by_its_own_robots_state; state changes may affect later calls. | block |
| 250 | assert block.details["reason"] == "runtime_unavailable" and block.robot_id == "unitree_r1" | Assertion | Checks block.details['reason'] == 'runtime_unavailable' and block.robot_id == 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 251 | assert manager.command_block("unitree_r1", "dry run", K.SOFTWARE) is None | Assertion | Checks manager.command_block('unitree_r1', 'dry run', K.SOFTWARE) is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | # ---- failure injection ------------------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 255 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 256 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 257 | def test_no_command_escapes_injected_failures(monkeypatch): | Function definition | Binds test_no_command_escapes_injected_failures with arguments monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_no_command_escapes_injected_failures |
| 258 | with Sim("unavailable") as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 259 | assert _error(s.post(request_id="u"), "RUNTIME_UNAVAILABLE")["details"]["reason"] == "action_interface_unavailable" | Assertion | Checks _error(s.post(request_id='u'), 'RUNTIME_UNAVAILABLE')['details']['reason'] == 'action_interface_unavailable'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 260 | for link, runtime in ((C.ERROR, R.RUNNING), (C.STALE, R.RUNNING), (C.CONNECTED, R.FAILED)): | Iteration | Binds (link, runtime) for members of ((C.ERROR, R.RUNNING), (C.STALE, R.RUNNING), (C.CONNECTED, R.FAILED)). | Repeats the enclosed operations in test_no_command_escapes_injected_failures. | Loop body |
| 261 | _force(s, monkeypatch, link, runtime) | Function or method call | Applies _force to s, monkeypatch, link, runtime. | Runs when test_no_command_escapes_injected_failures reaches the expression. | _force |
| 262 | for name in ("teleop movement", "physical"): | Iteration | Binds name for members of ('teleop movement', 'physical'). | Repeats the enclosed operations in test_no_command_escapes_injected_failures. | Loop body |
| 263 | assert _commands(s, 0)[name][1].status_code == 503, (name, link, runtime) | Assertion | Checks _commands(s, 0)[name][1].status_code == 503. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 264 | # Only STOP reached ROS (zero velocity, releases): no movement escaped. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 265 | assert all(p in (("cmd_vel", 0.0, 0.0, 0.0), ("deadman", False), ("execute", False)) for p in s.feed.published) | Assertion | Checks all((p in (('cmd_vel', 0.0, 0.0, 0.0), ('deadman', False), ('execute', False)) for p in s.feed.published)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 266 | assert s.backend.starts == [] | Assertion | Checks s.backend.starts == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | def test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process(): | Function definition | Binds test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process |
| 270 | """Software modes no longer need Unitree's runtime; its own gate (enabled / initialized / armed) still decides.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 271 | code = ( | Assignment / annotation | Updates code from "import sys, json; sys.path.insert(0, %r)\\nfrom fastapi.testclient import TestClient\\nfrom app.config.settings import Settings\\nfrom app.main import create_app…. | Evaluated in test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process; state changes may affect later calls. | code |
| 272 | "import sys, json; sys.path.insert(0, %r)\\n" | Statement / continuation | Contributes "import sys, json; sys.path.insert(0, %r)\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process; effects depend on adjacent lines. | Enclosing construct |
| 273 | "from fastapi.testclient import TestClient\\n" | Statement / continuation | Contributes "from fastapi.testclient import TestClient\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process; effects depend on adjacent lines. | Enclosing construct |
| 274 | "from app.config.settings import Settings\\n" | Statement / continuation | Contributes "from app.config.settings import Settings\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process; effects depend on adjacent lines. | Enclosing construct |
| 275 | "from app.main import create_app\\n" | Statement / continuation | Contributes "from app.main import create_app\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process; effects depend on adjacent lines. | Enclosing construct |
| 276 | "from app.robots.booster_t2 import BoosterT2Adapter\\n" | Statement / continuation | Contributes "from app.robots.booster_t2 import BoosterT2Adapter\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process; effects depend on adjacent lines. | Enclosing construct |
| 277 | "from app.robots.registry import RobotRegistry\\n" | Statement / continuation | Contributes "from app.robots.registry import RobotRegistry\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process; effects depend on adjacent lines. | Enclosing construct |
| 278 | "from app.robots.unitree_r1 import UnitreeR1Adapter\\n" | Statement / continuation | Contributes "from app.robots.unitree_r1 import UnitreeR1Adapter\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process; effects depend on adjacent lines. | Enclosing construct |
| 279 | "from app.robots.unitree_r1.simulation import UnitreeSimulationConfig\\n" | Statement / continuation | Contributes "from app.robots.unitree_r1.simulation import UnitreeSimulationConfig\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process; effects depend on adjacent lines. | Enclosing construct |
| 280 | "from tests.conftest import LOCAL, FakeRosFeed\\n" | Statement / continuation | Contributes "from tests.conftest import LOCAL, FakeRosFeed\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process; effects depend on adjacent lines. | Enclosing construct |
| 281 | "out = {}\\n" | Statement / continuation | Contributes "out = {}\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process; effects depend on adjacent lines. | Enclosing construct |
| 282 | "for session in ('disabled', 'armed'):\\n" | Statement / continuation | Contributes "for session in ('disabled', 'armed'):\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process; effects depend on adjacent lines. | Enclosing construct |
| 283 | "    u = UnitreeR1Adapter(simulation=UnitreeSimulationConfig(session=session, posture='DAMP'))\\n" | Statement / continuation | Contributes " u = UnitreeR1Adapter(simulation=UnitreeSimulationConfig(session=session, posture='DAMP'))\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process; effects depend on adjacent lines. | Enclosing construct |
| 284 | "    app = create_app(Settings(mock_mode=False), feed=FakeRosFeed().robot_live(), run_background=False,\\n" | Statement / continuation | Contributes " app = create_app(Settings(mock_mode=False), feed=FakeRosFeed().robot_live(), run_background=False,\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process; effects depend on adjacent lines. | Enclosing construct |
| 285 | "                     registry=RobotRegistry([BoosterT2Adapter(), u]))\\n" | Statement / continuation | Contributes " registry=RobotRegistry([BoosterT2Adapter(), u]))\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process; effects depend on adjacent lines. | Enclosing construct |
| 286 | "    with TestClient(app, **LOCAL) as c:\\n" | Statement / continuation | Contributes " with TestClient(app, **LOCAL) as c:\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process; effects depend on adjacent lines. | Enclosing construct |
| 287 | "        c.post('/api/robots/active/unitree_r1')\\n" | Statement / continuation | Contributes " c.post('/api/robots/active/unitree_r1')\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process; effects depend on adjacent lines. | Enclosing construct |
| 288 | "        r = c.post('/api/robots/unitree_r1/motions/stance/request', json={'mode': 'simulate'}).json()\\n" | Statement / continuation | Contributes " r = c.post('/api/robots/unitree_r1/motions/stance/request', json={'mode': 'simulate'}).json()\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process; effects depend on adjacent lines. | Enclosing construct |
| 289 | "        p = c.post('/api/robots/unitree_r1/motions/stance/request', json={'mode': 'physical'}).json()\\n" | Statement / continuation | Contributes " p = c.post('/api/robots/unitree_r1/motions/stance/request', json={'mode': 'physical'}).json()\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process; effects depend on adjacent lines. | Enclosing construct |
| 290 | "        out[session] = [r['state'], r['message'], p['detail']['details']['reason']]\\n" | Statement / continuation | Contributes " out[session] = [r['state'], r['message'], p['detail']['details']['reason']]\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process; effects depend on adjacent lines. | Enclosing construct |
| 291 | "print(json.dumps(out))" % str(BACKEND) | Function or method call | Applies str to BACKEND. | Runs when test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process reaches the expression. | str |
| 292 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 293 | run = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, cwd=BACKEND, timeout=180) | API call | Invokes subprocess.run with the resolved arguments. | [sys.executable, '-c', code], capture_output=True, text=True, cwd=BACKEND, timeout=180. Runs in test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process. | subprocess.run |
| 294 | assert run.returncode == 0, run.stderr[-2000:] | Assertion | Checks run.returncode == 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 295 | out = json.loads(run.stdout.strip().splitlines()[-1]) | Assignment / annotation | Updates out from json.loads(run.stdout.strip().splitlines()[-1]). | Evaluated in test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process; state changes may affect later calls. | out |
| 296 | assert out["disabled"][0] == "REJECTED" and "enable_commands=False" in out["disabled"][1] | Assertion | Checks out['disabled'][0] == 'REJECTED' and 'enable_commands=False' in out['disabled'][1]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 297 | assert out["armed"][0] == "ACKNOWLEDGED" | Assertion | Checks out['armed'][0] == 'ACKNOWLEDGED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 298 | assert out["disabled"][2] == out["armed"][2] == "runtime_unavailable"  # physical: Unitree's runtime is not running | Assertion | Checks out['disabled'][2] == out['armed'][2] == 'runtime_unavailable'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 299 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 300 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 301 | def test_unitree_simulation_coexists_with_rclpy_in_one_process(): | Function definition | Binds test_unitree_simulation_coexists_with_rclpy_in_one_process with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_simulation_coexists_with_rclpy_in_one_process |
| 302 | pytest.importorskip("rclpy") | Function or method call | Applies pytest.importorskip to 'rclpy'. | Runs when test_unitree_simulation_coexists_with_rclpy_in_one_process reaches the expression. | pytest.importorskip |
| 303 | code = ( | Assignment / annotation | Updates code from "import sys; sys.path.insert(0, %r)\\nimport rclpy; rclpy.init(); node = rclpy.create_node('coexist_probe')\\nfrom app.robots.unitree_r1.runtime import UnitreeR1…. | Evaluated in test_unitree_simulation_coexists_with_rclpy_in_one_process; state changes may affect later calls. | code |
| 304 | "import sys; sys.path.insert(0, %r)\\n" | Statement / continuation | Contributes "import sys; sys.path.insert(0, %r)\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_simulation_coexists_with_rclpy_in_one_process; effects depend on adjacent lines. | Enclosing construct |
| 305 | "import rclpy; rclpy.init(); node = rclpy.create_node('coexist_probe')\\n" | Statement / continuation | Contributes "import rclpy; rclpy.init(); node = rclpy.create_node('coexist_probe')\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_simulation_coexists_with_rclpy_in_one_process; effects depend on adjacent lines. | Enclosing construct |
| 306 | "from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig\\n" | Statement / continuation | Contributes "from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_simulation_coexists_with_rclpy_in_one_process; effects depend on adjacent lines. | Enclosing construct |
| 307 | "from app.robots.unitree_r1.simulation import SimulatedR1Rpc, UnitreeSimulationConfig, build_simulated_manager\\n" | Statement / continuation | Contributes "from app.robots.unitree_r1.simulation import SimulatedR1Rpc, UnitreeSimulationConfig, build_simulated_manager\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_simulation_coexists_with_rclpy_in_one_process; effects depend on adjacent lines. | Enclosing construct |
| 308 | "m = build_simulated_manager(str(UnitreeR1RuntimeConfig().source_dir), UnitreeSimulationConfig(session='armed', posture='DAMP'), SimulatedR1Rpc())\\n" | Statement / continuation | Contributes "m = build_simulated_manager(str(UnitreeR1RuntimeConfig().source_dir), UnitreeSimulationConfig(session='armed', posture='DAMP'), SimulatedR1Rpc())\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_simulation_coexists_with_rclpy_in_one_process; effects depend on adjacent lines. | Enclosing construct |
| 309 | "print(m.execute('stance')); node.destroy_node(); rclpy.shutdown()" % str(BACKEND) | Function or method call | Applies str to BACKEND. | Runs when test_unitree_simulation_coexists_with_rclpy_in_one_process reaches the expression. | str |
| 310 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 311 | run = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, cwd=BACKEND, timeout=180) | API call | Invokes subprocess.run with the resolved arguments. | [sys.executable, '-c', code], capture_output=True, text=True, cwd=BACKEND, timeout=180. Runs in test_unitree_simulation_coexists_with_rclpy_in_one_process. | subprocess.run |
| 312 | assert run.returncode == 0 and run.stdout.strip().endswith("0"), run.stderr[-2000:] | Assertion | Checks run.returncode == 0 and run.stdout.strip().endswith('0'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 313 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 314 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 315 | # ---- snapshot and architecture ------------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 316 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 317 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 318 | def test_the_runtime_snapshot_reports_one_permission_per_kind(): | Function definition | Binds test_the_runtime_snapshot_reports_one_permission_per_kind with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_runtime_snapshot_reports_one_permission_per_kind |
| 319 | with Sim() as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 320 | snap = s.client.get("/api/robots/booster_t2/runtime").json() | Assignment / annotation | Updates snap from s.client.get('/api/robots/booster_t2/runtime').json(). | Evaluated in test_the_runtime_snapshot_reports_one_permission_per_kind; state changes may affect later calls. | snap |
| 321 | assert [p["kind"] for p in snap["command_permissions"]] == ["movement", "stop", "software"] | Assertion | Checks [p['kind'] for p in snap['command_permissions']] == ['movement', 'stop', 'software']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 322 | assert snap["commands_enabled"] is snap["command_permissions"][0]["allowed"] | Assertion | Checks snap['commands_enabled'] is snap['command_permissions'][0]['allowed']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 323 | unitree = s.client.get("/api/robots/unitree_r1/runtime").json()["command_permissions"] | Assignment / annotation | Updates unitree from s.client.get('/api/robots/unitree_r1/runtime').json()['command_permissions']. | Evaluated in test_the_runtime_snapshot_reports_one_permission_per_kind; state changes may affect later calls. | unitree |
| 324 | assert {p["kind"]: p["reason"] for p in unitree} == {"movement": "commands_disabled", "stop": "commands_disabled", "software": "commands_disabled"} | Assertion | Checks {p['kind']: p['reason'] for p in unitree} == {'movement': 'commands_disabled', 'stop': 'commands_disabled', 'software': 'commands_disabled'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 325 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 326 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 327 | COMMAND_PATHS = { | Assignment / annotation | Updates COMMAND_PATHS from {'robots/booster_t2/teleop_service.py': ('cmd_vel', 'deadman', 'execute_request', 'stop'), 'robots/booster_t2/motion_service.py': ('request',), 'robots/unitree…. | Evaluated in module / file scope; state changes may affect later calls. | COMMAND_PATHS |
| 328 | "robots/booster_t2/teleop_service.py": ("cmd_vel", "deadman", "execute_request", "stop"), | Statement / continuation | Contributes "robots/booster_t2/teleop_service.py": ("cmd_vel", "deadman", "execute_request", "stop"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 329 | "robots/booster_t2/motion_service.py": ("request",), | Statement / continuation | Contributes "robots/booster_t2/motion_service.py": ("request",), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 330 | "robots/unitree_r1/motions.py": ("request",), | Statement / continuation | Contributes "robots/unitree_r1/motions.py": ("request",), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 331 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 332 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 333 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 334 | def test_every_command_path_goes_through_the_guard_with_an_explicit_kind(): | Function definition | Binds test_every_command_path_goes_through_the_guard_with_an_explicit_kind with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_every_command_path_goes_through_the_guard_with_an_explicit_kind |
| 335 | for module, methods in COMMAND_PATHS.items(): | Iteration | Binds (module, methods) for members of COMMAND_PATHS.items(). | Repeats the enclosed operations in test_every_command_path_goes_through_the_guard_with_an_explicit_kind. | Loop body |
| 336 | tree = ast.parse((APP / module).read_text()) | API call | Invokes (APP / module).read_text with the resolved arguments. | (APP / module).read_text. Runs in test_every_command_path_goes_through_the_guard_with_an_explicit_kind. | (APP / module).read_text |
| 337 | functions = {n.name: n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)} | Assignment / annotation | Updates functions from {n.name: n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}. | Evaluated in test_every_command_path_goes_through_the_guard_with_an_explicit_kind; state changes may affect later calls. | functions |
| 338 | guard_calls = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, "id", None) == "ensure_command_target"] | Assignment / annotation | Updates guard_calls from [n for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, 'id', None) == 'ensure_command_target']. | Evaluated in test_every_command_path_goes_through_the_guard_with_an_explicit_kind; state changes may affect later calls. | guard_calls |
| 339 | assert guard_calls and all(len(c.args) == 4 for c in guard_calls), module  # target, robot, command, kind | Assertion | Checks guard_calls and all((len(c.args) == 4 for c in guard_calls)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 340 | for name in methods: | Iteration | Binds name for members of methods. | Repeats the enclosed operations in test_every_command_path_goes_through_the_guard_with_an_explicit_kind. | Loop body |
| 341 | body = ast.unparse(functions[name]) | Assignment / annotation | Updates body from ast.unparse(functions[name]). | Evaluated in test_every_command_path_goes_through_the_guard_with_an_explicit_kind; state changes may affect later calls. | body |
| 342 | assert "ensure_command_target" in body or "self._guard(" in body, (module, name) | Assertion | Checks 'ensure_command_target' in body or 'self._guard(' in body. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 343 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 344 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 345 | def test_no_command_path_decides_on_connection_states_itself(): | Function definition | Binds test_no_command_path_decides_on_connection_states_itself with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_no_command_path_decides_on_connection_states_itself |
| 346 | """Only the policy (and the evidence / health that report states) compare connection states.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 347 | # safety_service (Stage 24) only maps states to display statuses; it decides no command. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 348 | allowed = {"services/command_policy.py", "services/runtime_manager.py", "services/health_service.py", "robots/base.py", | Assignment / annotation | Updates allowed from {'services/command_policy.py', 'services/runtime_manager.py', 'services/health_service.py', 'robots/base.py', 'services/safety_service.py', 'models/runtime.py'…. | Evaluated in test_no_command_path_decides_on_connection_states_itself; state changes may affect later calls. | allowed |
| 349 | "services/safety_service.py", | Statement / continuation | Contributes "services/safety_service.py", to the surrounding expression, declaration or configuration. | Interpreted in test_no_command_path_decides_on_connection_states_itself; effects depend on adjacent lines. | Enclosing construct |
| 350 | "models/runtime.py", "models/health.py", "robots/booster_t2/evidence.py", "robots/unitree_r1/lifecycle.py"} | Statement / continuation | Contributes "models/runtime.py", "models/health.py", "robots/booster_t2/evidence.py", "robots/unitree_r1/lifecycle.py"} to the surrounding expression, declaration or configuration. | Interpreted in test_no_command_path_decides_on_connection_states_itself; effects depend on adjacent lines. | Enclosing construct |
| 351 | for path in sorted(APP.rglob("*.py")): | Iteration | Binds path for members of sorted(APP.rglob('*.py')). | Repeats the enclosed operations in test_no_command_path_decides_on_connection_states_itself. | Loop body |
| 352 | rel = path.relative_to(APP).as_posix() | Assignment / annotation | Updates rel from path.relative_to(APP).as_posix(). | Evaluated in test_no_command_path_decides_on_connection_states_itself; state changes may affect later calls. | rel |
| 353 | if rel in allowed: | Conditional | Checks rel in allowed. | Only the matching branch executes in test_no_command_path_decides_on_connection_states_itself. | Branch body |
| 354 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in test_no_command_path_decides_on_connection_states_itself; effects depend on adjacent lines. | Enclosing construct |
| 355 | tree = ast.parse(path.read_text()) | API call | Invokes path.read_text with the resolved arguments. | path.read_text. Runs in test_no_command_path_decides_on_connection_states_itself. | path.read_text |
| 356 | uses = [ast.unparse(n) for n in ast.walk(tree) if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) | Assignment / annotation | Updates uses from [ast.unparse(n) for n in ast.walk(tree) if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and (n.value.id == 'ConnectionState') and (n.attr in …. | Evaluated in test_no_command_path_decides_on_connection_states_itself; state changes may affect later calls. | uses |
| 357 | and n.value.id == "ConnectionState" and n.attr in {"OFFLINE", "STALE", "ERROR", "CONNECTING", "RECONNECTING", "DEGRADED"}] | Statement / continuation | Contributes and n.value.id == "ConnectionState" and n.attr in {"OFFLINE", "STALE", "ERROR", "CONNECTING", "RECONNECTING", "DEGRADED"}] to the surrounding expression, declaration or configuration. | Interpreted in test_no_command_path_decides_on_connection_states_itself; effects depend on adjacent lines. | Enclosing construct |
| 358 | assert uses == [], (rel, uses) | Assertion | Checks uses == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 359 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 360 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 361 | def test_the_manager_delegates_to_the_policy(): | Function definition | Binds test_the_manager_delegates_to_the_policy with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_manager_delegates_to_the_policy |
| 362 | tree = ast.parse((APP / "services" / "runtime_manager.py").read_text()) | API call | Invokes (APP / 'services' / 'runtime_manager.py').read_text with the resolved arguments. | (APP / 'services' / 'runtime_manager.py').read_text. Runs in test_the_manager_delegates_to_the_policy. | (APP / 'services' / 'runtime_manager.py').read_text |
| 363 | block = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "_lifecycle_block") | Assignment / annotation | Updates block from next((n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == '_lifecycle_block')). | Evaluated in test_the_manager_delegates_to_the_policy; state changes may affect later calls. | block |
| 364 | assert "command_refusal(" in ast.unparse(block) | Assertion | Checks 'command_refusal(' in ast.unparse(block). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 365 | assert "_TRANSITIONAL_LINKS" not in (APP / "services" / "runtime_manager.py").read_text() | API call | Invokes (APP / 'services' / 'runtime_manager.py').read_text with the resolved arguments. | (APP / 'services' / 'runtime_manager.py').read_text. Runs in test_the_manager_delegates_to_the_policy. | (APP / 'services' / 'runtime_manager.py').read_text |

<a id="f-14d35e15cdc0cb"></a>

#### 10.402 Booster_T2/dashboard/backend/tests/test_command_target_guard.py

- Package and format — · python · test/development. 128 lines.
- Role Stage 05.05: command target isolation (gap G23)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/models/api.py](part_036.md#f-6852b624744493), [Booster_T2/dashboard/backend/app/robots/booster_t2/teleop_service.py](part_039.md#f-bc0c236ff9ecd0), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/services/command_guard.py](part_041.md#f-54565e7aca8f78), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90).
- Referenced by No incoming static filename match.
- Definitions _first_action L30, test_booster_teleop_unchanged_when_booster_is_active L37, test_booster_motion_dry_run_unchanged_when_booster_is_active L48, test_teleop_mismatch_is_rejected_without_side_effects L59, test_motion_mismatch_is_rejected_without_side_effects L70, test_rejection_is_logged_and_reads_still_work L79, test_rejection_does_not_change_the_active_robot L87, test_guard_runs_in_the_service_before_publishing L99, test_deadman_lease_release_is_not_blocked_by_the_guard L109, test_guard_paths_load_no_robot_runtime_or_sdk L121.

**Original source with line numbers**

```python
    1  """Stage 05.05: command target isolation (gap G23).
    2  
    3  A command path serves one robot. While another robot is active, its commands
    4  are refused with 409 before any side effect: nothing is published, no motion
    5  is validated or recorded, the active robot is unchanged, and no runtime or
    6  SDK is loaded. The mismatch is produced with a test-only active-robot source
    7  (conftest.FixedActiveRegistry); the real registry still refuses Unitree R1.
    8  """
    9  
   10  import sys
   11  
   12  import pytest
   13  
   14  from app.config.settings import Settings
   15  from app.models.api import CmdVelRequest
   16  from app.robots.registry import RobotRegistry
   17  from app.services.command_guard import MISMATCH_CODE, CommandTargetMismatch
   18  from app.services.log_service import LogService
   19  from app.robots.booster_t2.teleop_service import TeleopService
   20  from tests.conftest import FakeRosFeed, FixedActiveRegistry
   21  
   22  TELEOP_COMMANDS = [
   23      ("/api/teleop/cmd-vel", {"vx": 0.1, "vy": 0.0, "vyaw": 0.0}),
   24      ("/api/teleop/deadman", {"held": True}),
   25      ("/api/teleop/execute-request", {"requested": True}),
   26      ("/api/teleop/stop", None),
   27  ]
   28  
   29  
   30  def _first_action(client) -> str:
   31      return client.get("/api/motions/catalog").json()["actions"][0]["id"]
   32  
   33  
   34  # ---- Booster active: unchanged behaviour -------------------------------------------------
   35  
   36  
   37  def test_booster_teleop_unchanged_when_booster_is_active(live_ros_client, ros_feed):
   38      assert live_ros_client.app.state.services.registry.active().id == "booster_t2"
   39      for path, body in TELEOP_COMMANDS:
   40          response = live_ros_client.post(path, json=body) if body else live_ros_client.post(path)
   41          assert response.status_code == 200, path
   42          assert response.json()["forwarded"] is True
   43      assert [p[0] for p in ros_feed.published] == [
   44          "cmd_vel", "deadman", "execute", "cmd_vel", "deadman", "execute",
   45      ]
   46  
   47  
   48  def test_booster_motion_dry_run_unchanged_when_booster_is_active(ros_client):
   49      action = _first_action(ros_client)
   50      response = ros_client.post(f"/api/motions/{action}/request", json={"mode": "dry_run"})
   51      assert response.status_code == 200
   52      assert len(ros_client.get("/api/motions/log").json()) == 1
   53  
   54  
   55  # ---- active robot != command robot ----------------------------------------------------------
   56  
   57  
   58  @pytest.mark.parametrize("path,body", TELEOP_COMMANDS)
   59  def test_teleop_mismatch_is_rejected_without_side_effects(mismatch_client, mismatch_feed, path, body):
   60      response = mismatch_client.post(path, json=body) if body else mismatch_client.post(path)
   61      assert response.status_code == 409
   62      detail = response.json()["detail"]
   63      assert detail["code"] == MISMATCH_CODE
   64      assert detail["robot_id"] == "booster_t2"  # the command's robot (Stage 06 error body)
   65      assert detail["details"]["active_robot_id"] == "unitree_r1"
   66      assert detail["details"]["command_robot_id"] == "booster_t2"
   67      assert mismatch_feed.published == []
   68  
   69  
   70  def test_motion_mismatch_is_rejected_without_side_effects(mismatch_client):
   71      action = _first_action(mismatch_client)
   72      for mode in ("dry_run", "simulate", "physical"):
   73          response = mismatch_client.post(f"/api/motions/{action}/request", json={"mode": mode})
   74          assert response.status_code == 409
   75          assert response.json()["detail"]["code"] == MISMATCH_CODE
   76      assert mismatch_client.get("/api/motions/log").json() == []
   77  
   78  
   79  def test_rejection_is_logged_and_reads_still_work(mismatch_client):
   80      mismatch_client.post("/api/teleop/stop")
   81      logs = mismatch_client.get("/api/logs", params={"search": "refused"}).json()
   82      assert any("unitree_r1" in e["message"] and "booster_t2" in e["message"] for e in logs)
   83      assert mismatch_client.get("/api/motions/catalog").status_code == 200
   84      assert mismatch_client.get("/api/teleop/status").status_code == 200
   85  
   86  
   87  def test_rejection_does_not_change_the_active_robot(mismatch_client):
   88      registry = mismatch_client.app.state.services.registry
   89      before = registry.active().id
   90      mismatch_client.post("/api/teleop/cmd-vel", json={"vx": 0.1})
   91      mismatch_client.post(f"/api/motions/{_first_action(mismatch_client)}/request", json={"mode": "dry_run"})
   92      assert registry.active().id == before == "unitree_r1"
   93      # A real registry selects Unitree R1 since Stage 19 (motions path); selection is metadata only.
   94      real = RobotRegistry()
   95      assert real.select("booster_t2").id == "booster_t2"
   96      assert real.select("unitree_r1").id == "unitree_r1"
   97  
   98  
   99  def test_guard_runs_in_the_service_before_publishing():
  100      feed = FakeRosFeed()
  101      service = TeleopService(Settings(mock_mode=False), feed, LogService(50), FixedActiveRegistry("unitree_r1"))
  102      with pytest.raises(CommandTargetMismatch):
  103          service.cmd_vel(CmdVelRequest(vx=0.1))
  104      with pytest.raises(CommandTargetMismatch):
  105          service.stop()
  106      assert feed.published == []
  107  
  108  
  109  def test_deadman_lease_release_is_not_blocked_by_the_guard():
  110      """The lease is a safety release, not an operator command."""
  111      feed = FakeRosFeed()
  112      settings = Settings(mock_mode=False)
  113      service = TeleopService(settings, feed, LogService(50), FixedActiveRegistry("booster_t2"))
  114      service.deadman(True)
  115      service._registry = FixedActiveRegistry("unitree_r1")  # robot changed mid-session
  116      service._deadman_refreshed = 0.0  # lease long expired
  117      service.enforce_deadman_lease()
  118      assert feed.published[-1] == ("deadman", False)
  119  
  120  
  121  def test_guard_paths_load_no_robot_runtime_or_sdk(mismatch_client):
  122      for path, body in TELEOP_COMMANDS:
  123          mismatch_client.post(path, json=body) if body else mismatch_client.post(path)
  124      unitree = mismatch_client.app.state.services.registry.adapter("unitree_r1")
  125      assert unitree.runtime_loaded is False
  126      assert unitree.command_execution_enabled is False
  127      assert "unitree_r1.robot" not in sys.modules
  128      assert not any(m.split(".")[0] == "unitree_sdk2py" for m in sys.modules)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 05.05: command target isolation (gap G23). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | A command path serves one robot. While another robot is active, its commands | Statement / continuation | Contributes A command path serves one robot. While another robot is active, its commands to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | are refused with 409 before any side effect: nothing is published, no motion | Statement / continuation | Contributes are refused with 409 before any side effect: nothing is published, no motion to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | is validated or recorded, the active robot is unchanged, and no runtime or | Statement / continuation | Contributes is validated or recorded, the active robot is unchanged, and no runtime or to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | SDK is loaded. The mismatch is produced with a test-only active-robot source | Statement / continuation | Contributes SDK is loaded. The mismatch is produced with a test-only active-robot source to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | (conftest.FixedActiveRegistry); the real registry still refuses Unitree R1. | Statement / continuation | Contributes (conftest.FixedActiveRegistry); the real registry still refuses Unitree R1. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from app.models.api import CmdVelRequest | Python import | from app.models.api import CmdVelRequest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.services.command_guard import MISMATCH_CODE, CommandTargetMismatch | Python import | from app.services.command_guard import MISMATCH_CODE, CommandTargetMismatch | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.robots.booster_t2.teleop_service import TeleopService | Python import | from app.robots.booster_t2.teleop_service import TeleopService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from tests.conftest import FakeRosFeed, FixedActiveRegistry | Python import | from tests.conftest import FakeRosFeed, FixedActiveRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | TELEOP_COMMANDS = [ | Assignment / annotation | Updates TELEOP_COMMANDS from [('/api/teleop/cmd-vel', {'vx': 0.1, 'vy': 0.0, 'vyaw': 0.0}), ('/api/teleop/deadman', {'held': True}), ('/api/teleop/execute-request', {'requested': True}), (…. | Evaluated in module / file scope; state changes may affect later calls. | TELEOP_COMMANDS |
| 23 | ("/api/teleop/cmd-vel", {"vx": 0.1, "vy": 0.0, "vyaw": 0.0}), | Statement / continuation | Contributes ("/api/teleop/cmd-vel", {"vx": 0.1, "vy": 0.0, "vyaw": 0.0}), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | ("/api/teleop/deadman", {"held": True}), | Statement / continuation | Contributes ("/api/teleop/deadman", {"held": True}), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | ("/api/teleop/execute-request", {"requested": True}), | Statement / continuation | Contributes ("/api/teleop/execute-request", {"requested": True}), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | ("/api/teleop/stop", None), | Statement / continuation | Contributes ("/api/teleop/stop", None), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | def _first_action(client) -&gt; str: | Function definition | Binds _first_action with arguments client . | Defines the callable during module or class initialization; body runs on invocation. | _first_action |
| 31 | return client.get("/api/motions/catalog").json()["actions"][0]["id"] | Return | Exits with client.get('/api/motions/catalog').json()['actions'][0]['id']. | Control and any result return to the caller. | Caller |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | # ---- Booster active: unchanged behaviour ------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | def test_booster_teleop_unchanged_when_booster_is_active(live_ros_client, ros_feed): | Function definition | Binds test_booster_teleop_unchanged_when_booster_is_active with arguments live_ros_client, ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_teleop_unchanged_when_booster_is_active |
| 38 | assert live_ros_client.app.state.services.registry.active().id == "booster_t2" | Assertion | Checks live_ros_client.app.state.services.registry.active().id == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 39 | for path, body in TELEOP_COMMANDS: | Iteration | Binds (path, body) for members of TELEOP_COMMANDS. | Repeats the enclosed operations in test_booster_teleop_unchanged_when_booster_is_active. | Loop body |
| 40 | response = live_ros_client.post(path, json=body) if body else live_ros_client.post(path) | Assignment / annotation | Updates response from live_ros_client.post(path, json=body) if body else live_ros_client.post(path). | Evaluated in test_booster_teleop_unchanged_when_booster_is_active; state changes may affect later calls. | response |
| 41 | assert response.status_code == 200, path | Assertion | Checks response.status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 42 | assert response.json()["forwarded"] is True | Assertion | Checks response.json()['forwarded'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 43 | assert [p[0] for p in ros_feed.published] == [ | Assertion | Checks [p[0] for p in ros_feed.published] == ['cmd_vel', 'deadman', 'execute', 'cmd_vel', 'deadman', 'execute']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 44 | "cmd_vel", "deadman", "execute", "cmd_vel", "deadman", "execute", | Statement / continuation | Contributes "cmd_vel", "deadman", "execute", "cmd_vel", "deadman", "execute", to the surrounding expression, declaration or configuration. | Interpreted in test_booster_teleop_unchanged_when_booster_is_active; effects depend on adjacent lines. | Enclosing construct |
| 45 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | def test_booster_motion_dry_run_unchanged_when_booster_is_active(ros_client): | Function definition | Binds test_booster_motion_dry_run_unchanged_when_booster_is_active with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_motion_dry_run_unchanged_when_booster_is_active |
| 49 | action = _first_action(ros_client) | Assignment / annotation | Updates action from _first_action(ros_client). | Evaluated in test_booster_motion_dry_run_unchanged_when_booster_is_active; state changes may affect later calls. | action |
| 50 | response = ros_client.post(f"/api/motions/{action}/request", json={"mode": "dry_run"}) | Assignment / annotation | Updates response from ros_client.post(f'/api/motions/{action}/request', json={'mode': 'dry_run'}). | Evaluated in test_booster_motion_dry_run_unchanged_when_booster_is_active; state changes may affect later calls. | response |
| 51 | assert response.status_code == 200 | Assertion | Checks response.status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 52 | assert len(ros_client.get("/api/motions/log").json()) == 1 | Assertion | Checks len(ros_client.get('/api/motions/log').json()) == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | # ---- active robot != command robot ---------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | @pytest.mark.parametrize("path,body", TELEOP_COMMANDS) | Function or method call | Applies pytest.mark.parametrize to 'path,body', TELEOP_COMMANDS. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 59 | def test_teleop_mismatch_is_rejected_without_side_effects(mismatch_client, mismatch_feed, path, body): | Function definition | Binds test_teleop_mismatch_is_rejected_without_side_effects with arguments mismatch_client, mismatch_feed, path, body . | Defines the callable during module or class initialization; body runs on invocation. | test_teleop_mismatch_is_rejected_without_side_effects |
| 60 | response = mismatch_client.post(path, json=body) if body else mismatch_client.post(path) | Assignment / annotation | Updates response from mismatch_client.post(path, json=body) if body else mismatch_client.post(path). | Evaluated in test_teleop_mismatch_is_rejected_without_side_effects; state changes may affect later calls. | response |
| 61 | assert response.status_code == 409 | Assertion | Checks response.status_code == 409. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 62 | detail = response.json()["detail"] | Assignment / annotation | Updates detail from response.json()['detail']. | Evaluated in test_teleop_mismatch_is_rejected_without_side_effects; state changes may affect later calls. | detail |
| 63 | assert detail["code"] == MISMATCH_CODE | Assertion | Checks detail['code'] == MISMATCH_CODE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 64 | assert detail["robot_id"] == "booster_t2"  # the command's robot (Stage 06 error body) | Assertion | Checks detail['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 65 | assert detail["details"]["active_robot_id"] == "unitree_r1" | Assertion | Checks detail['details']['active_robot_id'] == 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 66 | assert detail["details"]["command_robot_id"] == "booster_t2" | Assertion | Checks detail['details']['command_robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 67 | assert mismatch_feed.published == [] | Assertion | Checks mismatch_feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | def test_motion_mismatch_is_rejected_without_side_effects(mismatch_client): | Function definition | Binds test_motion_mismatch_is_rejected_without_side_effects with arguments mismatch_client . | Defines the callable during module or class initialization; body runs on invocation. | test_motion_mismatch_is_rejected_without_side_effects |
| 71 | action = _first_action(mismatch_client) | Assignment / annotation | Updates action from _first_action(mismatch_client). | Evaluated in test_motion_mismatch_is_rejected_without_side_effects; state changes may affect later calls. | action |
| 72 | for mode in ("dry_run", "simulate", "physical"): | Iteration | Binds mode for members of ('dry_run', 'simulate', 'physical'). | Repeats the enclosed operations in test_motion_mismatch_is_rejected_without_side_effects. | Loop body |
| 73 | response = mismatch_client.post(f"/api/motions/{action}/request", json={"mode": mode}) | Assignment / annotation | Updates response from mismatch_client.post(f'/api/motions/{action}/request', json={'mode': mode}). | Evaluated in test_motion_mismatch_is_rejected_without_side_effects; state changes may affect later calls. | response |
| 74 | assert response.status_code == 409 | Assertion | Checks response.status_code == 409. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 75 | assert response.json()["detail"]["code"] == MISMATCH_CODE | Assertion | Checks response.json()['detail']['code'] == MISMATCH_CODE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 76 | assert mismatch_client.get("/api/motions/log").json() == [] | Assertion | Checks mismatch_client.get('/api/motions/log').json() == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | def test_rejection_is_logged_and_reads_still_work(mismatch_client): | Function definition | Binds test_rejection_is_logged_and_reads_still_work with arguments mismatch_client . | Defines the callable during module or class initialization; body runs on invocation. | test_rejection_is_logged_and_reads_still_work |
| 80 | mismatch_client.post("/api/teleop/stop") | Function or method call | Applies mismatch_client.post to '/api/teleop/stop'. | Runs when test_rejection_is_logged_and_reads_still_work reaches the expression. | mismatch_client.post |
| 81 | logs = mismatch_client.get("/api/logs", params={"search": "refused"}).json() | Assignment / annotation | Updates logs from mismatch_client.get('/api/logs', params={'search': 'refused'}).json(). | Evaluated in test_rejection_is_logged_and_reads_still_work; state changes may affect later calls. | logs |
| 82 | assert any("unitree_r1" in e["message"] and "booster_t2" in e["message"] for e in logs) | Assertion | Checks any(('unitree_r1' in e['message'] and 'booster_t2' in e['message'] for e in logs)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 83 | assert mismatch_client.get("/api/motions/catalog").status_code == 200 | Assertion | Checks mismatch_client.get('/api/motions/catalog').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 84 | assert mismatch_client.get("/api/teleop/status").status_code == 200 | Assertion | Checks mismatch_client.get('/api/teleop/status').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | def test_rejection_does_not_change_the_active_robot(mismatch_client): | Function definition | Binds test_rejection_does_not_change_the_active_robot with arguments mismatch_client . | Defines the callable during module or class initialization; body runs on invocation. | test_rejection_does_not_change_the_active_robot |
| 88 | registry = mismatch_client.app.state.services.registry | Assignment / annotation | Updates registry from mismatch_client.app.state.services.registry. | Evaluated in test_rejection_does_not_change_the_active_robot; state changes may affect later calls. | registry |
| 89 | before = registry.active().id | Assignment / annotation | Updates before from registry.active().id. | Evaluated in test_rejection_does_not_change_the_active_robot; state changes may affect later calls. | before |
| 90 | mismatch_client.post("/api/teleop/cmd-vel", json={"vx": 0.1}) | Function or method call | Applies mismatch_client.post to '/api/teleop/cmd-vel'. | Runs when test_rejection_does_not_change_the_active_robot reaches the expression. | mismatch_client.post |
| 91 | mismatch_client.post(f"/api/motions/{_first_action(mismatch_client)}/request", json={"mode": "dry_run"}) | Function or method call | Applies mismatch_client.post to f'/api/motions/{_first_action(mismatch_client)}/request'. | Runs when test_rejection_does_not_change_the_active_robot reaches the expression. | mismatch_client.post |
| 92 | assert registry.active().id == before == "unitree_r1" | Assertion | Checks registry.active().id == before == 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 93 | # A real registry selects Unitree R1 since Stage 19 (motions path); selection is metadata only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 94 | real = RobotRegistry() | Assignment / annotation | Updates real from RobotRegistry(). | Evaluated in test_rejection_does_not_change_the_active_robot; state changes may affect later calls. | real |
| 95 | assert real.select("booster_t2").id == "booster_t2" | Assertion | Checks real.select('booster_t2').id == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 96 | assert real.select("unitree_r1").id == "unitree_r1" | Assertion | Checks real.select('unitree_r1').id == 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | def test_guard_runs_in_the_service_before_publishing(): | Function definition | Binds test_guard_runs_in_the_service_before_publishing with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_guard_runs_in_the_service_before_publishing |
| 100 | feed = FakeRosFeed() | Assignment / annotation | Updates feed from FakeRosFeed(). | Evaluated in test_guard_runs_in_the_service_before_publishing; state changes may affect later calls. | feed |
| 101 | service = TeleopService(Settings(mock_mode=False), feed, LogService(50), FixedActiveRegistry("unitree_r1")) | Assignment / annotation | Updates service from TeleopService(Settings(mock_mode=False), feed, LogService(50), FixedActiveRegistry('unitree_r1')). | Evaluated in test_guard_runs_in_the_service_before_publishing; state changes may affect later calls. | service |
| 102 | with pytest.raises(CommandTargetMismatch): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 103 | service.cmd_vel(CmdVelRequest(vx=0.1)) | Function or method call | Applies service.cmd_vel to CmdVelRequest(vx=0.1). | Runs when test_guard_runs_in_the_service_before_publishing reaches the expression. | service.cmd_vel |
| 104 | with pytest.raises(CommandTargetMismatch): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 105 | service.stop() | Function or method call | Applies service.stop to the configured arguments. | Runs when test_guard_runs_in_the_service_before_publishing reaches the expression. | service.stop |
| 106 | assert feed.published == [] | Assertion | Checks feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | def test_deadman_lease_release_is_not_blocked_by_the_guard(): | Function definition | Binds test_deadman_lease_release_is_not_blocked_by_the_guard with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_deadman_lease_release_is_not_blocked_by_the_guard |
| 110 | """The lease is a safety release, not an operator command.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 111 | feed = FakeRosFeed() | Assignment / annotation | Updates feed from FakeRosFeed(). | Evaluated in test_deadman_lease_release_is_not_blocked_by_the_guard; state changes may affect later calls. | feed |
| 112 | settings = Settings(mock_mode=False) | Assignment / annotation | Updates settings from Settings(mock_mode=False). | Evaluated in test_deadman_lease_release_is_not_blocked_by_the_guard; state changes may affect later calls. | settings |
| 113 | service = TeleopService(settings, feed, LogService(50), FixedActiveRegistry("booster_t2")) | Assignment / annotation | Updates service from TeleopService(settings, feed, LogService(50), FixedActiveRegistry('booster_t2')). | Evaluated in test_deadman_lease_release_is_not_blocked_by_the_guard; state changes may affect later calls. | service |
| 114 | service.deadman(True) | Function or method call | Applies service.deadman to True. | Runs when test_deadman_lease_release_is_not_blocked_by_the_guard reaches the expression. | service.deadman |
| 115 | service._registry = FixedActiveRegistry("unitree_r1")  # robot changed mid-session | Assignment / annotation | Updates service._registry from FixedActiveRegistry('unitree_r1'). | Evaluated in test_deadman_lease_release_is_not_blocked_by_the_guard; state changes may affect later calls. | service._registry |
| 116 | service._deadman_refreshed = 0.0  # lease long expired | Assignment / annotation | Updates service._deadman_refreshed from 0.0. | Evaluated in test_deadman_lease_release_is_not_blocked_by_the_guard; state changes may affect later calls. | service._deadman_refreshed |
| 117 | service.enforce_deadman_lease() | Function or method call | Applies service.enforce_deadman_lease to the configured arguments. | Runs when test_deadman_lease_release_is_not_blocked_by_the_guard reaches the expression. | service.enforce_deadman_lease |
| 118 | assert feed.published[-1] == ("deadman", False) | Assertion | Checks feed.published[-1] == ('deadman', False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | def test_guard_paths_load_no_robot_runtime_or_sdk(mismatch_client): | Function definition | Binds test_guard_paths_load_no_robot_runtime_or_sdk with arguments mismatch_client . | Defines the callable during module or class initialization; body runs on invocation. | test_guard_paths_load_no_robot_runtime_or_sdk |
| 122 | for path, body in TELEOP_COMMANDS: | Iteration | Binds (path, body) for members of TELEOP_COMMANDS. | Repeats the enclosed operations in test_guard_paths_load_no_robot_runtime_or_sdk. | Loop body |
| 123 | mismatch_client.post(path, json=body) if body else mismatch_client.post(path) | Function or method call | Applies mismatch_client.post to path. | Runs when test_guard_paths_load_no_robot_runtime_or_sdk reaches the expression. | mismatch_client.post |
| 124 | unitree = mismatch_client.app.state.services.registry.adapter("unitree_r1") | Assignment / annotation | Updates unitree from mismatch_client.app.state.services.registry.adapter('unitree_r1'). | Evaluated in test_guard_paths_load_no_robot_runtime_or_sdk; state changes may affect later calls. | unitree |
| 125 | assert unitree.runtime_loaded is False | Assertion | Checks unitree.runtime_loaded is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 126 | assert unitree.command_execution_enabled is False | Assertion | Checks unitree.command_execution_enabled is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 127 | assert "unitree_r1.robot" not in sys.modules | Assertion | Checks 'unitree_r1.robot' not in sys.modules. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 128 | assert not any(m.split(".")[0] == "unitree_sdk2py" for m in sys.modules) | Assertion | Checks not any((m.split('.')[0] == 'unitree_sdk2py' for m in sys.modules)). | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-1fb83a98629850"></a>

#### 10.403 Booster_T2/dashboard/backend/tests/test_common_api.py

- Package and format — · python · test/development. 416 lines.
- Role Stage 06 common backend API contract..
- Entry Python import / console entry point if registered.
- References [Booster_T2/assets/booster_assets/src/booster_assets/motions.py](part_035.md#f-d4ef62dd9e85c9), [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/models/api.py](part_036.md#f-6852b624744493), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/motions.py](part_036.md#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/robots/capabilities.py](part_039.md#f-70efee9bb7f3bd), [Booster_T2/dashboard/backend/app/robots/identity.py](part_039.md#f-89fd41027f1ac1), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90).
- Referenced by [Booster_T2/dashboard/backend/tests/test_booster_motion_simulation.py](#f-5cd0d16919a3db), [Booster_T2/dashboard/backend/tests/test_command_policy.py](#f-452104616232c8), [Booster_T2/dashboard/backend/tests/test_motion_execution.py](part_047.md#f-20e5d153e74592), [Booster_T2/dashboard/backend/tests/test_motion_lifecycle_recovery.py](part_047.md#f-56fb1e356327f3), [Booster_T2/dashboard/backend/tests/test_motions_bridge.py](part_047.md#f-93d19be14e52d7), [Booster_T2/dashboard/backend/tests/test_physical_policy.py](part_048.md#f-16f789b76a75ef), [Booster_T2/dashboard/backend/tests/test_teleop_bridge.py](part_049.md#f-1c36c1fe5abd21), [Booster_T2/dashboard/backend/tests/test_unitree_motion_path.py](part_049.md#f-1fb4642e4e0ae4).
- Definitions _post L42, _error L46, _client L57, _no_unitree_runtime L62, test_lookup_resolves_registered_adapters_without_a_runtime L74, test_unknown_robot_read_is_a_common_404 L85, test_unknown_robot_command_is_a_common_404_without_side_effects L92, test_selecting_an_unknown_robot_is_a_common_404 L97, test_unitree_metadata_routes_work_without_a_runtime L104, test_unitree_data_reads_are_refused_not_served_from_booster L127, test_unitree_commands_never_reach_the_booster_path L141, test_capability_keys_match_the_descriptor_model L155, test_capability_support_follows_descriptor_and_integration_state L159, _available_unitree L171, test_unsupported_capability_is_a_common_501_without_side_effects L177, test_integrated_robot_without_a_backend_path_is_never_served_by_another_robot L188, test_unavailable_robot_is_a_retryable_503 L208, test_booster_status_and_capabilities L219, test_mock_mode_reports_mock_execution L237, _without_time L241, _shape L250, _comparable L259, test_canonical_reads_match_the_legacy_aliases L282, test_robot_scoped_reads_name_their_robot L289, test_explicit_booster_command_reaches_only_the_booster_path L296, test_legacy_command_aliases_keep_their_behaviour L311, test_commands_must_name_their_robot L318, test_active_alias_never_relabels_another_robots_data L323, test_every_error_has_the_common_body L351, test_non_finite_input_is_an_invalid_request_not_a_500 L355, test_runtime_failure_is_retryable L361, test_target_mismatch_uses_the_common_body L367, test_local_only_rejection_uses_the_common_body L374, test_command_results_share_the_outcome_model L383, test_openapi_marks_legacy_aliases_and_documents_errors L390, test_route_modules_do_not_import_adapters_or_hard_code_robot_ids L407.

**Original source with line numbers**

```python
    1  """Stage 06 common backend API contract.
    2  
    3  Robot lookup, capability checks, canonical robot-scoped routes, the common
    4  error body, the command outcome model, and the Unitree runtime boundary.
    5  """
    6  
    7  from __future__ import annotations
    8  
    9  import ast
   10  import sys
   11  from pathlib import Path
   12  
   13  import pytest
   14  from fastapi.testclient import TestClient
   15  
   16  from app.config.settings import Settings
   17  from app.main import create_app
   18  from app.models.api import CommandResult
   19  from app.models.common import ERROR_STATUS, RETRYABLE_CODES, ApiErrorBody, CommandOutcome, ErrorCode
   20  from app.models.motions import MotionRequestRecord
   21  from app.models.robots import CAPABILITY_KEYS, RobotCapabilitySummary
   22  from app.robots.booster_t2 import BoosterT2Adapter
   23  from app.robots.capabilities import capability_support
   24  from app.robots.identity import KNOWN_ROBOT_IDS
   25  from app.robots.registry import RobotRegistry
   26  from app.robots.unitree_r1 import UnitreeR1Adapter
   27  from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry, robot_variant
   28  
   29  API_DIR = Path(__file__).resolve().parents[1] / "app" / "api"
   30  ERROR_KEYS = {"code", "message", "robot_id", "retryable", "details"}
   31  
   32  READS = ["status", "capabilities", "telemetry", "teleop/status", "motions/catalog", "motions/log"]
   33  COMMANDS = [
   34      ("teleop/cmd-vel", {"vx": 0.1}),
   35      ("teleop/deadman", {"held": True}),
   36      ("teleop/execute-request", {"requested": True}),
   37      ("teleop/stop", None),
   38      ("motions/wave_hand/request", {"mode": "dry_run"}),
   39  ]
   40  
   41  
   42  def _post(client, url, body):
   43      return client.post(url, json=body) if body is not None else client.post(url)
   44  
   45  
   46  def _error(response, code: str, status: int | None = None):
   47      """Assert the common error body and return it."""
   48      detail = response.json()["detail"]
   49      assert set(detail) == ERROR_KEYS, detail
   50      ApiErrorBody.model_validate(detail)
   51      assert detail["code"] == code, detail
   52      assert response.status_code == (status or ERROR_STATUS[ErrorCode(code)]), detail
   53      assert detail["retryable"] is (ErrorCode(code) in RETRYABLE_CODES)
   54      return detail
   55  
   56  
   57  def _client(feed, registry_):
   58      app = create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry_)
   59      return TestClient(app, **LOCAL)
   60  
   61  
   62  def _no_unitree_runtime(client):
   63      unitree = client.app.state.services.registry.adapter("unitree_r1")
   64      assert unitree.runtime_loaded is False
   65      assert unitree.command_execution_enabled is False
   66      assert "unitree_r1.robot" not in sys.modules
   67      assert not any(name.split(".")[0] == "unitree_sdk2py" for name in sys.modules)
   68      assert not any(name.split(".")[0].startswith("booster_robotics_sdk") for name in sys.modules)
   69  
   70  
   71  # ---- robot lookup -------------------------------------------------------------------------------
   72  
   73  
   74  def test_lookup_resolves_registered_adapters_without_a_runtime(ros_client):
   75      scope = ros_client.app.state.services.robots
   76      assert isinstance(scope.resolve("booster_t2"), BoosterT2Adapter)
   77      assert isinstance(scope.resolve("unitree_r1"), UnitreeR1Adapter)
   78      assert scope.resolve("active", allow_active=True).descriptor.id == "booster_t2"
   79      assert ros_client.get("/api/robots/booster_t2").json()["id"] == "booster_t2"
   80      assert ros_client.get("/api/robots/unitree_r1").json()["integration_state"] == "available"  # Stage 19
   81      _no_unitree_runtime(ros_client)
   82  
   83  
   84  @pytest.mark.parametrize("suffix", ["", *READS])
   85  def test_unknown_robot_read_is_a_common_404(ros_client, suffix):
   86      detail = _error(ros_client.get(f"/api/robots/not_a_robot/{suffix}".rstrip("/")), "ROBOT_NOT_FOUND")
   87      assert detail["robot_id"] is None  # never guessed
   88      assert detail["details"] == {"robot_id": "not_a_robot"}
   89  
   90  
   91  @pytest.mark.parametrize("suffix,body", COMMANDS)
   92  def test_unknown_robot_command_is_a_common_404_without_side_effects(ros_client, ros_feed, suffix, body):
   93      _error(_post(ros_client, f"/api/robots/not_a_robot/{suffix}", body), "ROBOT_NOT_FOUND")
   94      assert ros_feed.published == []
   95  
   96  
   97  def test_selecting_an_unknown_robot_is_a_common_404(ros_client):
   98      _error(ros_client.post("/api/robots/active/not_a_robot"), "ROBOT_NOT_FOUND")
   99  
  100  
  101  # ---- integration pending ----------------------------------------------------------------------
  102  
  103  
  104  def test_unitree_metadata_routes_work_without_a_runtime(ros_client):
  105      status = ros_client.get("/api/robots/unitree_r1/status").json()
  106      assert status["robot_id"] == "unitree_r1"
  107      # Stage 19: selectable for its motions path; telemetry and teleop are still pending.
  108      assert status["integration_state"] == "available"
  109      assert status["selectable"] is True and status["selected"] is False
  110      assert status["source"] is None
  111      assert {p["key"]: p["error_code"] for p in status["paths"]} == {
  112          "telemetry": "ROBOT_INTEGRATION_PENDING",
  113          "teleop": "ROBOT_INTEGRATION_PENDING",
  114          "motions": None,
  115          "navigation": "CAPABILITY_UNSUPPORTED",  # Stage 26: no navigation interface
  116      }
  117      caps = ros_client.get("/api/robots/unitree_r1/capabilities").json()
  118      assert caps["robot_id"] == "unitree_r1" and caps["runtime"] is None
  119      support = {c["key"]: c["support"] for c in caps["capabilities"]}
  120      assert support["telemetry"] == support["teleop"] == "integration_pending"
  121      # Stage 27: the R1 project's arm action service exists; the dashboard has no path to it yet.
  122      assert support["manipulation"] == "integration_pending"
  123      _no_unitree_runtime(ros_client)
  124  
  125  
  126  @pytest.mark.parametrize("suffix", [s for s in READS if s not in ("status", "capabilities")])
  127  def test_unitree_data_reads_are_refused_not_served_from_booster(ros_client, suffix):
  128      response = ros_client.get(f"/api/robots/unitree_r1/{suffix}")
  129      if suffix.startswith("motions/"):
  130          # Stage 19: served by Unitree's own motions path, never Booster's.
  131          assert response.status_code == 200 and '"mode_prepare"' not in response.text and "T2" not in response.text
  132          assert suffix == "motions/log" or response.json()["robot_id"] == "unitree_r1"
  133      else:
  134          detail = _error(response, "ROBOT_INTEGRATION_PENDING")
  135          assert detail["robot_id"] == "unitree_r1"
  136      assert "booster_t2" not in response.text
  137      _no_unitree_runtime(ros_client)
  138  
  139  
  140  @pytest.mark.parametrize("suffix,body", COMMANDS)
  141  def test_unitree_commands_never_reach_the_booster_path(ros_client, ros_feed, suffix, body):
  142      before = ros_client.get("/api/motions/log").json()
  143      # Teleop is pending; motions reach Unitree's own path, whose guard refuses a robot that is not active.
  144      code = "ROBOT_COMMAND_TARGET_MISMATCH" if suffix.startswith("motions/") else "ROBOT_INTEGRATION_PENDING"
  145      detail = _error(_post(ros_client, f"/api/robots/unitree_r1/{suffix}", body), code)
  146      assert detail["robot_id"] == "unitree_r1"
  147      assert ros_feed.published == []
  148      assert ros_client.get("/api/motions/log").json() == before
  149      _no_unitree_runtime(ros_client)
  150  
  151  
  152  # ---- capability checks ------------------------------------------------------------------------
  153  
  154  
  155  def test_capability_keys_match_the_descriptor_model():
  156      assert tuple(RobotCapabilitySummary.model_fields) == CAPABILITY_KEYS
  157  
  158  
  159  def test_capability_support_follows_descriptor_and_integration_state():
  160      registry = RobotRegistry()
  161      booster = registry.get("booster_t2")
  162      pending = robot_variant("unitree_r1", integration_state="integration_pending").descriptor
  163      for key in CAPABILITY_KEYS:
  164          assert capability_support(booster, key) == ("supported" if getattr(booster.capabilities, key) else "unsupported")
  165          expected = "integration_pending" if getattr(pending.capabilities, key) else "unsupported"
  166          assert capability_support(pending, key) == expected
  167      with pytest.raises(ValueError):
  168          capability_support(booster, "flying")
  169  
  170  
  171  def _available_unitree(**capabilities):
  172      """Unitree R1 as if integrated (test-only), active, with no backend path of its own."""
  173      variant = robot_variant("unitree_r1", integration_state="available", capabilities=capabilities)
  174      return FixedActiveRegistry("unitree_r1", adapters=[BoosterT2Adapter(), variant])
  175  
  176  
  177  def test_unsupported_capability_is_a_common_501_without_side_effects():
  178      feed = FakeRosFeed()
  179      with _client(feed, _available_unitree(teleop=False)) as client:
  180          for suffix, body in COMMANDS[:4]:
  181              detail = _error(_post(client, f"/api/robots/unitree_r1/{suffix}", body), "CAPABILITY_UNSUPPORTED")
  182              assert detail["robot_id"] == "unitree_r1" and detail["details"] == {"capability": "teleop"}
  183          caps = {c["key"]: c["support"] for c in client.get("/api/robots/unitree_r1/capabilities").json()["capabilities"]}
  184          assert caps["teleop"] == "unsupported" and caps["telemetry"] == "supported"
  185      assert feed.published == []
  186  
  187  
  188  def test_integrated_robot_without_a_backend_path_is_never_served_by_another_robot():
  189      feed = FakeRosFeed()
  190      with _client(feed, _available_unitree()) as client:
  191          for suffix in ("telemetry", "teleop/status", "motions/catalog", "motions/log"):
  192              response = client.get(f"/api/robots/unitree_r1/{suffix}")
  193              _error(response, "CAPABILITY_UNAVAILABLE")
  194              assert "booster_t2" not in response.text
  195          for suffix, body in COMMANDS:
  196              _error(_post(client, f"/api/robots/unitree_r1/{suffix}", body), "CAPABILITY_UNAVAILABLE")
  197          status = client.get("/api/robots/unitree_r1/status").json()
  198          assert status["selected"] is True and status["source"] is None
  199          assert {p["key"]: p["error_code"] for p in status["paths"]} == {
  200              "telemetry": "CAPABILITY_UNAVAILABLE", "teleop": "CAPABILITY_UNAVAILABLE", "motions": "CAPABILITY_UNAVAILABLE",
  201              "navigation": "CAPABILITY_UNSUPPORTED",
  202          }
  203          # The active alias reads the selected robot: refused, not Booster data.
  204          _error(client.get("/api/robots/active/telemetry"), "CAPABILITY_UNAVAILABLE")
  205      assert feed.published == []
  206  
  207  
  208  def test_unavailable_robot_is_a_retryable_503():
  209      variant = robot_variant("unitree_r1", integration_state="unavailable")
  210      with _client(FakeRosFeed(), FixedActiveRegistry("booster_t2", adapters=[BoosterT2Adapter(), variant])) as client:
  211          detail = _error(client.get("/api/robots/unitree_r1/telemetry"), "ROBOT_UNAVAILABLE")
  212          assert detail["retryable"] is True
  213          _error(client.post("/api/robots/active/unitree_r1"), "ROBOT_UNAVAILABLE")
  214  
  215  
  216  # ---- Booster through the canonical routes -------------------------------------------------------
  217  
  218  
  219  def test_booster_status_and_capabilities(ros_client):
  220      status = ros_client.get("/api/robots/booster_t2/status").json()
  221      assert status["robot_id"] == "booster_t2" and status["selected"] is True
  222      assert status["source"] == "ROS" and status["execution_mode"] == "DRY_RUN"
  223      paths = {p["key"]: p for p in status["paths"]}
  224      assert all(p["available"] and p["error_code"] is None for k, p in paths.items() if k != "navigation")
  225      assert paths["navigation"]["error_code"] == "CAPABILITY_UNSUPPORTED"  # Stage 26: no navigation interface
  226      caps = ros_client.get("/api/robots/booster_t2/capabilities").json()
  227      support = {c["key"]: c["support"] for c in caps["capabilities"]}
  228      assert support == {
  229          "telemetry": "supported", "teleop": "supported", "motions": "supported", "sensors": "supported",
  230          "perception": "unsupported", "navigation": "unsupported", "manipulation": "supported",
  231          "audio": "unsupported", "ai": "unsupported",
  232      }
  233      legacy = [{k: v for k, v in c.items() if k != "robot_id"} for c in ros_client.get("/api/capabilities").json()]
  234      assert caps["runtime"] == legacy
  235  
  236  
  237  def test_mock_mode_reports_mock_execution(mock_client):
  238      assert mock_client.get("/api/robots/booster_t2/status").json()["execution_mode"] == "MOCK"
  239  
  240  
  241  def _without_time(payload):
  242      volatile = {"server_time", "uptime_s", "age_ms", "last_update"}
  243      if isinstance(payload, dict):
  244          return {k: _without_time(v) for k, v in payload.items() if k not in volatile}
  245      if isinstance(payload, list):
  246          return [_without_time(v) for v in payload]
  247      return payload
  248  
  249  
  250  def _shape(payload):
  251      """Keys and types only: for simulated live measurements that move between two reads."""
  252      if isinstance(payload, dict):
  253          return {k: _shape(v) for k, v in payload.items()}
  254      if isinstance(payload, list):
  255          return [_shape(v) for v in payload]
  256      return type(payload).__name__ if not isinstance(payload, (int, float)) else "number"
  257  
  258  
  259  def _comparable(payload):
  260      """Exact everywhere except the mock's moving IMU and joint values (compared by shape)."""
  261      payload = _without_time(payload)
  262      state = payload.get("robot_state") if isinstance(payload, dict) else None
  263      if isinstance(state, dict):
  264          state = dict(state)
  265          for live in ("imu", "joints"):
  266              if live in state:
  267                  state[live] = _shape(state[live])
  268          payload = {**payload, "robot_state": state}
  269      return payload
  270  
  271  
  272  @pytest.mark.parametrize(
  273      "canonical,legacy",
  274      [
  275          ("telemetry", "/api/status"),
  276          ("teleop/status", "/api/teleop/status"),
  277          ("motions/catalog", "/api/motions/catalog"),
  278          ("motions/log", "/api/motions/log"),
  279      ],
  280  )
  281  @pytest.mark.parametrize("robot", ["booster_t2", "active"])
  282  def test_canonical_reads_match_the_legacy_aliases(mock_client, canonical, legacy, robot):
  283      mock_client.post("/api/motions/wave_hand/request")
  284      response = mock_client.get(f"/api/robots/{robot}/{canonical}")
  285      assert response.status_code == 200
  286      assert _comparable(response.json()) == _comparable(mock_client.get(legacy).json())
  287  
  288  
  289  def test_robot_scoped_reads_name_their_robot(mock_client):
  290      for suffix in READS:
  291          payload = mock_client.get(f"/api/robots/booster_t2/{suffix}").json()
  292          for item in payload if isinstance(payload, list) else [payload]:
  293              assert item["robot_id"] == "booster_t2", suffix
  294  
  295  
  296  def test_explicit_booster_command_reaches_only_the_booster_path(live_ros_client, ros_feed):
  297      result = live_ros_client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.2, "request_id": "op-7"}).json()
  298      assert result == {
  299          "robot_id": "booster_t2", "command": "cmd_vel", "accepted": True, "execution_mode": "DRY_RUN",
  300          "request_id": "op-7", "message": "cmd_vel forwarded to teleop core", "forwarded": True, "source": "ROS",
  301      }
  302      assert ros_feed.published == [("cmd_vel", 0.2, 0.0, 0.0)]
  303      stop = live_ros_client.post("/api/robots/booster_t2/teleop/stop", json={"request_id": "op-8"}).json()
  304      assert stop["command"] == "stop" and stop["request_id"] == "op-8"
  305      record = live_ros_client.post("/api/robots/booster_t2/motions/wave_hand/request", json={"request_id": "op-9"}).json()
  306      assert record["robot_id"] == "booster_t2" and record["command"] == "motion_request"
  307      assert record["request_id"] == "op-9" and record["execution_mode"] == "DRY_RUN"
  308      assert record["accepted"] is (record["state"] == "VALIDATED")
  309  
  310  
  311  def test_legacy_command_aliases_keep_their_behaviour(ros_client, ros_feed):
  312      result = ros_client.post("/api/teleop/stop").json()
  313      assert result["robot_id"] == "booster_t2" and result["forwarded"] is True and result["request_id"] is None
  314      assert ros_feed.published == [("cmd_vel", 0.0, 0.0, 0.0), ("deadman", False), ("execute", False)]
  315  
  316  
  317  @pytest.mark.parametrize("suffix,body", COMMANDS)
  318  def test_commands_must_name_their_robot(ros_client, ros_feed, suffix, body):
  319      _error(_post(ros_client, f"/api/robots/active/{suffix}", body), "EXPLICIT_ROBOT_REQUIRED")
  320      assert ros_feed.published == []
  321  
  322  
  323  def test_active_alias_never_relabels_another_robots_data(mismatch_client):
  324      """Active robot Unitree R1, feed Booster T2: the alias reads Unitree, which has no data."""
  325      response = mismatch_client.get("/api/robots/active/telemetry")
  326      _error(response, "ROBOT_INTEGRATION_PENDING")
  327      assert "booster_t2" not in response.text
  328      # Booster's own data stays readable by its explicit id, labelled Booster.
  329      assert mismatch_client.get("/api/robots/booster_t2/telemetry").json()["robot_id"] == "booster_t2"
  330  
  331  
  332  # ---- common error body ------------------------------------------------------------------------
  333  
  334  
  335  @pytest.mark.parametrize(
  336      "method,url,body,code",
  337      [
  338          ("GET", "/api/robots/nope", None, "ROBOT_NOT_FOUND"),
  339          ("GET", "/api/robots/unitree_r1/telemetry", None, "ROBOT_INTEGRATION_PENDING"),
  340          ("POST", "/api/robots/unitree_r1/teleop/stop", None, "ROBOT_INTEGRATION_PENDING"),
  341          ("POST", "/api/robots/active/teleop/stop", None, "EXPLICIT_ROBOT_REQUIRED"),
  342          ("POST", "/api/teleop/cmd-vel", {"vx": 9.0}, "COMMAND_REJECTED"),
  343          ("POST", "/api/teleop/cmd-vel", {"vx": "fast"}, "INVALID_REQUEST"),
  344          ("POST", "/api/teleop/stop", {"request_id": "has space"}, "INVALID_REQUEST"),
  345          ("POST", "/api/motions/wave_hand/request", {"mode": "physical"}, "COMMAND_DISABLED"),
  346          ("POST", "/api/motions/no_such_action/request", None, "NOT_FOUND"),
  347          ("GET", "/api/no/such/route", None, "NOT_FOUND"),
  348          ("DELETE", "/api/status", None, "METHOD_NOT_ALLOWED"),
  349      ],
  350  )
  351  def test_every_error_has_the_common_body(live_ros_client, method, url, body, code):
  352      _error(live_ros_client.request(method, url, json=body), code)
  353  
  354  
  355  def test_non_finite_input_is_an_invalid_request_not_a_500(ros_client):
  356      response = ros_client.post("/api/teleop/cmd-vel", content='{"vx": NaN}', headers={"Content-Type": "application/json"})
  357      detail = _error(response, "INVALID_REQUEST")
  358      assert detail["details"]["errors"][0]["loc"] == ["body", "vx"]
  359  
  360  
  361  def test_runtime_failure_is_retryable(ros_client, ros_feed):
  362      ros_feed.fail = True
  363      detail = _error(ros_client.post("/api/robots/booster_t2/teleop/stop"), "RUNTIME_UNAVAILABLE")
  364      assert detail["robot_id"] == "booster_t2" and detail["retryable"] is True
  365  
  366  
  367  def test_target_mismatch_uses_the_common_body(mismatch_client, mismatch_feed):
  368      detail = _error(mismatch_client.post("/api/robots/booster_t2/teleop/stop"), "ROBOT_COMMAND_TARGET_MISMATCH")
  369      assert detail["robot_id"] == "booster_t2"
  370      assert detail["details"] == {"active_robot_id": "unitree_r1", "command_robot_id": "booster_t2", "command": "stop"}
  371      assert mismatch_feed.published == []
  372  
  373  
  374  def test_local_only_rejection_uses_the_common_body():
  375      app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False)
  376      with TestClient(app, base_url="http://192.168.1.20:8000", client=("192.168.1.30", 50000)) as client:
  377          _error(client.get("/api/robots"), "LOCAL_ONLY")
  378  
  379  
  380  # ---- models and OpenAPI -----------------------------------------------------------------------
  381  
  382  
  383  def test_command_results_share_the_outcome_model():
  384      assert issubclass(CommandResult, CommandOutcome)
  385      assert issubclass(MotionRequestRecord, CommandOutcome)
  386      for field in ("robot_id", "command", "accepted", "execution_mode"):
  387          assert CommandOutcome.model_fields[field].is_required()
  388  
  389  
  390  def test_openapi_marks_legacy_aliases_and_documents_errors(mock_client):
  391      paths = mock_client.app.openapi()["paths"]
  392      legacy = [p for p in paths if p in ("/api/status", "/api/capabilities") or p.startswith(("/api/teleop", "/api/motions"))]
  393      assert len(legacy) == 10
  394      for path, ops in paths.items():
  395          if not path.startswith("/api"):
  396              continue
  397          for op in ops.values():
  398              assert op.get("deprecated", False) is (path in legacy), path
  399              for status in ("404", "409", "422", "503"):
  400                  ref = op["responses"][status]["content"]["application/json"]["schema"]["$ref"]
  401                  assert ref.endswith("/ApiErrorResponse"), (path, status)
  402  
  403  
  404  # ---- architecture: route modules resolve robots only through the common lookup ----------------
  405  
  406  
  407  def test_route_modules_do_not_import_adapters_or_hard_code_robot_ids():
  408      offenders = []
  409      for path in sorted(API_DIR.glob("*.py")):
  410          tree = ast.parse(path.read_text(encoding="utf-8"))
  411          for node in ast.walk(tree):
  412              if isinstance(node, ast.ImportFrom) and (node.module or "").startswith("app.robots"):
  413                  offenders.append(f"{path.name}:{node.lineno} imports {node.module}")
  414              if isinstance(node, ast.Constant) and node.value in KNOWN_ROBOT_IDS:
  415                  offenders.append(f"{path.name}:{node.lineno} hard-codes {node.value!r}")
  416      assert offenders == []
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 06 common backend API contract. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Robot lookup, capability checks, canonical robot-scoped routes, the common | Statement / continuation | Contributes Robot lookup, capability checks, canonical robot-scoped routes, the common to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | error body, the command outcome model, and the Unitree runtime boundary. | Statement / continuation | Contributes error body, the command outcome model, and the Unitree runtime boundary. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.models.api import CommandResult | Python import | from app.models.api import CommandResult | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.models.common import ERROR_STATUS, RETRYABLE_CODES, ApiErrorBody, CommandOutcome, ErrorCode | Python import | from app.models.common import ERROR_STATUS, RETRYABLE_CODES, ApiErrorBody, CommandOutcome, ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from app.models.motions import MotionRequestRecord | Python import | from app.models.motions import MotionRequestRecord | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.models.robots import CAPABILITY_KEYS, RobotCapabilitySummary | Python import | from app.models.robots import CAPABILITY_KEYS, RobotCapabilitySummary | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from app.robots.capabilities import capability_support | Python import | from app.robots.capabilities import capability_support | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from app.robots.identity import KNOWN_ROBOT_IDS | Python import | from app.robots.identity import KNOWN_ROBOT_IDS | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.robots.unitree_r1 import UnitreeR1Adapter | Python import | from app.robots.unitree_r1 import UnitreeR1Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry, robot_variant | Python import | from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry, robot_variant | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | API_DIR = Path(__file__).resolve().parents[1] / "app" / "api" | Assignment / annotation | Updates API_DIR from Path(__file__).resolve().parents[1] / 'app' / 'api'. | Evaluated in module / file scope; state changes may affect later calls. | API_DIR |
| 30 | ERROR_KEYS = {"code", "message", "robot_id", "retryable", "details"} | Assignment / annotation | Updates ERROR_KEYS from {'code', 'message', 'robot_id', 'retryable', 'details'}. | Evaluated in module / file scope; state changes may affect later calls. | ERROR_KEYS |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | READS = ["status", "capabilities", "telemetry", "teleop/status", "motions/catalog", "motions/log"] | Assignment / annotation | Updates READS from ['status', 'capabilities', 'telemetry', 'teleop/status', 'motions/catalog', 'motions/log']. | Evaluated in module / file scope; state changes may affect later calls. | READS |
| 33 | COMMANDS = [ | Assignment / annotation | Updates COMMANDS from [('teleop/cmd-vel', {'vx': 0.1}), ('teleop/deadman', {'held': True}), ('teleop/execute-request', {'requested': True}), ('teleop/stop', None), ('motions/wave_ha…. | Evaluated in module / file scope; state changes may affect later calls. | COMMANDS |
| 34 | ("teleop/cmd-vel", {"vx": 0.1}), | Statement / continuation | Contributes ("teleop/cmd-vel", {"vx": 0.1}), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | ("teleop/deadman", {"held": True}), | Statement / continuation | Contributes ("teleop/deadman", {"held": True}), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | ("teleop/execute-request", {"requested": True}), | Statement / continuation | Contributes ("teleop/execute-request", {"requested": True}), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | ("teleop/stop", None), | Statement / continuation | Contributes ("teleop/stop", None), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | ("motions/wave_hand/request", {"mode": "dry_run"}), | Statement / continuation | Contributes ("motions/wave_hand/request", {"mode": "dry_run"}), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | def _post(client, url, body): | Function definition | Binds _post with arguments client, url, body . | Defines the callable during module or class initialization; body runs on invocation. | _post |
| 43 | return client.post(url, json=body) if body is not None else client.post(url) | Return | Exits with client.post(url, json=body) if body is not None else client.post(url). | Control and any result return to the caller. | Caller |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | def _error(response, code: str, status: int \| None = None): | Function definition | Binds _error with arguments response, code: str, status: int \| None=None . | Defines the callable during module or class initialization; body runs on invocation. | _error |
| 47 | """Assert the common error body and return it.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 48 | detail = response.json()["detail"] | Assignment / annotation | Updates detail from response.json()['detail']. | Evaluated in _error; state changes may affect later calls. | detail |
| 49 | assert set(detail) == ERROR_KEYS, detail | Assertion | Checks set(detail) == ERROR_KEYS. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 50 | ApiErrorBody.model_validate(detail) | Function or method call | Applies ApiErrorBody.model_validate to detail. | Runs when _error reaches the expression. | ApiErrorBody.model_validate |
| 51 | assert detail["code"] == code, detail | Assertion | Checks detail['code'] == code. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 52 | assert response.status_code == (status or ERROR_STATUS[ErrorCode(code)]), detail | Assertion | Checks response.status_code == (status or ERROR_STATUS[ErrorCode(code)]). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 53 | assert detail["retryable"] is (ErrorCode(code) in RETRYABLE_CODES) | Assertion | Checks detail['retryable'] is (ErrorCode(code) in RETRYABLE_CODES). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 54 | return detail | Return | Exits with detail. | Control and any result return to the caller. | Caller |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | def _client(feed, registry_): | Function definition | Binds _client with arguments feed, registry_ . | Defines the callable during module or class initialization; body runs on invocation. | _client |
| 58 | app = create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry_) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry_). | Evaluated in _client; state changes may affect later calls. | app |
| 59 | return TestClient(app, **LOCAL) | Return | Exits with TestClient(app, **LOCAL). | Control and any result return to the caller. | Caller |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | def _no_unitree_runtime(client): | Function definition | Binds _no_unitree_runtime with arguments client . | Defines the callable during module or class initialization; body runs on invocation. | _no_unitree_runtime |
| 63 | unitree = client.app.state.services.registry.adapter("unitree_r1") | Assignment / annotation | Updates unitree from client.app.state.services.registry.adapter('unitree_r1'). | Evaluated in _no_unitree_runtime; state changes may affect later calls. | unitree |
| 64 | assert unitree.runtime_loaded is False | Assertion | Checks unitree.runtime_loaded is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 65 | assert unitree.command_execution_enabled is False | Assertion | Checks unitree.command_execution_enabled is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 66 | assert "unitree_r1.robot" not in sys.modules | Assertion | Checks 'unitree_r1.robot' not in sys.modules. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 67 | assert not any(name.split(".")[0] == "unitree_sdk2py" for name in sys.modules) | Assertion | Checks not any((name.split('.')[0] == 'unitree_sdk2py' for name in sys.modules)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 68 | assert not any(name.split(".")[0].startswith("booster_robotics_sdk") for name in sys.modules) | Assertion | Checks not any((name.split('.')[0].startswith('booster_robotics_sdk') for name in sys.modules)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | # ---- robot lookup ------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | def test_lookup_resolves_registered_adapters_without_a_runtime(ros_client): | Function definition | Binds test_lookup_resolves_registered_adapters_without_a_runtime with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_lookup_resolves_registered_adapters_without_a_runtime |
| 75 | scope = ros_client.app.state.services.robots | Assignment / annotation | Updates scope from ros_client.app.state.services.robots. | Evaluated in test_lookup_resolves_registered_adapters_without_a_runtime; state changes may affect later calls. | scope |
| 76 | assert isinstance(scope.resolve("booster_t2"), BoosterT2Adapter) | Assertion | Checks isinstance(scope.resolve('booster_t2'), BoosterT2Adapter). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 77 | assert isinstance(scope.resolve("unitree_r1"), UnitreeR1Adapter) | Assertion | Checks isinstance(scope.resolve('unitree_r1'), UnitreeR1Adapter). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 78 | assert scope.resolve("active", allow_active=True).descriptor.id == "booster_t2" | Assertion | Checks scope.resolve('active', allow_active=True).descriptor.id == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 79 | assert ros_client.get("/api/robots/booster_t2").json()["id"] == "booster_t2" | Assertion | Checks ros_client.get('/api/robots/booster_t2').json()['id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 80 | assert ros_client.get("/api/robots/unitree_r1").json()["integration_state"] == "available"  # Stage 19 | Assertion | Checks ros_client.get('/api/robots/unitree_r1').json()['integration_state'] == 'available'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 81 | _no_unitree_runtime(ros_client) | Function or method call | Applies _no_unitree_runtime to ros_client. | Runs when test_lookup_resolves_registered_adapters_without_a_runtime reaches the expression. | _no_unitree_runtime |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | @pytest.mark.parametrize("suffix", ["", *READS]) | Function or method call | Applies pytest.mark.parametrize to 'suffix', ['', *READS]. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 85 | def test_unknown_robot_read_is_a_common_404(ros_client, suffix): | Function definition | Binds test_unknown_robot_read_is_a_common_404 with arguments ros_client, suffix . | Defines the callable during module or class initialization; body runs on invocation. | test_unknown_robot_read_is_a_common_404 |
| 86 | detail = _error(ros_client.get(f"/api/robots/not_a_robot/{suffix}".rstrip("/")), "ROBOT_NOT_FOUND") | Assignment / annotation | Updates detail from _error(ros_client.get(f'/api/robots/not_a_robot/{suffix}'.rstrip('/')), 'ROBOT_NOT_FOUND'). | Evaluated in test_unknown_robot_read_is_a_common_404; state changes may affect later calls. | detail |
| 87 | assert detail["robot_id"] is None  # never guessed | Assertion | Checks detail['robot_id'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 88 | assert detail["details"] == {"robot_id": "not_a_robot"} | Assertion | Checks detail['details'] == {'robot_id': 'not_a_robot'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | @pytest.mark.parametrize("suffix,body", COMMANDS) | Function or method call | Applies pytest.mark.parametrize to 'suffix,body', COMMANDS. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 92 | def test_unknown_robot_command_is_a_common_404_without_side_effects(ros_client, ros_feed, suffix, body): | Function definition | Binds test_unknown_robot_command_is_a_common_404_without_side_effects with arguments ros_client, ros_feed, suffix, body . | Defines the callable during module or class initialization; body runs on invocation. | test_unknown_robot_command_is_a_common_404_without_side_effects |
| 93 | _error(_post(ros_client, f"/api/robots/not_a_robot/{suffix}", body), "ROBOT_NOT_FOUND") | Function or method call | Applies _error to _post(ros_client, f'/api/robots/not_a_robot/{suffix}', body), 'ROBOT_NOT_FOUND'. | Runs when test_unknown_robot_command_is_a_common_404_without_side_effects reaches the expression. | _error |
| 94 | assert ros_feed.published == [] | Assertion | Checks ros_feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | def test_selecting_an_unknown_robot_is_a_common_404(ros_client): | Function definition | Binds test_selecting_an_unknown_robot_is_a_common_404 with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_selecting_an_unknown_robot_is_a_common_404 |
| 98 | _error(ros_client.post("/api/robots/active/not_a_robot"), "ROBOT_NOT_FOUND") | Function or method call | Applies _error to ros_client.post('/api/robots/active/not_a_robot'), 'ROBOT_NOT_FOUND'. | Runs when test_selecting_an_unknown_robot_is_a_common_404 reaches the expression. | _error |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | # ---- integration pending ---------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | def test_unitree_metadata_routes_work_without_a_runtime(ros_client): | Function definition | Binds test_unitree_metadata_routes_work_without_a_runtime with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_metadata_routes_work_without_a_runtime |
| 105 | status = ros_client.get("/api/robots/unitree_r1/status").json() | Assignment / annotation | Updates status from ros_client.get('/api/robots/unitree_r1/status').json(). | Evaluated in test_unitree_metadata_routes_work_without_a_runtime; state changes may affect later calls. | status |
| 106 | assert status["robot_id"] == "unitree_r1" | Assertion | Checks status['robot_id'] == 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 107 | # Stage 19: selectable for its motions path; telemetry and teleop are still pending. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 108 | assert status["integration_state"] == "available" | Assertion | Checks status['integration_state'] == 'available'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 109 | assert status["selectable"] is True and status["selected"] is False | Assertion | Checks status['selectable'] is True and status['selected'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 110 | assert status["source"] is None | Assertion | Checks status['source'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 111 | assert {p["key"]: p["error_code"] for p in status["paths"]} == { | Assertion | Checks {p['key']: p['error_code'] for p in status['paths']} == {'telemetry': 'ROBOT_INTEGRATION_PENDING', 'teleop': 'ROBOT_INTEGRATION_PENDING', 'motions': …. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 112 | "telemetry": "ROBOT_INTEGRATION_PENDING", | Statement / continuation | Contributes "telemetry": "ROBOT_INTEGRATION_PENDING", to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_metadata_routes_work_without_a_runtime; effects depend on adjacent lines. | Enclosing construct |
| 113 | "teleop": "ROBOT_INTEGRATION_PENDING", | Statement / continuation | Contributes "teleop": "ROBOT_INTEGRATION_PENDING", to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_metadata_routes_work_without_a_runtime; effects depend on adjacent lines. | Enclosing construct |
| 114 | "motions": None, | Statement / continuation | Contributes "motions": None, to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_metadata_routes_work_without_a_runtime; effects depend on adjacent lines. | Enclosing construct |
| 115 | "navigation": "CAPABILITY_UNSUPPORTED",  # Stage 26: no navigation interface | Statement / continuation | Contributes "navigation": "CAPABILITY_UNSUPPORTED", # Stage 26: no navigation interface to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_metadata_routes_work_without_a_runtime; effects depend on adjacent lines. | Enclosing construct |
| 116 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 117 | caps = ros_client.get("/api/robots/unitree_r1/capabilities").json() | Assignment / annotation | Updates caps from ros_client.get('/api/robots/unitree_r1/capabilities').json(). | Evaluated in test_unitree_metadata_routes_work_without_a_runtime; state changes may affect later calls. | caps |
| 118 | assert caps["robot_id"] == "unitree_r1" and caps["runtime"] is None | Assertion | Checks caps['robot_id'] == 'unitree_r1' and caps['runtime'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 119 | support = {c["key"]: c["support"] for c in caps["capabilities"]} | Assignment / annotation | Updates support from {c['key']: c['support'] for c in caps['capabilities']}. | Evaluated in test_unitree_metadata_routes_work_without_a_runtime; state changes may affect later calls. | support |
| 120 | assert support["telemetry"] == support["teleop"] == "integration_pending" | Assertion | Checks support['telemetry'] == support['teleop'] == 'integration_pending'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 121 | # Stage 27: the R1 project's arm action service exists; the dashboard has no path to it yet. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 122 | assert support["manipulation"] == "integration_pending" | Assertion | Checks support['manipulation'] == 'integration_pending'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 123 | _no_unitree_runtime(ros_client) | Function or method call | Applies _no_unitree_runtime to ros_client. | Runs when test_unitree_metadata_routes_work_without_a_runtime reaches the expression. | _no_unitree_runtime |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | @pytest.mark.parametrize("suffix", [s for s in READS if s not in ("status", "capabilities")]) | Function or method call | Applies pytest.mark.parametrize to 'suffix', [s for s in READS if s not in ('status', 'capabilities')]. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 127 | def test_unitree_data_reads_are_refused_not_served_from_booster(ros_client, suffix): | Function definition | Binds test_unitree_data_reads_are_refused_not_served_from_booster with arguments ros_client, suffix . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_data_reads_are_refused_not_served_from_booster |
| 128 | response = ros_client.get(f"/api/robots/unitree_r1/{suffix}") | Assignment / annotation | Updates response from ros_client.get(f'/api/robots/unitree_r1/{suffix}'). | Evaluated in test_unitree_data_reads_are_refused_not_served_from_booster; state changes may affect later calls. | response |
| 129 | if suffix.startswith("motions/"): | Conditional | Checks suffix.startswith('motions/'). | Only the matching branch executes in test_unitree_data_reads_are_refused_not_served_from_booster. | Branch body |
| 130 | # Stage 19: served by Unitree's own motions path, never Booster's. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 131 | assert response.status_code == 200 and '"mode_prepare"' not in response.text and "T2" not in response.text | Assertion | Checks response.status_code == 200 and '"mode_prepare"' not in response.text and ('T2' not in response.text). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 132 | assert suffix == "motions/log" or response.json()["robot_id"] == "unitree_r1" | Assertion | Checks suffix == 'motions/log' or response.json()['robot_id'] == 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 133 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_data_reads_are_refused_not_served_from_booster; effects depend on adjacent lines. | Enclosing construct |
| 134 | detail = _error(response, "ROBOT_INTEGRATION_PENDING") | Assignment / annotation | Updates detail from _error(response, 'ROBOT_INTEGRATION_PENDING'). | Evaluated in test_unitree_data_reads_are_refused_not_served_from_booster; state changes may affect later calls. | detail |
| 135 | assert detail["robot_id"] == "unitree_r1" | Assertion | Checks detail['robot_id'] == 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 136 | assert "booster_t2" not in response.text | Assertion | Checks 'booster_t2' not in response.text. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 137 | _no_unitree_runtime(ros_client) | Function or method call | Applies _no_unitree_runtime to ros_client. | Runs when test_unitree_data_reads_are_refused_not_served_from_booster reaches the expression. | _no_unitree_runtime |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | @pytest.mark.parametrize("suffix,body", COMMANDS) | Function or method call | Applies pytest.mark.parametrize to 'suffix,body', COMMANDS. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 141 | def test_unitree_commands_never_reach_the_booster_path(ros_client, ros_feed, suffix, body): | Function definition | Binds test_unitree_commands_never_reach_the_booster_path with arguments ros_client, ros_feed, suffix, body . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_commands_never_reach_the_booster_path |
| 142 | before = ros_client.get("/api/motions/log").json() | Assignment / annotation | Updates before from ros_client.get('/api/motions/log').json(). | Evaluated in test_unitree_commands_never_reach_the_booster_path; state changes may affect later calls. | before |
| 143 | # Teleop is pending; motions reach Unitree's own path, whose guard refuses a robot that is not active. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 144 | code = "ROBOT_COMMAND_TARGET_MISMATCH" if suffix.startswith("motions/") else "ROBOT_INTEGRATION_PENDING" | Assignment / annotation | Updates code from 'ROBOT_COMMAND_TARGET_MISMATCH' if suffix.startswith('motions/') else 'ROBOT_INTEGRATION_PENDING'. | Evaluated in test_unitree_commands_never_reach_the_booster_path; state changes may affect later calls. | code |
| 145 | detail = _error(_post(ros_client, f"/api/robots/unitree_r1/{suffix}", body), code) | Assignment / annotation | Updates detail from _error(_post(ros_client, f'/api/robots/unitree_r1/{suffix}', body), code). | Evaluated in test_unitree_commands_never_reach_the_booster_path; state changes may affect later calls. | detail |
| 146 | assert detail["robot_id"] == "unitree_r1" | Assertion | Checks detail['robot_id'] == 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 147 | assert ros_feed.published == [] | Assertion | Checks ros_feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 148 | assert ros_client.get("/api/motions/log").json() == before | Assertion | Checks ros_client.get('/api/motions/log').json() == before. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 149 | _no_unitree_runtime(ros_client) | Function or method call | Applies _no_unitree_runtime to ros_client. | Runs when test_unitree_commands_never_reach_the_booster_path reaches the expression. | _no_unitree_runtime |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | # ---- capability checks ------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | def test_capability_keys_match_the_descriptor_model(): | Function definition | Binds test_capability_keys_match_the_descriptor_model with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_capability_keys_match_the_descriptor_model |
| 156 | assert tuple(RobotCapabilitySummary.model_fields) == CAPABILITY_KEYS | Assertion | Checks tuple(RobotCapabilitySummary.model_fields) == CAPABILITY_KEYS. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | def test_capability_support_follows_descriptor_and_integration_state(): | Function definition | Binds test_capability_support_follows_descriptor_and_integration_state with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_capability_support_follows_descriptor_and_integration_state |
| 160 | registry = RobotRegistry() | Assignment / annotation | Updates registry from RobotRegistry(). | Evaluated in test_capability_support_follows_descriptor_and_integration_state; state changes may affect later calls. | registry |
| 161 | booster = registry.get("booster_t2") | Assignment / annotation | Updates booster from registry.get('booster_t2'). | Evaluated in test_capability_support_follows_descriptor_and_integration_state; state changes may affect later calls. | booster |
| 162 | pending = robot_variant("unitree_r1", integration_state="integration_pending").descriptor | Assignment / annotation | Updates pending from robot_variant('unitree_r1', integration_state='integration_pending').descriptor. | Evaluated in test_capability_support_follows_descriptor_and_integration_state; state changes may affect later calls. | pending |
| 163 | for key in CAPABILITY_KEYS: | Iteration | Binds key for members of CAPABILITY_KEYS. | Repeats the enclosed operations in test_capability_support_follows_descriptor_and_integration_state. | Loop body |
| 164 | assert capability_support(booster, key) == ("supported" if getattr(booster.capabilities, key) else "unsupported") | Assertion | Checks capability_support(booster, key) == ('supported' if getattr(booster.capabilities, key) else 'unsupported'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 165 | expected = "integration_pending" if getattr(pending.capabilities, key) else "unsupported" | Assignment / annotation | Updates expected from 'integration_pending' if getattr(pending.capabilities, key) else 'unsupported'. | Evaluated in test_capability_support_follows_descriptor_and_integration_state; state changes may affect later calls. | expected |
| 166 | assert capability_support(pending, key) == expected | Assertion | Checks capability_support(pending, key) == expected. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 167 | with pytest.raises(ValueError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 168 | capability_support(booster, "flying") | Function or method call | Applies capability_support to booster, 'flying'. | Runs when test_capability_support_follows_descriptor_and_integration_state reaches the expression. | capability_support |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | def _available_unitree(**capabilities): | Function definition | Binds _available_unitree with arguments **capabilities . | Defines the callable during module or class initialization; body runs on invocation. | _available_unitree |
| 172 | """Unitree R1 as if integrated (test-only), active, with no backend path of its own.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 173 | variant = robot_variant("unitree_r1", integration_state="available", capabilities=capabilities) | Assignment / annotation | Updates variant from robot_variant('unitree_r1', integration_state='available', capabilities=capabilities). | Evaluated in _available_unitree; state changes may affect later calls. | variant |
| 174 | return FixedActiveRegistry("unitree_r1", adapters=[BoosterT2Adapter(), variant]) | Return | Exits with FixedActiveRegistry('unitree_r1', adapters=[BoosterT2Adapter(), variant]). | Control and any result return to the caller. | Caller |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | def test_unsupported_capability_is_a_common_501_without_side_effects(): | Function definition | Binds test_unsupported_capability_is_a_common_501_without_side_effects with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unsupported_capability_is_a_common_501_without_side_effects |
| 178 | feed = FakeRosFeed() | Assignment / annotation | Updates feed from FakeRosFeed(). | Evaluated in test_unsupported_capability_is_a_common_501_without_side_effects; state changes may affect later calls. | feed |
| 179 | with _client(feed, _available_unitree(teleop=False)) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 180 | for suffix, body in COMMANDS[:4]: | Iteration | Binds (suffix, body) for members of COMMANDS[:4]. | Repeats the enclosed operations in test_unsupported_capability_is_a_common_501_without_side_effects. | Loop body |
| 181 | detail = _error(_post(client, f"/api/robots/unitree_r1/{suffix}", body), "CAPABILITY_UNSUPPORTED") | Assignment / annotation | Updates detail from _error(_post(client, f'/api/robots/unitree_r1/{suffix}', body), 'CAPABILITY_UNSUPPORTED'). | Evaluated in test_unsupported_capability_is_a_common_501_without_side_effects; state changes may affect later calls. | detail |
| 182 | assert detail["robot_id"] == "unitree_r1" and detail["details"] == {"capability": "teleop"} | Assertion | Checks detail['robot_id'] == 'unitree_r1' and detail['details'] == {'capability': 'teleop'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 183 | caps = {c["key"]: c["support"] for c in client.get("/api/robots/unitree_r1/capabilities").json()["capabilities"]} | Assignment / annotation | Updates caps from {c['key']: c['support'] for c in client.get('/api/robots/unitree_r1/capabilities').json()['capabilities']}. | Evaluated in test_unsupported_capability_is_a_common_501_without_side_effects; state changes may affect later calls. | caps |
| 184 | assert caps["teleop"] == "unsupported" and caps["telemetry"] == "supported" | Assertion | Checks caps['teleop'] == 'unsupported' and caps['telemetry'] == 'supported'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 185 | assert feed.published == [] | Assertion | Checks feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | def test_integrated_robot_without_a_backend_path_is_never_served_by_another_robot(): | Function definition | Binds test_integrated_robot_without_a_backend_path_is_never_served_by_another_robot with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_integrated_robot_without_a_backend_path_is_never_served_by_another_robot |
| 189 | feed = FakeRosFeed() | Assignment / annotation | Updates feed from FakeRosFeed(). | Evaluated in test_integrated_robot_without_a_backend_path_is_never_served_by_another_robot; state changes may affect later calls. | feed |
| 190 | with _client(feed, _available_unitree()) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 191 | for suffix in ("telemetry", "teleop/status", "motions/catalog", "motions/log"): | Iteration | Binds suffix for members of ('telemetry', 'teleop/status', 'motions/catalog', 'motions/log'). | Repeats the enclosed operations in test_integrated_robot_without_a_backend_path_is_never_served_by_another_robot. | Loop body |
| 192 | response = client.get(f"/api/robots/unitree_r1/{suffix}") | Assignment / annotation | Updates response from client.get(f'/api/robots/unitree_r1/{suffix}'). | Evaluated in test_integrated_robot_without_a_backend_path_is_never_served_by_another_robot; state changes may affect later calls. | response |
| 193 | _error(response, "CAPABILITY_UNAVAILABLE") | Function or method call | Applies _error to response, 'CAPABILITY_UNAVAILABLE'. | Runs when test_integrated_robot_without_a_backend_path_is_never_served_by_another_robot reaches the expression. | _error |
| 194 | assert "booster_t2" not in response.text | Assertion | Checks 'booster_t2' not in response.text. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 195 | for suffix, body in COMMANDS: | Iteration | Binds (suffix, body) for members of COMMANDS. | Repeats the enclosed operations in test_integrated_robot_without_a_backend_path_is_never_served_by_another_robot. | Loop body |
| 196 | _error(_post(client, f"/api/robots/unitree_r1/{suffix}", body), "CAPABILITY_UNAVAILABLE") | Function or method call | Applies _error to _post(client, f'/api/robots/unitree_r1/{suffix}', body), 'CAPABILITY_UNAVAILABLE'. | Runs when test_integrated_robot_without_a_backend_path_is_never_served_by_another_robot reaches the expression. | _error |
| 197 | status = client.get("/api/robots/unitree_r1/status").json() | Assignment / annotation | Updates status from client.get('/api/robots/unitree_r1/status').json(). | Evaluated in test_integrated_robot_without_a_backend_path_is_never_served_by_another_robot; state changes may affect later calls. | status |
| 198 | assert status["selected"] is True and status["source"] is None | Assertion | Checks status['selected'] is True and status['source'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 199 | assert {p["key"]: p["error_code"] for p in status["paths"]} == { | Assertion | Checks {p['key']: p['error_code'] for p in status['paths']} == {'telemetry': 'CAPABILITY_UNAVAILABLE', 'teleop': 'CAPABILITY_UNAVAILABLE', 'motions': 'CAPAB…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 200 | "telemetry": "CAPABILITY_UNAVAILABLE", "teleop": "CAPABILITY_UNAVAILABLE", "motions": "CAPABILITY_UNAVAILABLE", | Statement / continuation | Contributes "telemetry": "CAPABILITY_UNAVAILABLE", "teleop": "CAPABILITY_UNAVAILABLE", "motions": "CAPABILITY_UNAVAILABLE", to the surrounding expression, declaration or configuration. | Interpreted in test_integrated_robot_without_a_backend_path_is_never_served_by_another_robot; effects depend on adjacent lines. | Enclosing construct |
| 201 | "navigation": "CAPABILITY_UNSUPPORTED", | Statement / continuation | Contributes "navigation": "CAPABILITY_UNSUPPORTED", to the surrounding expression, declaration or configuration. | Interpreted in test_integrated_robot_without_a_backend_path_is_never_served_by_another_robot; effects depend on adjacent lines. | Enclosing construct |
| 202 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 203 | # The active alias reads the selected robot: refused, not Booster data. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 204 | _error(client.get("/api/robots/active/telemetry"), "CAPABILITY_UNAVAILABLE") | Function or method call | Applies _error to client.get('/api/robots/active/telemetry'), 'CAPABILITY_UNAVAILABLE'. | Runs when test_integrated_robot_without_a_backend_path_is_never_served_by_another_robot reaches the expression. | _error |
| 205 | assert feed.published == [] | Assertion | Checks feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | def test_unavailable_robot_is_a_retryable_503(): | Function definition | Binds test_unavailable_robot_is_a_retryable_503 with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unavailable_robot_is_a_retryable_503 |
| 209 | variant = robot_variant("unitree_r1", integration_state="unavailable") | Assignment / annotation | Updates variant from robot_variant('unitree_r1', integration_state='unavailable'). | Evaluated in test_unavailable_robot_is_a_retryable_503; state changes may affect later calls. | variant |
| 210 | with _client(FakeRosFeed(), FixedActiveRegistry("booster_t2", adapters=[BoosterT2Adapter(), variant])) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 211 | detail = _error(client.get("/api/robots/unitree_r1/telemetry"), "ROBOT_UNAVAILABLE") | Assignment / annotation | Updates detail from _error(client.get('/api/robots/unitree_r1/telemetry'), 'ROBOT_UNAVAILABLE'). | Evaluated in test_unavailable_robot_is_a_retryable_503; state changes may affect later calls. | detail |
| 212 | assert detail["retryable"] is True | Assertion | Checks detail['retryable'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 213 | _error(client.post("/api/robots/active/unitree_r1"), "ROBOT_UNAVAILABLE") | Function or method call | Applies _error to client.post('/api/robots/active/unitree_r1'), 'ROBOT_UNAVAILABLE'. | Runs when test_unavailable_robot_is_a_retryable_503 reaches the expression. | _error |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | # ---- Booster through the canonical routes ------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 | def test_booster_status_and_capabilities(ros_client): | Function definition | Binds test_booster_status_and_capabilities with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_status_and_capabilities |
| 220 | status = ros_client.get("/api/robots/booster_t2/status").json() | Assignment / annotation | Updates status from ros_client.get('/api/robots/booster_t2/status').json(). | Evaluated in test_booster_status_and_capabilities; state changes may affect later calls. | status |
| 221 | assert status["robot_id"] == "booster_t2" and status["selected"] is True | Assertion | Checks status['robot_id'] == 'booster_t2' and status['selected'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 222 | assert status["source"] == "ROS" and status["execution_mode"] == "DRY_RUN" | Assertion | Checks status['source'] == 'ROS' and status['execution_mode'] == 'DRY_RUN'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 223 | paths = {p["key"]: p for p in status["paths"]} | Assignment / annotation | Updates paths from {p['key']: p for p in status['paths']}. | Evaluated in test_booster_status_and_capabilities; state changes may affect later calls. | paths |
| 224 | assert all(p["available"] and p["error_code"] is None for k, p in paths.items() if k != "navigation") | Assertion | Checks all((p['available'] and p['error_code'] is None for k, p in paths.items() if k != 'navigation')). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 225 | assert paths["navigation"]["error_code"] == "CAPABILITY_UNSUPPORTED"  # Stage 26: no navigation interface | Assertion | Checks paths['navigation']['error_code'] == 'CAPABILITY_UNSUPPORTED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 226 | caps = ros_client.get("/api/robots/booster_t2/capabilities").json() | Assignment / annotation | Updates caps from ros_client.get('/api/robots/booster_t2/capabilities').json(). | Evaluated in test_booster_status_and_capabilities; state changes may affect later calls. | caps |
| 227 | support = {c["key"]: c["support"] for c in caps["capabilities"]} | Assignment / annotation | Updates support from {c['key']: c['support'] for c in caps['capabilities']}. | Evaluated in test_booster_status_and_capabilities; state changes may affect later calls. | support |
| 228 | assert support == { | Assertion | Checks support == {'telemetry': 'supported', 'teleop': 'supported', 'motions': 'supported', 'sensors': 'supported', 'perception': 'unsupported', 'navigation…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 229 | "telemetry": "supported", "teleop": "supported", "motions": "supported", "sensors": "supported", | Statement / continuation | Contributes "telemetry": "supported", "teleop": "supported", "motions": "supported", "sensors": "supported", to the surrounding expression, declaration or configuration. | Interpreted in test_booster_status_and_capabilities; effects depend on adjacent lines. | Enclosing construct |
| 230 | "perception": "unsupported", "navigation": "unsupported", "manipulation": "supported", | Statement / continuation | Contributes "perception": "unsupported", "navigation": "unsupported", "manipulation": "supported", to the surrounding expression, declaration or configuration. | Interpreted in test_booster_status_and_capabilities; effects depend on adjacent lines. | Enclosing construct |
| 231 | "audio": "unsupported", "ai": "unsupported", | Statement / continuation | Contributes "audio": "unsupported", "ai": "unsupported", to the surrounding expression, declaration or configuration. | Interpreted in test_booster_status_and_capabilities; effects depend on adjacent lines. | Enclosing construct |
| 232 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 233 | legacy = [{k: v for k, v in c.items() if k != "robot_id"} for c in ros_client.get("/api/capabilities").json()] | Assignment / annotation | Updates legacy from [{k: v for k, v in c.items() if k != 'robot_id'} for c in ros_client.get('/api/capabilities').json()]. | Evaluated in test_booster_status_and_capabilities; state changes may affect later calls. | legacy |
| 234 | assert caps["runtime"] == legacy | Assertion | Checks caps['runtime'] == legacy. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 237 | def test_mock_mode_reports_mock_execution(mock_client): | Function definition | Binds test_mock_mode_reports_mock_execution with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_mock_mode_reports_mock_execution |
| 238 | assert mock_client.get("/api/robots/booster_t2/status").json()["execution_mode"] == "MOCK" | Assertion | Checks mock_client.get('/api/robots/booster_t2/status').json()['execution_mode'] == 'MOCK'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 | def _without_time(payload): | Function definition | Binds _without_time with arguments payload . | Defines the callable during module or class initialization; body runs on invocation. | _without_time |
| 242 | volatile = {"server_time", "uptime_s", "age_ms", "last_update"} | Assignment / annotation | Updates volatile from {'server_time', 'uptime_s', 'age_ms', 'last_update'}. | Evaluated in _without_time; state changes may affect later calls. | volatile |
| 243 | if isinstance(payload, dict): | Conditional | Checks isinstance(payload, dict). | Only the matching branch executes in _without_time. | Branch body |
| 244 | return {k: _without_time(v) for k, v in payload.items() if k not in volatile} | Return | Exits with {k: _without_time(v) for k, v in payload.items() if k not in volatile}. | Control and any result return to the caller. | Caller |
| 245 | if isinstance(payload, list): | Conditional | Checks isinstance(payload, list). | Only the matching branch executes in _without_time. | Branch body |
| 246 | return [_without_time(v) for v in payload] | Return | Exits with [_without_time(v) for v in payload]. | Control and any result return to the caller. | Caller |
| 247 | return payload | Return | Exits with payload. | Control and any result return to the caller. | Caller |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 | def _shape(payload): | Function definition | Binds _shape with arguments payload . | Defines the callable during module or class initialization; body runs on invocation. | _shape |
| 251 | """Keys and types only: for simulated live measurements that move between two reads.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 252 | if isinstance(payload, dict): | Conditional | Checks isinstance(payload, dict). | Only the matching branch executes in _shape. | Branch body |
| 253 | return {k: _shape(v) for k, v in payload.items()} | Return | Exits with {k: _shape(v) for k, v in payload.items()}. | Control and any result return to the caller. | Caller |
| 254 | if isinstance(payload, list): | Conditional | Checks isinstance(payload, list). | Only the matching branch executes in _shape. | Branch body |
| 255 | return [_shape(v) for v in payload] | Return | Exits with [_shape(v) for v in payload]. | Control and any result return to the caller. | Caller |
| 256 | return type(payload).__name__ if not isinstance(payload, (int, float)) else "number" | Return | Exits with type(payload).__name__ if not isinstance(payload, (int, float)) else 'number'. | Control and any result return to the caller. | Caller |
| 257 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 258 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 259 | def _comparable(payload): | Function definition | Binds _comparable with arguments payload . | Defines the callable during module or class initialization; body runs on invocation. | _comparable |
| 260 | """Exact everywhere except the mock's moving IMU and joint values (compared by shape).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 261 | payload = _without_time(payload) | Assignment / annotation | Updates payload from _without_time(payload). | Evaluated in _comparable; state changes may affect later calls. | payload |
| 262 | state = payload.get("robot_state") if isinstance(payload, dict) else None | Assignment / annotation | Updates state from payload.get('robot_state') if isinstance(payload, dict) else None. | Evaluated in _comparable; state changes may affect later calls. | state |
| 263 | if isinstance(state, dict): | Conditional | Checks isinstance(state, dict). | Only the matching branch executes in _comparable. | Branch body |
| 264 | state = dict(state) | Assignment / annotation | Updates state from dict(state). | Evaluated in _comparable; state changes may affect later calls. | state |
| 265 | for live in ("imu", "joints"): | Iteration | Binds live for members of ('imu', 'joints'). | Repeats the enclosed operations in _comparable. | Loop body |
| 266 | if live in state: | Conditional | Checks live in state. | Only the matching branch executes in _comparable. | Branch body |
| 267 | state[live] = _shape(state[live]) | Assignment / annotation | Updates state[live] from _shape(state[live]). | Evaluated in _comparable; state changes may affect later calls. | state[live] |
| 268 | payload = {**payload, "robot_state": state} | Assignment / annotation | Updates payload from {**payload, 'robot_state': state}. | Evaluated in _comparable; state changes may affect later calls. | payload |
| 269 | return payload | Return | Exits with payload. | Control and any result return to the caller. | Caller |
| 270 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 271 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 272 | @pytest.mark.parametrize( | Function or method call | Applies pytest.mark.parametrize to 'canonical,legacy', [('telemetry', '/api/status'), ('teleop/status', '/api/teleop/status'), ('motions/catalog', '/api/motions/catalog'), ('motio…. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 273 | "canonical,legacy", | Statement / continuation | Contributes "canonical,legacy", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 274 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 275 | ("telemetry", "/api/status"), | Statement / continuation | Contributes ("telemetry", "/api/status"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 276 | ("teleop/status", "/api/teleop/status"), | Statement / continuation | Contributes ("teleop/status", "/api/teleop/status"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 277 | ("motions/catalog", "/api/motions/catalog"), | Statement / continuation | Contributes ("motions/catalog", "/api/motions/catalog"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 278 | ("motions/log", "/api/motions/log"), | Statement / continuation | Contributes ("motions/log", "/api/motions/log"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 279 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 280 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 281 | @pytest.mark.parametrize("robot", ["booster_t2", "active"]) | Function or method call | Applies pytest.mark.parametrize to 'robot', ['booster_t2', 'active']. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 282 | def test_canonical_reads_match_the_legacy_aliases(mock_client, canonical, legacy, robot): | Function definition | Binds test_canonical_reads_match_the_legacy_aliases with arguments mock_client, canonical, legacy, robot . | Defines the callable during module or class initialization; body runs on invocation. | test_canonical_reads_match_the_legacy_aliases |
| 283 | mock_client.post("/api/motions/wave_hand/request") | Function or method call | Applies mock_client.post to '/api/motions/wave_hand/request'. | Runs when test_canonical_reads_match_the_legacy_aliases reaches the expression. | mock_client.post |
| 284 | response = mock_client.get(f"/api/robots/{robot}/{canonical}") | Assignment / annotation | Updates response from mock_client.get(f'/api/robots/{robot}/{canonical}'). | Evaluated in test_canonical_reads_match_the_legacy_aliases; state changes may affect later calls. | response |
| 285 | assert response.status_code == 200 | Assertion | Checks response.status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 286 | assert _comparable(response.json()) == _comparable(mock_client.get(legacy).json()) | Assertion | Checks _comparable(response.json()) == _comparable(mock_client.get(legacy).json()). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 287 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 288 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 289 | def test_robot_scoped_reads_name_their_robot(mock_client): | Function definition | Binds test_robot_scoped_reads_name_their_robot with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_robot_scoped_reads_name_their_robot |
| 290 | for suffix in READS: | Iteration | Binds suffix for members of READS. | Repeats the enclosed operations in test_robot_scoped_reads_name_their_robot. | Loop body |
| 291 | payload = mock_client.get(f"/api/robots/booster_t2/{suffix}").json() | Assignment / annotation | Updates payload from mock_client.get(f'/api/robots/booster_t2/{suffix}').json(). | Evaluated in test_robot_scoped_reads_name_their_robot; state changes may affect later calls. | payload |
| 292 | for item in payload if isinstance(payload, list) else [payload]: | Iteration | Binds item for members of payload if isinstance(payload, list) else [payload]. | Repeats the enclosed operations in test_robot_scoped_reads_name_their_robot. | Loop body |
| 293 | assert item["robot_id"] == "booster_t2", suffix | Assertion | Checks item['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 294 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 295 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 296 | def test_explicit_booster_command_reaches_only_the_booster_path(live_ros_client, ros_feed): | Function definition | Binds test_explicit_booster_command_reaches_only_the_booster_path with arguments live_ros_client, ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_explicit_booster_command_reaches_only_the_booster_path |
| 297 | result = live_ros_client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.2, "request_id": "op-7"}).json() | Assignment / annotation | Updates result from live_ros_client.post('/api/robots/booster_t2/teleop/cmd-vel', json={'vx': 0.2, 'request_id': 'op-7'}).json(). | Evaluated in test_explicit_booster_command_reaches_only_the_booster_path; state changes may affect later calls. | result |
| 298 | assert result == { | Assertion | Checks result == {'robot_id': 'booster_t2', 'command': 'cmd_vel', 'accepted': True, 'execution_mode': 'DRY_RUN', 'request_id': 'op-7', 'message': 'cmd_vel f…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 299 | "robot_id": "booster_t2", "command": "cmd_vel", "accepted": True, "execution_mode": "DRY_RUN", | Statement / continuation | Contributes "robot_id": "booster_t2", "command": "cmd_vel", "accepted": True, "execution_mode": "DRY_RUN", to the surrounding expression, declaration or configuration. | Interpreted in test_explicit_booster_command_reaches_only_the_booster_path; effects depend on adjacent lines. | Enclosing construct |
| 300 | "request_id": "op-7", "message": "cmd_vel forwarded to teleop core", "forwarded": True, "source": "ROS", | Statement / continuation | Contributes "request_id": "op-7", "message": "cmd_vel forwarded to teleop core", "forwarded": True, "source": "ROS", to the surrounding expression, declaration or configuration. | Interpreted in test_explicit_booster_command_reaches_only_the_booster_path; effects depend on adjacent lines. | Enclosing construct |
| 301 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 302 | assert ros_feed.published == [("cmd_vel", 0.2, 0.0, 0.0)] | Assertion | Checks ros_feed.published == [('cmd_vel', 0.2, 0.0, 0.0)]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 303 | stop = live_ros_client.post("/api/robots/booster_t2/teleop/stop", json={"request_id": "op-8"}).json() | Assignment / annotation | Updates stop from live_ros_client.post('/api/robots/booster_t2/teleop/stop', json={'request_id': 'op-8'}).json(). | Evaluated in test_explicit_booster_command_reaches_only_the_booster_path; state changes may affect later calls. | stop |
| 304 | assert stop["command"] == "stop" and stop["request_id"] == "op-8" | Assertion | Checks stop['command'] == 'stop' and stop['request_id'] == 'op-8'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 305 | record = live_ros_client.post("/api/robots/booster_t2/motions/wave_hand/request", json={"request_id": "op-9"}).json() | Assignment / annotation | Updates record from live_ros_client.post('/api/robots/booster_t2/motions/wave_hand/request', json={'request_id': 'op-9'}).json(). | Evaluated in test_explicit_booster_command_reaches_only_the_booster_path; state changes may affect later calls. | record |
| 306 | assert record["robot_id"] == "booster_t2" and record["command"] == "motion_request" | Assertion | Checks record['robot_id'] == 'booster_t2' and record['command'] == 'motion_request'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 307 | assert record["request_id"] == "op-9" and record["execution_mode"] == "DRY_RUN" | Assertion | Checks record['request_id'] == 'op-9' and record['execution_mode'] == 'DRY_RUN'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 308 | assert record["accepted"] is (record["state"] == "VALIDATED") | Assertion | Checks record['accepted'] is (record['state'] == 'VALIDATED'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 309 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 310 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 311 | def test_legacy_command_aliases_keep_their_behaviour(ros_client, ros_feed): | Function definition | Binds test_legacy_command_aliases_keep_their_behaviour with arguments ros_client, ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_legacy_command_aliases_keep_their_behaviour |
| 312 | result = ros_client.post("/api/teleop/stop").json() | Assignment / annotation | Updates result from ros_client.post('/api/teleop/stop').json(). | Evaluated in test_legacy_command_aliases_keep_their_behaviour; state changes may affect later calls. | result |
| 313 | assert result["robot_id"] == "booster_t2" and result["forwarded"] is True and result["request_id"] is None | Assertion | Checks result['robot_id'] == 'booster_t2' and result['forwarded'] is True and (result['request_id'] is None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 314 | assert ros_feed.published == [("cmd_vel", 0.0, 0.0, 0.0), ("deadman", False), ("execute", False)] | Assertion | Checks ros_feed.published == [('cmd_vel', 0.0, 0.0, 0.0), ('deadman', False), ('execute', False)]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 315 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 316 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 317 | @pytest.mark.parametrize("suffix,body", COMMANDS) | Function or method call | Applies pytest.mark.parametrize to 'suffix,body', COMMANDS. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 318 | def test_commands_must_name_their_robot(ros_client, ros_feed, suffix, body): | Function definition | Binds test_commands_must_name_their_robot with arguments ros_client, ros_feed, suffix, body . | Defines the callable during module or class initialization; body runs on invocation. | test_commands_must_name_their_robot |
| 319 | _error(_post(ros_client, f"/api/robots/active/{suffix}", body), "EXPLICIT_ROBOT_REQUIRED") | Function or method call | Applies _error to _post(ros_client, f'/api/robots/active/{suffix}', body), 'EXPLICIT_ROBOT_REQUIRED'. | Runs when test_commands_must_name_their_robot reaches the expression. | _error |
| 320 | assert ros_feed.published == [] | Assertion | Checks ros_feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 321 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 | def test_active_alias_never_relabels_another_robots_data(mismatch_client): | Function definition | Binds test_active_alias_never_relabels_another_robots_data with arguments mismatch_client . | Defines the callable during module or class initialization; body runs on invocation. | test_active_alias_never_relabels_another_robots_data |
| 324 | """Active robot Unitree R1, feed Booster T2: the alias reads Unitree, which has no data.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 325 | response = mismatch_client.get("/api/robots/active/telemetry") | Assignment / annotation | Updates response from mismatch_client.get('/api/robots/active/telemetry'). | Evaluated in test_active_alias_never_relabels_another_robots_data; state changes may affect later calls. | response |
| 326 | _error(response, "ROBOT_INTEGRATION_PENDING") | Function or method call | Applies _error to response, 'ROBOT_INTEGRATION_PENDING'. | Runs when test_active_alias_never_relabels_another_robots_data reaches the expression. | _error |
| 327 | assert "booster_t2" not in response.text | Assertion | Checks 'booster_t2' not in response.text. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 328 | # Booster's own data stays readable by its explicit id, labelled Booster. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 329 | assert mismatch_client.get("/api/robots/booster_t2/telemetry").json()["robot_id"] == "booster_t2" | Assertion | Checks mismatch_client.get('/api/robots/booster_t2/telemetry').json()['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 330 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 331 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 332 | # ---- common error body ------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 333 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 334 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 335 | @pytest.mark.parametrize( | Function or method call | Applies pytest.mark.parametrize to 'method,url,body,code', [('GET', '/api/robots/nope', None, 'ROBOT_NOT_FOUND'), ('GET', '/api/robots/unitree_r1/telemetry', None, 'ROBOT_INTEGRAT…. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 336 | "method,url,body,code", | Statement / continuation | Contributes "method,url,body,code", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 337 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 338 | ("GET", "/api/robots/nope", None, "ROBOT_NOT_FOUND"), | Statement / continuation | Contributes ("GET", "/api/robots/nope", None, "ROBOT_NOT_FOUND"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 339 | ("GET", "/api/robots/unitree_r1/telemetry", None, "ROBOT_INTEGRATION_PENDING"), | Statement / continuation | Contributes ("GET", "/api/robots/unitree_r1/telemetry", None, "ROBOT_INTEGRATION_PENDING"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 340 | ("POST", "/api/robots/unitree_r1/teleop/stop", None, "ROBOT_INTEGRATION_PENDING"), | Statement / continuation | Contributes ("POST", "/api/robots/unitree_r1/teleop/stop", None, "ROBOT_INTEGRATION_PENDING"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 341 | ("POST", "/api/robots/active/teleop/stop", None, "EXPLICIT_ROBOT_REQUIRED"), | Statement / continuation | Contributes ("POST", "/api/robots/active/teleop/stop", None, "EXPLICIT_ROBOT_REQUIRED"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 342 | ("POST", "/api/teleop/cmd-vel", {"vx": 9.0}, "COMMAND_REJECTED"), | Statement / continuation | Contributes ("POST", "/api/teleop/cmd-vel", {"vx": 9.0}, "COMMAND_REJECTED"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 343 | ("POST", "/api/teleop/cmd-vel", {"vx": "fast"}, "INVALID_REQUEST"), | Statement / continuation | Contributes ("POST", "/api/teleop/cmd-vel", {"vx": "fast"}, "INVALID_REQUEST"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 344 | ("POST", "/api/teleop/stop", {"request_id": "has space"}, "INVALID_REQUEST"), | Statement / continuation | Contributes ("POST", "/api/teleop/stop", {"request_id": "has space"}, "INVALID_REQUEST"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 345 | ("POST", "/api/motions/wave_hand/request", {"mode": "physical"}, "COMMAND_DISABLED"), | Statement / continuation | Contributes ("POST", "/api/motions/wave_hand/request", {"mode": "physical"}, "COMMAND_DISABLED"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 346 | ("POST", "/api/motions/no_such_action/request", None, "NOT_FOUND"), | Statement / continuation | Contributes ("POST", "/api/motions/no_such_action/request", None, "NOT_FOUND"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 347 | ("GET", "/api/no/such/route", None, "NOT_FOUND"), | Statement / continuation | Contributes ("GET", "/api/no/such/route", None, "NOT_FOUND"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 348 | ("DELETE", "/api/status", None, "METHOD_NOT_ALLOWED"), | Statement / continuation | Contributes ("DELETE", "/api/status", None, "METHOD_NOT_ALLOWED"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 349 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 350 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 351 | def test_every_error_has_the_common_body(live_ros_client, method, url, body, code): | Function definition | Binds test_every_error_has_the_common_body with arguments live_ros_client, method, url, body, code . | Defines the callable during module or class initialization; body runs on invocation. | test_every_error_has_the_common_body |
| 352 | _error(live_ros_client.request(method, url, json=body), code) | Function or method call | Applies _error to live_ros_client.request(method, url, json=body), code. | Runs when test_every_error_has_the_common_body reaches the expression. | _error |
| 353 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 354 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 355 | def test_non_finite_input_is_an_invalid_request_not_a_500(ros_client): | Function definition | Binds test_non_finite_input_is_an_invalid_request_not_a_500 with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_non_finite_input_is_an_invalid_request_not_a_500 |
| 356 | response = ros_client.post("/api/teleop/cmd-vel", content='{"vx": NaN}', headers={"Content-Type": "application/json"}) | Assignment / annotation | Updates response from ros_client.post('/api/teleop/cmd-vel', content='{"vx": NaN}', headers={'Content-Type': 'application/json'}). | Evaluated in test_non_finite_input_is_an_invalid_request_not_a_500; state changes may affect later calls. | response |
| 357 | detail = _error(response, "INVALID_REQUEST") | Assignment / annotation | Updates detail from _error(response, 'INVALID_REQUEST'). | Evaluated in test_non_finite_input_is_an_invalid_request_not_a_500; state changes may affect later calls. | detail |
| 358 | assert detail["details"]["errors"][0]["loc"] == ["body", "vx"] | Assertion | Checks detail['details']['errors'][0]['loc'] == ['body', 'vx']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 359 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 360 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 361 | def test_runtime_failure_is_retryable(ros_client, ros_feed): | Function definition | Binds test_runtime_failure_is_retryable with arguments ros_client, ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_runtime_failure_is_retryable |
| 362 | ros_feed.fail = True | Assignment / annotation | Updates ros_feed.fail from True. | Evaluated in test_runtime_failure_is_retryable; state changes may affect later calls. | ros_feed.fail |
| 363 | detail = _error(ros_client.post("/api/robots/booster_t2/teleop/stop"), "RUNTIME_UNAVAILABLE") | Assignment / annotation | Updates detail from _error(ros_client.post('/api/robots/booster_t2/teleop/stop'), 'RUNTIME_UNAVAILABLE'). | Evaluated in test_runtime_failure_is_retryable; state changes may affect later calls. | detail |
| 364 | assert detail["robot_id"] == "booster_t2" and detail["retryable"] is True | Assertion | Checks detail['robot_id'] == 'booster_t2' and detail['retryable'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 365 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 366 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 367 | def test_target_mismatch_uses_the_common_body(mismatch_client, mismatch_feed): | Function definition | Binds test_target_mismatch_uses_the_common_body with arguments mismatch_client, mismatch_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_target_mismatch_uses_the_common_body |
| 368 | detail = _error(mismatch_client.post("/api/robots/booster_t2/teleop/stop"), "ROBOT_COMMAND_TARGET_MISMATCH") | Assignment / annotation | Updates detail from _error(mismatch_client.post('/api/robots/booster_t2/teleop/stop'), 'ROBOT_COMMAND_TARGET_MISMATCH'). | Evaluated in test_target_mismatch_uses_the_common_body; state changes may affect later calls. | detail |
| 369 | assert detail["robot_id"] == "booster_t2" | Assertion | Checks detail['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 370 | assert detail["details"] == {"active_robot_id": "unitree_r1", "command_robot_id": "booster_t2", "command": "stop"} | Assertion | Checks detail['details'] == {'active_robot_id': 'unitree_r1', 'command_robot_id': 'booster_t2', 'command': 'stop'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 371 | assert mismatch_feed.published == [] | Assertion | Checks mismatch_feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 372 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 373 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 374 | def test_local_only_rejection_uses_the_common_body(): | Function definition | Binds test_local_only_rejection_uses_the_common_body with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_local_only_rejection_uses_the_common_body |
| 375 | app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=True, mock_scenario='idle'), run_background=False). | Evaluated in test_local_only_rejection_uses_the_common_body; state changes may affect later calls. | app |
| 376 | with TestClient(app, base_url="http://192.168.1.20:8000", client=("192.168.1.30", 50000)) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 377 | _error(client.get("/api/robots"), "LOCAL_ONLY") | Function or method call | Applies _error to client.get('/api/robots'), 'LOCAL_ONLY'. | Runs when test_local_only_rejection_uses_the_common_body reaches the expression. | _error |
| 378 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 379 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 380 | # ---- models and OpenAPI ----------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 381 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 382 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 383 | def test_command_results_share_the_outcome_model(): | Function definition | Binds test_command_results_share_the_outcome_model with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_command_results_share_the_outcome_model |
| 384 | assert issubclass(CommandResult, CommandOutcome) | Assertion | Checks issubclass(CommandResult, CommandOutcome). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 385 | assert issubclass(MotionRequestRecord, CommandOutcome) | Assertion | Checks issubclass(MotionRequestRecord, CommandOutcome). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 386 | for field in ("robot_id", "command", "accepted", "execution_mode"): | Iteration | Binds field for members of ('robot_id', 'command', 'accepted', 'execution_mode'). | Repeats the enclosed operations in test_command_results_share_the_outcome_model. | Loop body |
| 387 | assert CommandOutcome.model_fields[field].is_required() | Assertion | Checks CommandOutcome.model_fields[field].is_required(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 388 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 389 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 390 | def test_openapi_marks_legacy_aliases_and_documents_errors(mock_client): | Function definition | Binds test_openapi_marks_legacy_aliases_and_documents_errors with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_openapi_marks_legacy_aliases_and_documents_errors |
| 391 | paths = mock_client.app.openapi()["paths"] | Assignment / annotation | Updates paths from mock_client.app.openapi()['paths']. | Evaluated in test_openapi_marks_legacy_aliases_and_documents_errors; state changes may affect later calls. | paths |
| 392 | legacy = [p for p in paths if p in ("/api/status", "/api/capabilities") or p.startswith(("/api/teleop", "/api/motions"))] | Assignment / annotation | Updates legacy from [p for p in paths if p in ('/api/status', '/api/capabilities') or p.startswith(('/api/teleop', '/api/motions'))]. | Evaluated in test_openapi_marks_legacy_aliases_and_documents_errors; state changes may affect later calls. | legacy |
| 393 | assert len(legacy) == 10 | Assertion | Checks len(legacy) == 10. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 394 | for path, ops in paths.items(): | Iteration | Binds (path, ops) for members of paths.items(). | Repeats the enclosed operations in test_openapi_marks_legacy_aliases_and_documents_errors. | Loop body |
| 395 | if not path.startswith("/api"): | Conditional | Checks not path.startswith('/api'). | Only the matching branch executes in test_openapi_marks_legacy_aliases_and_documents_errors. | Branch body |
| 396 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in test_openapi_marks_legacy_aliases_and_documents_errors; effects depend on adjacent lines. | Enclosing construct |
| 397 | for op in ops.values(): | Iteration | Binds op for members of ops.values(). | Repeats the enclosed operations in test_openapi_marks_legacy_aliases_and_documents_errors. | Loop body |
| 398 | assert op.get("deprecated", False) is (path in legacy), path | Assertion | Checks op.get('deprecated', False) is (path in legacy). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 399 | for status in ("404", "409", "422", "503"): | Iteration | Binds status for members of ('404', '409', '422', '503'). | Repeats the enclosed operations in test_openapi_marks_legacy_aliases_and_documents_errors. | Loop body |
| 400 | ref = op["responses"][status]["content"]["application/json"]["schema"]["$ref"] | Assignment / annotation | Updates ref from op['responses'][status]['content']['application/json']['schema']['$ref']. | Evaluated in test_openapi_marks_legacy_aliases_and_documents_errors; state changes may affect later calls. | ref |
| 401 | assert ref.endswith("/ApiErrorResponse"), (path, status) | Assertion | Checks ref.endswith('/ApiErrorResponse'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 402 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 403 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 404 | # ---- architecture: route modules resolve robots only through the common lookup ---------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 405 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 406 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 407 | def test_route_modules_do_not_import_adapters_or_hard_code_robot_ids(): | Function definition | Binds test_route_modules_do_not_import_adapters_or_hard_code_robot_ids with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_route_modules_do_not_import_adapters_or_hard_code_robot_ids |
| 408 | offenders = [] | Assignment / annotation | Updates offenders from []. | Evaluated in test_route_modules_do_not_import_adapters_or_hard_code_robot_ids; state changes may affect later calls. | offenders |
| 409 | for path in sorted(API_DIR.glob("*.py")): | Iteration | Binds path for members of sorted(API_DIR.glob('*.py')). | Repeats the enclosed operations in test_route_modules_do_not_import_adapters_or_hard_code_robot_ids. | Loop body |
| 410 | tree = ast.parse(path.read_text(encoding="utf-8")) | API call | Invokes path.read_text with the resolved arguments. | encoding='utf-8'. Runs in test_route_modules_do_not_import_adapters_or_hard_code_robot_ids. | path.read_text |
| 411 | for node in ast.walk(tree): | Iteration | Binds node for members of ast.walk(tree). | Repeats the enclosed operations in test_route_modules_do_not_import_adapters_or_hard_code_robot_ids. | Loop body |
| 412 | if isinstance(node, ast.ImportFrom) and (node.module or "").startswith("app.robots"): | Conditional | Checks isinstance(node, ast.ImportFrom) and (node.module or '').startswith('app.robots'). | Only the matching branch executes in test_route_modules_do_not_import_adapters_or_hard_code_robot_ids. | Branch body |
| 413 | offenders.append(f"{path.name}:{node.lineno} imports {node.module}") | Function or method call | Applies offenders.append to f'{path.name}:{node.lineno} imports {node.module}'. | Runs when test_route_modules_do_not_import_adapters_or_hard_code_robot_ids reaches the expression. | offenders.append |
| 414 | if isinstance(node, ast.Constant) and node.value in KNOWN_ROBOT_IDS: | Conditional | Checks isinstance(node, ast.Constant) and node.value in KNOWN_ROBOT_IDS. | Only the matching branch executes in test_route_modules_do_not_import_adapters_or_hard_code_robot_ids. | Branch body |
| 415 | offenders.append(f"{path.name}:{node.lineno} hard-codes {node.value!r}") | Function or method call | Applies offenders.append to f'{path.name}:{node.lineno} hard-codes {node.value!r}'. | Runs when test_route_modules_do_not_import_adapters_or_hard_code_robot_ids reaches the expression. | offenders.append |
| 416 | assert offenders == [] | Assertion | Checks offenders == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |

