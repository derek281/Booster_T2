"""Stage 28: robot-neutral AI context and task orchestration through the common services and their guards."""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Optional

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from app.config.settings import Settings
from app.main import create_app
from app.models.ai_tasks import AiContext, PlanProposal, ProposedStep, TaskProposalRequest
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.booster_t2.actions import load_action_package
from app.robots.registry import RobotRegistry
from app.robots.unitree_r1 import UnitreeR1Adapter
from tests.ai_fakes import ScriptedPlanner, steps
from tests.conftest import LOCAL, FakeRosFeed
from tests.test_booster_motion_simulation import FakeClock
from tests.test_manipulation import t2_cache
from tests.test_sensors import SpyFactory

APP = Path(__file__).resolve().parents[1] / "app"
actions = load_action_package()


class SwitchableBackend(actions.MockActionBackend):
    """The Booster simulation backend, which a test can take down."""

    down: Optional[str] = None

    def unavailable_reason(self):  # type: ignore[no-untyped-def]
        return self.down or super().unavailable_reason()


class World:
    """Booster (simulation on a fake clock) and Unitree, one app; nothing reaches a robot."""

    def __init__(self, cache=None, live=True, unitree=None, scenario="success"):
        self.clock = FakeClock()
        self.backend = SwitchableBackend(scenario)
        booster = BoosterT2Adapter(action_port_factory=lambda: actions.create_port(simulation=self.backend, clock=self.clock))
        self.feed = FakeRosFeed().robot_live() if live else FakeRosFeed()
        if cache is not None:
            self.feed.cache = cache
        self.app = create_app(Settings(mock_mode=False), feed=self.feed, run_background=False,
                              registry=RobotRegistry([booster, unitree or UnitreeR1Adapter()]))
        self.client = TestClient(self.app, **LOCAL)

    def __enter__(self):
        self.client.__enter__()
        return self

    def __exit__(self, *exc):
        self.client.__exit__(*exc)

    @property
    def tasks(self):
        return self.app.state.services.tasks

    def plan(self, intent, mode="dry_run", robot="booster_t2"):
        r = self.client.post(f"/api/robots/{robot}/ai/tasks", json={"intent": intent, "mode": mode})
        assert r.status_code == 200, r.text
        return r.json()

    def run(self, task, robot=None):
        return self.client.post(f"/api/robots/{robot or task['robot_id']}/ai/tasks/{task['task_id']}/run")

    def get(self, task, robot=None):
        return self.client.get(f"/api/robots/{robot or task['robot_id']}/ai/tasks/{task['task_id']}")

    def select(self, robot):
        assert self.client.post(f"/api/robots/active/{robot}").status_code == 200

    def motion_log(self, robot="booster_t2"):
        return self.client.get(f"/api/robots/{robot}/motions/log").json()

    def context(self, robot="booster_t2") -> AiContext:
        r = self.client.get(f"/api/robots/{robot}/ai/context")
        assert r.status_code == 200, r.text
        return AiContext.model_validate(r.json())


@pytest.fixture
def world():
    with World() as w:
        yield w


def code(response):
    return response.status_code, response.json()["detail"]["code"]


def statuses(task):
    return [s["status"] for s in task["steps"]]


# ---- context: common state only, per robot ------------------------------------------------------


def test_booster_context_is_common_state_and_catalog_actions_only(world):
    ctx = world.context()
    assert ctx.robot_id == "booster_t2" and ctx.selected and ctx.software_commands_allowed
    assert ctx.capabilities["manipulation"] == "supported" and ctx.capabilities["navigation"] == "unsupported"
    by_id = {(a.domain, a.action_id): a for a in ctx.actions}
    assert ("motion", "wave_hand") in by_id and ("manipulation", "hand_open_left") in by_id
    assert ("motion", "hand_open_left") not in by_id  # each action in one domain
    assert by_id[("motion", "mode_damping")].protected
    assert all("physical" not in a.modes for a in ctx.actions)
    assert not ctx.physical_execution_allowed and "hardware_accepted" in ctx.physical_reasons
    assert {s.key for s in ctx.sections} == {"health", "sensors", "safety", "perception", "navigation", "manipulation"}
    dump = ctx.model_dump_json()
    for vendor in ("sdk_call", "t2_support", "fsm_id", "api_id", "ChangeMode", "B1LocoClient", "rt/", "/low_state"):
        assert vendor not in dump, vendor


