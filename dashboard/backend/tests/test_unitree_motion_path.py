"""Stage 19: Unitree R1 high-level motions through R1CommandManager.

* Contract: the dashboard catalog against the REAL Unitree source (AST and
  config files, no import): command names, keyword arguments, FSM / task ids,
  gate and RPC-error messages, R1Robot.start() being a robot command.
* Simulation: the REAL R1CommandManager -> R1LocoClient chain with a
  simulated RPC, run in a fresh interpreter with DDS initialization and
  R1Robot construction forbidden (tests/unitree_sim_driver.py).
* Laziness, guards, isolation in-process (nothing from the Unitree project
  is imported here).
"""

from __future__ import annotations

import ast
import json
import subprocess
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.config.settings import Settings
from app.main import create_app
from app.models.motions import MotionMode, MotionRequestBody
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.booster_t2.actions import load_action_package
from app.robots.paths import AdapterContext
from app.robots.registry import RobotRegistry
from app.robots.unitree_r1 import UnitreeR1Adapter, UnitreeR1RuntimeConfig
from app.robots.unitree_r1.motions import BY_ID, CATALOG
from app.services.log_service import LogService
from app.services.motion_requests import MotionRequests
from app.services.errors import ApiProblem
from app.services.robot_scope import RobotScope
from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry
from tests.test_common_api import _error, _no_unitree_runtime

BACKEND = Path(__file__).resolve().parents[1]
APP = BACKEND / "app"
UNITREE_SRC = UnitreeR1RuntimeConfig().source_dir / "unitree_r1"
UNITREE_CONFIG = UnitreeR1RuntimeConfig().workspace / "config"


def drive(**spec) -> dict:
    out = subprocess.run([sys.executable, "-m", "tests.unitree_sim_driver", json.dumps(spec)],
                         capture_output=True, text=True, cwd=BACKEND, timeout=120)
    assert out.returncode == 0, out.stderr[-2000:]
    return json.loads(out.stdout)


def states(result: dict) -> list:
    return [r.get("state") or r.get("error") for r in result["results"]]


# ---- contract against the real Unitree source -----------------------------------------------------


def _execute_dispatch() -> dict[str, set[str]]:
    """command name -> keyword names the real R1CommandManager.execute() reads."""
    tree = ast.parse((UNITREE_SRC / "command_manager.py").read_text())
    execute = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "execute")
    table: dict[str, set[str]] = {}
    for node in ast.walk(execute):
        if isinstance(node, ast.If) and isinstance(node.test, ast.Compare) and isinstance(node.test.comparators[0], ast.Constant):
            name = node.test.comparators[0].value
            keys = {c.value for n in ast.walk(node) for c in ast.walk(n) if isinstance(n, (ast.Subscript, ast.Call))
                    and isinstance(c, ast.Constant) and isinstance(c.value, str) and c.value != name}
            table[name] = keys
    return table


def test_every_action_is_a_real_r1_command_with_real_arguments():
    table = _execute_dispatch()
    assert {"damp", "stance", "start", "lie_to_stand", "stand_to_lie", "zero_torque", "move", "set_velocity",
            "stop_motion", "wave_hand", "shake_hand"} == set(table)
    for action in CATALOG:
        assert action.command in table, action.id
        assert set(action.kwargs) <= table[action.command], action.id
    # Locomotion belongs to teleop: not a motion here.
    assert not {"move", "set_velocity", "stop_motion"} & {a.command for a in CATALOG}


def test_fsm_and_task_ids_match_the_unitree_catalogs():
    fsm = json.loads((UNITREE_CONFIG / "r1_fsm_catalog.json").read_text())
    tasks = json.loads((UNITREE_CONFIG / "r1_task_catalog.json").read_text())
    for action in CATALOG:
        if "fsm_id" in action.vendor:
            assert fsm[str(action.vendor["fsm_id"])]["name"] == action.vendor["fsm_name"], action.id
        else:
            assert tasks[str(action.vendor["task_id"])]["name"] == action.vendor["task_name"], action.id


def test_outcome_mapping_relies_on_the_real_messages():
    assert 'Robot command blocked: "' in (UNITREE_SRC / "arming_policy.py").read_text().replace("\n", "").replace("  ", "")
    assert "failed with Unitree RPC code" in (UNITREE_SRC / "loco_client.py").read_text()


def test_r1robot_start_is_a_robot_command_and_never_a_lifecycle_call():
    tree = ast.parse((UNITREE_SRC / "robot.py").read_text())
    start = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "start")
    assert ast.unparse(start.body[-1]) == "return self.command.start()"
    for path in sorted((APP / "robots" / "unitree_r1").glob("*.py")):
        for node in ast.walk(ast.parse(path.read_text())):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "start":
                owner = ast.unparse(node.func.value)
                assert owner not in ("runtime", "self._runtime", "robot", "self.runtime"), (path.name, owner)