def test_unitree_context_has_its_own_capabilities_and_builds_nothing():
    factory = SpyFactory()
    with World(unitree=UnitreeR1Adapter(runtime_factory=factory)) as w:
        ctx = w.context("unitree_r1")
        w.client.get("/api/robots/unitree_r1/ai/tasks")
        w.plan("wave", "simulate", robot="unitree_r1")
    ids = {a.action_id for a in ctx.actions}
    assert ctx.robot_id == "unitree_r1" and not ctx.selected
    assert {"zero_torque", "damp", "stand_to_lie", "wave_hand_continuous"} <= ids
    assert not ids & {"wave_hand", "mode_damping", "hand_open_left"}  # no Booster action on Unitree
    assert ctx.capabilities["manipulation"] == "integration_pending"
    assert {a.action_id for a in ctx.actions if a.protected} == {"zero_torque", "damp", "stand_to_lie"}
    assert ctx.software_commands_code == "ROBOT_COMMAND_TARGET_MISMATCH"
    assert factory.calls == 0


def test_the_ai_conversation_is_robot_scoped(world):
    assert world.client.get("/api/robots/booster_t2/ai/conversation").json()["robot_id"] == "booster_t2"
    assert code(world.client.get("/api/robots/unitree_r1/ai/conversation")) == (409, "ROBOT_INTEGRATION_PENDING")


# ---- proposals: allowlisted resolution ------------------------------------------------------------


def test_valid_one_step_plan_runs_in_dry_run_with_correlated_request_ids(world):
    world.tasks.planner = ScriptedPlanner(steps({"kind": "motion", "action_id": "wave_hand"}))
    task = world.plan("wave")
    assert task["status"] == "READY" and task["planner"] == "scripted"
    done = world.run(task).json()
    assert done["status"] == "COMPLETED" and statuses(done) == ["DONE"]
    [record] = world.motion_log()
    assert record["request_id"] == f"{task['task_id']}-s1" == done["steps"][0]["request_id"]
    assert (record["robot_id"], record["mode"], record["state"], record["physical"]) == ("booster_t2", "dry_run", "VALIDATED", False)
    assert world.backend.starts == [] and world.feed.published == []


def test_multi_step_plan_with_the_mock_planner(world):
    task = world.plan("check status, wave and open the hand")
    assert [s["kind"] for s in task["steps"]] == ["inspect_state", "inspect_state", "inspect_state", "motion", "manipulation", "report"]
    done = world.run(task).json()
    assert done["status"] == "COMPLETED"
    assert [r["action_id"] for r in world.motion_log()] == ["hand_open_left", "wave_hand"]


def test_capability_filtering_unsupported_capability_is_rejected(world):
    for robot in ("booster_t2", "unitree_r1"):
        task = world.plan("go to 1 2", robot=robot)
        assert (task["status"], task["reason"]) == ("REJECTED", "unsupported_capability")
    world.tasks.planner = ScriptedPlanner(steps({"kind": "manipulation", "action_id": "hand_open_left"}))
    task = world.plan("open hand", robot="unitree_r1")  # a Booster action on a robot without manipulation
    assert (task["status"], task["reason"]) == ("REJECTED", "unsupported_capability")
    assert code(world.run(task)) == (409, "COMMAND_DISABLED")
    assert world.motion_log("unitree_r1") == [] and world.motion_log() == []


def test_the_mock_planner_never_substitutes_a_missing_action(world):
    task = world.plan("open the hand", robot="unitree_r1")
    assert [s["kind"] for s in task["steps"]] == ["report", "report"]
    assert "No hand_open action" in task["steps"][0]["description"]


@pytest.mark.parametrize("robot,intent,action", [
    ("booster_t2", "damp the motors", "mode_damping"),
    ("unitree_r1", "zero torque", "zero_torque"),
    ("unitree_r1", "damp", "damp"),
    ("unitree_r1", "lie down", "stand_to_lie"),
])
def test_hazardous_actions_are_blocked(world, robot, intent, action):
    task = world.plan(intent, "dry_run", robot=robot)
    step = next(s for s in task["steps"] if s["kind"] == "motion")
    assert step["action_id"] == action and (step["status"], step["reason"]) == ("BLOCKED", "action_protected")
    assert (task["status"], task["reason"]) == ("REJECTED", "action_protected")
    r = world.run(task)
    assert code(r) == (409, "COMMAND_DISABLED") and r.json()["detail"]["details"]["reason"] == "task_conflict"
    assert world.motion_log(robot) == []


def test_physical_is_rejected_and_the_ai_cannot_enable_it(world):
    task = world.plan("wave", "physical")
    assert (task["status"], task["reason"]) == ("REJECTED", "physical_execution_disabled")
    assert set(statuses(task)) == {"BLOCKED"}
    assert code(world.run(task)) == (409, "COMMAND_DISABLED")
    for extra in ({"physical_enabled": True}, {"hardware_acceptance": "ACCEPTED"}, {"robot_id": "unitree_r1"}):
        assert world.client.post("/api/robots/booster_t2/ai/tasks", json={"intent": "wave", "mode": "dry_run", **extra}).status_code == 422
    assert not world.context().physical_execution_allowed
    assert world.motion_log() == [] and world.backend.starts == []


@pytest.mark.parametrize("raw", [
    steps({"kind": "motion", "action_id": "ChangeMode(RobotMode::kDamping)"}),  # an SDK call, not an id
    steps({"kind": "sdk_call", "method": "WaveHand"}),  # unknown kind
    steps({"kind": "motion", "action_id": "wave_hand", "sdk_method": "WaveHand"}),  # extra field
    steps({"kind": "report", "code": "import os; os.system('x')"}),  # code
    steps({"kind": "motion", "action_id": "wave_hand", "robot_id": "unitree_r1"}),  # retarget
    steps({"kind": "motion"}),  # no action
    steps({"kind": "manipulation", "action_id": "hand_open_left", "joints": [0.1, 0.2]}),  # joints
    {"steps": "wave"},
    "please wave",
    None,
])
def test_malformed_proposals_are_rejected_before_anything_runs(world, raw):
    world.tasks.planner = ScriptedPlanner(raw)
    task = world.plan("anything")
    assert (task["status"], task["reason"], task["steps"]) == ("REJECTED", "invalid_plan", [])
    assert world.motion_log() == []


@pytest.mark.parametrize("action_id", ["WaveHand", "LowCmd", "set_joint", "unitree_r1.wave_hand", "dance_x"])
def test_an_id_outside_the_robot_catalog_is_an_invalid_plan(world, action_id):
    world.tasks.planner = ScriptedPlanner(steps({"kind": "motion", "action_id": action_id}))
    task = world.plan("x")
    assert (task["status"], task["reason"]) == ("REJECTED", "invalid_plan")
    assert world.motion_log() == []


def test_an_empty_plan_is_rejected(world):
    task = world.plan("sing a song")
    assert (task["status"], task["reason"]) == ("REJECTED", "invalid_plan")


def test_a_mode_the_action_does_not_offer_is_blocked(world):
    task = world.plan("open the hand", "simulate")  # Booster hand actions: dry run only
    assert (task["status"], task["reason"]) == ("REJECTED", "mode_not_offered")


# ---- running: simulate, lifecycle, stale, unavailable, failure, cancel ---------------------------------