def test_dashboard_unitree_code_imports_no_sdk_and_simulation_writes_no_audit():
    for path in sorted((APP / "robots" / "unitree_r1").glob("*.py")):
        imports = "".join(ast.unparse(n) for n in ast.walk(ast.parse(path.read_text())) if isinstance(n, (ast.Import, ast.ImportFrom)))
        assert "unitree_sdk2py" not in imports, path
    # The simulation builds the plain R1LocoClient: no audit session file in the Unitree project.
    for name in ("simulation.py", "motions.py"):
        code = (APP / "robots" / "unitree_r1" / name).read_text()
        assert "R1AuditedLocoClient" not in code and "audited_loco_client" not in code and "R1Robot(" not in code, name


# ---- catalog and laziness ----------------------------------------------------------------------------


def test_protected_and_ordinary_actions():
    assert {a.id for a in CATALOG if a.protected} == {"zero_torque", "damp", "stand_to_lie"}
    adapter = UnitreeR1Adapter()
    adapter.bind(AdapterContext(settings=Settings(), logs=LogService(10), active=FixedActiveRegistry("unitree_r1")))
    catalog = adapter.paths.motions.catalog()
    modes = {a.id: a.modes for a in catalog.actions}
    assert all(modes[a] == ["dry_run"] for a in ("zero_torque", "damp", "stand_to_lie"))
    assert all(modes[a] == ["dry_run", "simulate"] for a in ("stance", "start", "wave_hand_continuous", "shake_hand_stage_2"))
    assert catalog.execution.physical_execution is False and catalog.execution.cancel is False
    assert catalog.robot_id == "unitree_r1" and {c.key for c in catalog.categories} == {"posture", "gesture"}
    assert catalog.actions[0].extensions == {"command": "zero_torque", "fsm_id": 0, "fsm_name": "ZeroTorque"}


def test_catalog_status_and_dry_runs_load_nothing_from_the_unitree_project():
    code = (
        "import sys; sys.path.insert(0, %r)\n"
        "from app.config.settings import Settings\n"
        "from app.models.motions import MotionMode\n"
        "from app.robots.paths import AdapterContext\n"
        "from app.robots.unitree_r1 import UnitreeR1Adapter\n"
        "from app.services.log_service import LogService\n"
        "from tests.unitree_sim_driver import UnitreeActive\n"
        "a = UnitreeR1Adapter(); a.bind(AdapterContext(settings=Settings(), logs=LogService(10), active=UnitreeActive()))\n"
        "m = a.paths.motions; m.catalog(); m.prerequisites(); m.log()\n"
        "r = m.request('stance', MotionMode.DRY_RUN, request_id='d1')\n"
        "print(r.state.value, sorted({x.split('.')[0] for x in sys.modules} & {'unitree_r1', 'unitree_sdk2py', 'cyclonedds'}))"
        % str(BACKEND)
    )
    out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, cwd=BACKEND, check=True).stdout
    assert out.strip() == "VALIDATED []"


# ---- the real R1 chain in simulation (fresh interpreters) ---------------------------------------------


def test_simulation_runs_the_real_command_manager_with_a_simulated_rpc_only():
    result = drive(session="armed", posture="DAMP", requests=[["stance", "simulate"], ["start", "simulate"],
                                                              ["wave_hand_continuous", "simulate"], ["shake_hand_stage_2", "simulate"]])
    assert result["loaded_before"] == []  # nothing loaded until the first simulated request
    assert result["manager_class"] == "unitree_r1.command_manager.R1CommandManager"
    assert result["client_class"] == "R1LocoClient"  # the real client (not audited: no log file)
    assert states(result) == ["ACKNOWLEDGED"] * 4
    assert result["rpc_calls"] == [["SetFsmId", [4]], ["SetFsmId", [811]], ["SetTaskId", [1]], ["SetTaskId", [2]]]
    assert result["status"]["accepted_posture"] == "STARTED" and result["status"]["last_command"] == "shake_hand"
    assert all(r["physical"] is False and r["backend"] == "simulation" for r in result["results"])


@pytest.mark.parametrize("session,message", [
    ("disabled", "enable_commands=False"),
    ("enabled", "DISARMED"),
    ("initialized", "DISARMED"),
])
def test_session_prerequisites_are_the_real_execution_gate(session, message):
    result = drive(session=session, posture="DAMP", requests=[["stance", "simulate"]])
    assert states(result) == ["REJECTED"] and message in result["results"][0]["message"]
    assert result["rpc_calls"] == []  # the gate refused before any RPC
    prereq = dict((n, ok) for n, ok in result["prerequisites"])
    assert prereq["Armed"] is False


def test_the_real_posture_policy_decides_transitions():
    result = drive(session="armed", posture="UNKNOWN", requests=[["stance", "simulate"], ["lie_to_stand", "simulate"]])
    assert states(result) == ["REJECTED", "REJECTED"]  # from UNKNOWN only damp / zero_torque are allowed
    assert "refused by the R1 policy" in result["results"][0]["message"] and result["rpc_calls"] == []