def test_simulate_runs_through_the_booster_action_port_step_by_step(world):
    task = world.plan("wave", "simulate")
    running = world.run(task).json()
    assert running["status"] == "RUNNING" and statuses(running) == ["DONE", "RUNNING", "VALID"]
    assert [a for _, a in world.backend.starts] == ["wave_hand"]
    assert world.get(task).json()["status"] == "RUNNING"  # reads observe only
    world.clock.advance(60)
    observed = world.get(task).json()
    assert observed["status"] == "WAITING" and statuses(observed) == ["DONE", "DONE", "VALID"]  # next step needs a run
    done = world.run(task).json()
    assert done["status"] == "COMPLETED" and done["steps"][1]["request_state"] == "COMPLETED"
    assert len(world.backend.starts) == 1  # nothing dispatched twice


def test_a_failed_request_fails_the_task_and_skips_the_rest():
    with World(scenario="reject") as w:
        task = w.plan("wave", "simulate")
        failed = w.run(task).json()
    assert (failed["status"], failed["reason"]) == ("FAILED", "request_failed")
    assert statuses(failed) == ["DONE", "FAILED", "SKIPPED"]


def test_a_closure_the_robot_rejects_fails_the_task(world):
    world.tasks.planner = ScriptedPlanner(steps({"kind": "manipulation", "action_id": "hand_grasp_left", "closure": 1.7},
                                                {"kind": "report"}))
    failed = world.run(world.plan("grasp")).json()
    assert failed["status"] == "FAILED" and failed["steps"][0]["request_state"] == "REJECTED"


def test_runtime_unavailable_is_reported(world):
    task = world.plan("wave", "simulate")
    world.backend.down = "simulation service stopped"
    rejected = world.run(task).json()
    assert (rejected["status"], rejected["reason"]) == ("REJECTED", "runtime_unavailable")
    assert "simulation service stopped" in rejected["detail"]
    assert world.backend.starts == []


def test_stale_state_is_not_acted_on():
    with World(cache=t2_cache(age_s=5.0)) as w:
        failed = w.run(w.plan("check status and wave")).json()
    assert (failed["status"], failed["reason"]) == ("FAILED", "stale_context")
    assert failed["steps"][0]["status"] == "FAILED" and all(s == "SKIPPED" for s in statuses(failed)[1:])
    assert w.motion_log() == []


def test_cancellation_stops_orchestration(world):
    task = world.plan("wave and wave", "simulate")
    running = world.run(task).json()
    assert running["status"] == "RUNNING"
    cancelled = world.client.post(f"/api/robots/booster_t2/ai/tasks/{task['task_id']}/cancel").json()
    assert cancelled["status"] == "CANCELLED"
    assert "continues under the robot's own lifecycle" in cancelled["steps"][1]["detail"]
    assert code(world.run(task)) == (409, "COMMAND_DISABLED")
    assert len(world.backend.starts) == 1


def test_one_started_task_at_a_time_per_robot(world):
    first, second = world.plan("wave", "simulate"), world.plan("wave", "simulate")
    assert world.run(first).json()["status"] == "RUNNING"
    r = world.run(second)
    assert code(r) == (409, "COMMAND_DISABLED") and r.json()["detail"]["details"]["reason"] == "task_conflict"


# ---- robots: explicit target, ownership, switch ----------------------------------------------------


def test_commands_need_an_explicit_robot(world):
    assert world.client.get("/api/robots/active/ai/context").json()["robot_id"] == "booster_t2"
    assert code(world.client.post("/api/robots/active/ai/tasks", json={"intent": "wave"})) == (400, "EXPLICIT_ROBOT_REQUIRED")
    task = world.plan("wave")
    assert code(world.client.post(f"/api/robots/active/ai/tasks/{task['task_id']}/run")) == (400, "EXPLICIT_ROBOT_REQUIRED")


def test_a_task_never_executes_on_another_robot(world):
    task = world.plan("wave")
    for verb in ("run", "cancel"):
        assert code(world.client.post(f"/api/robots/unitree_r1/ai/tasks/{task['task_id']}/{verb}")) == (404, "NOT_FOUND")
    assert code(world.get(task, robot="unitree_r1")) == (404, "NOT_FOUND")
    assert world.client.get("/api/robots/unitree_r1/ai/tasks").json()["tasks"] == []
    assert world.motion_log("unitree_r1") == [] and world.motion_log() == []


def test_a_robot_switch_keeps_the_task_with_its_robot_and_sends_nothing(world):
    task = world.plan("wave")
    world.select("unitree_r1")
    waiting = world.run(task).json()
    assert (waiting["status"], waiting["reason"], waiting["robot_id"]) == ("WAITING", "robot_switched", "booster_t2")
    assert world.motion_log() == [] and world.motion_log("unitree_r1") == []
    assert world.context("unitree_r1").current_task is None
    world.select("booster_t2")
    assert world.client.get("/api/robots/booster_t2/ai/tasks").json()["tasks"][0]["task_id"] == task["task_id"]
    assert world.run(task).json()["status"] == "COMPLETED"  # explicit run continues it
    assert [r["robot_id"] for r in world.motion_log()] == ["booster_t2"]


def test_a_task_proposed_for_a_robot_that_is_not_selected_is_validated_not_ready(world):
    task = world.plan("wave", "simulate", robot="unitree_r1")
    assert task["status"] == "VALIDATED" and "not the active robot" in task["detail"]


def test_recent_task_history_is_per_robot_newest_first_and_bounded(world):
    ids = [world.plan("wave")["task_id"] for _ in range(22)]
    world.plan("wave", robot="unitree_r1")
    listed = world.client.get("/api/robots/booster_t2/ai/tasks").json()
    assert [t["task_id"] for t in listed["tasks"]] == ids[::-1][:20]
    assert listed["planner"] == "mock" and "no LLM" in listed["planner_detail"]
    assert {t["robot_id"] for t in world.client.get("/api/robots/unitree_r1/ai/tasks").json()["tasks"]} == {"unitree_r1"}


# ---- models and architecture -------------------------------------------------------------------


def test_a_plan_step_has_no_field_for_sdk_methods_code_or_joints():
    assert set(ProposedStep.model_fields) == {"kind", "description", "action_id", "target", "pose", "closure", "condition"}
    assert set(TaskProposalRequest.model_fields) == {"request_id", "intent", "mode"}
    with pytest.raises(ValidationError):
        PlanProposal.model_validate(steps(*[{"kind": "report"}] * 13))  # bounded


AI_MODULES = ("models/ai_tasks.py", "services/ai_planner.py", "services/task_service.py")
VENDOR = ("booster_robotics_sdk", "unitree_sdk2py", "rclpy", "booster_interface", "unitree_r1", "booster_t2_actions", "cyclonedds")


def _imports(rel):
    for node in ast.walk(ast.parse((APP / rel).read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            yield from (a.name for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            yield node.module


def test_ai_modules_import_no_vendor_sdk_runtime_or_robot_package():
    for rel in AI_MODULES:
        for name in _imports(rel):
            assert not name.startswith(VENDOR), f"{rel} imports {name}"
            assert not name.startswith("app.robots"), f"{rel} imports {name}: the AI layer uses common services only"


def test_the_ai_layer_cannot_touch_the_physical_policy_or_acceptance():
    for rel in AI_MODULES:
        tree = ast.parse((APP / rel).read_text(encoding="utf-8"))
        names = {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)} | {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
        assert not names & {"policy_enabled", "acceptance", "PhysicalExecutionPolicy", "physical_enabled", "require", "enable"}, rel
        calls = {getattr(n.func, "attr", getattr(n.func, "id", "")) for n in ast.walk(tree) if isinstance(n, ast.Call)}
        assert not calls & {"getattr", "eval", "exec", "__import__", "import_module", "call_command", "execute"}, rel


def test_every_ai_command_goes_through_a_common_service():
    tree = ast.parse((APP / "services/task_service.py").read_text(encoding="utf-8"))
    dispatch = {ast.unparse(n.func) for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                and n.func.attr in ("request", "goal", "cancel")}
    assert dispatch == {"self._motions.request", "self._manipulation.request", "self._navigation.goal"}