@pytest.mark.parametrize("scenario,state", [("rpc_error", "FAILED"), ("timeout", "UNCONFIRMED"), ("exception", "UNCONFIRMED")])
def test_rpc_failures_are_never_shown_as_success(scenario, state):
    result = drive(session="armed", posture="DAMP", scenario=scenario, requests=[["stance", "simulate"]])
    assert states(result) == [state]
    assert result["status"]["accepted_posture"] == "DAMP"  # the real client commits nothing on failure


def test_protected_and_physical_requests_never_reach_the_chain():
    result = drive(session="armed", posture="STANCE", requests=[["damp", "simulate"], ["zero_torque", "simulate"],
                                                                ["stand_to_lie", "simulate"], ["stance", "physical"]])
    assert [r["details"]["reason"] for r in result["results"]] == ["protected"] * 3 + ["physical_execution_disabled"]
    assert result["rpc_calls"] == [] and result["manager_class"] is None


# ---- through the common service and HTTP -----------------------------------------------------------------


def test_common_service_dry_run_and_identity_for_unitree():
    registry = FixedActiveRegistry("unitree_r1", adapters=[BoosterT2Adapter(), UnitreeR1Adapter()])
    for adapter in registry.adapters():
        adapter.bind(AdapterContext(settings=Settings(), logs=LogService(10), active=registry))
    service = MotionRequests(RobotScope(registry))
    body = MotionRequestBody(mode=MotionMode.DRY_RUN, request_id="u-1")
    first = service.request("unitree_r1", "stance", body)
    assert first.state.value == "VALIDATED" and first.robot_id == "unitree_r1"
    assert service.request("unitree_r1", "stance", body).seq == first.seq  # same id: same request
    with pytest.raises(ApiProblem) as conflict:
        service.request("unitree_r1", "start", body)  # same id, other action
    assert conflict.value.code.value == "REQUEST_ID_CONFLICT"
    assert service.status("unitree_r1").last.request_id == "u-1"
    assert [r.request_id for r in service.log("unitree_r1")] == ["u-1"]


def test_default_process_validates_unitree_but_refuses_its_movement():
    """Booster owns this process's runtime: a selected Unitree has no running runtime. Software modes need none
    (Stage 21); physical (movement) is refused. Simulation is tested in a fresh interpreter (it loads the R1 chain)."""
    sim_backend = load_action_package().MockActionBackend()
    booster = BoosterT2Adapter(action_port_factory=lambda: load_action_package().create_port(simulation=sim_backend))
    app = create_app(Settings(mock_mode=False), feed=FakeRosFeed(), run_background=False,
                     registry=RobotRegistry([booster, UnitreeR1Adapter()]))
    with TestClient(app, **LOCAL) as client:
        assert client.post("/api/robots/active/unitree_r1").status_code == 200
        catalog = client.get("/api/robots/unitree_r1/motions/catalog").json()
        assert catalog["robot_id"] == "unitree_r1" and len(catalog["actions"]) == len(CATALOG)
        assert client.post("/api/robots/unitree_r1/motions/stance/request", json={"mode": "dry_run"}).json()["state"] == "VALIDATED"
        detail = _error(client.post("/api/robots/unitree_r1/motions/stance/request", json={"mode": "physical"}), "RUNTIME_UNAVAILABLE")
        assert detail["details"]["reason"] == "runtime_unavailable"
        # Booster's requests are refused while Unitree is selected, and never reach Unitree.
        _error(client.post("/api/robots/booster_t2/motions/wave_hand/request", json={"mode": "simulate"}), "ROBOT_COMMAND_TARGET_MISMATCH")
        health = client.get("/api/robots/unitree_r1/health").json()
        assert next(c for c in health["capabilities"] if c["key"] == "motions")["support"] == "test_later"
        _no_unitree_runtime(client)
    assert sim_backend.starts == []


def test_unitree_catalog_is_unknown_to_booster_and_vice_versa():
    assert not set(BY_ID) & set(load_action_package().APPROVED)
    assert "stance" not in load_action_package().APPROVED


def test_only_catalog_ids_are_accepted_never_vendor_or_alias_names():
    from tests.unitree_sim_driver import UnitreeActive

    adapter = UnitreeR1Adapter()
    adapter.bind(AdapterContext(settings=Settings(), logs=LogService(10), active=UnitreeActive()))
    for name in ("SetFsmId", "Damp", "zero-torque", "stop", "move", "set_velocity", "initialize", "arm", "LowCmd", ""):
        with pytest.raises(ApiProblem) as refused:
            adapter.paths.motions.request(name, MotionMode.DRY_RUN, request_id="x")
        assert refused.value.code.value == "NOT_FOUND", name
