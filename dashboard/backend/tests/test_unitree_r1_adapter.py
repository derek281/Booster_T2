"""Unitree R1 adapter and runtime boundary (Section 36B, rewritten in Stage 09).

The runtime contract comes from the real ``~/robot_project/unitree_r1``
source (``tests/unitree_contract.py``), never from a fake constructor:
that is how gap G1 went unnoticed before Stage 09.
"""

from __future__ import annotations

import ast
import json
import os
import re
import subprocess
import sys
import threading
from pathlib import Path

import pytest

from app.robots.unitree_r1 import (
    UnitreeR1Adapter,
    UnitreeR1RuntimeConfig,
    UnitreeR1RuntimeFactory,
    UnitreeRuntimeUnavailable,
)
from app.robots.unitree_r1.runtime import DEFAULT_WORKSPACE, INITIALIZE_DDS_ENV, INTERFACE_ENV, WORKSPACE_ENV
from tests.unitree_contract import (
    UNITREE_PACKAGE,
    RecordingLoader,
    contract_robot_class,
    find_class,
    find_method,
    parse,
    real_r1robot_signature,
)

APP_DIR = Path(__file__).resolve().parents[1] / "app"
UNITREE_DASHBOARD = APP_DIR / "robots" / "unitree_r1"
TEST_INTERFACE = "r1test0"  # test value only; never a default in app code
# Typical Linux interface names (eth0, enp3s0, eno1, wlp2s0, lo, ...).
INTERFACE_NAME = re.compile(r"(eth|en[opsx]|wl[ap]|wlan)\w*\d\w*|lo")


def _factory(loader, interface=TEST_INTERFACE, initialize_dds=False):
    config = UnitreeR1RuntimeConfig(network_interface=interface, initialize_dds=initialize_dds)
    return UnitreeR1RuntimeFactory(config=config, robot_class_loader=loader)


# ---- the real runtime contract (source of truth) ------------------------------------------------


def test_real_r1robot_constructor_contract():
    signature = real_r1robot_signature()
    assert list(signature.parameters) == ["network_interface", "enable_commands", "initialize_dds", "audit_enabled"]
    params = signature.parameters
    assert params["network_interface"].default is params["network_interface"].empty  # required
    assert (params["enable_commands"].default, params["initialize_dds"].default, params["audit_enabled"].default) == (
        False, True, True,
    )


def _assigned_calls(init: ast.FunctionDef) -> dict[str, ast.Call]:
    found = {}
    for node in ast.walk(init):
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call):
            target = node.targets[0]
            if isinstance(target, ast.Attribute):
                found[target.attr] = node.value
    return found


def test_real_r1robot_owns_one_command_manager_at_command():
    robot = find_class(parse("robot"), "R1Robot")
    calls = _assigned_calls(find_method(robot, "__init__"))
    assert calls["command"].func.id == "R1CommandManager"
    assert [k.arg for k in calls["command"].keywords] == ["command_client"]
    assert calls["command_client"].func.id == "R1AuditedLocoClient"
    assert calls["state"].func.id == "R1StateReader"
    # The command client never initializes DDS itself; the state reader does when asked.
    client_dds = next(k for k in calls["command_client"].keywords if k.arg == "initialize_dds")
    assert isinstance(client_dds.value, ast.Constant) and client_dds.value.value is False
    state_dds = next(k for k in calls["state"].keywords if k.arg == "initialize_dds")
    assert isinstance(state_dds.value, ast.Name) and state_dds.value.id == "initialize_dds"


def test_real_r1robot_start_is_a_robot_command_and_there_is_no_shutdown():
    robot = find_class(parse("robot"), "R1Robot")
    start = find_method(robot, "start")
    call = next(n for n in ast.walk(start) if isinstance(n, ast.Call))
    assert ast.unparse(call.func) == "self.command.start"
    methods = {n.name for n in robot.body if isinstance(n, ast.FunctionDef)}
    assert not methods & {"stop", "close", "shutdown"}


def test_real_command_chain():
    manager = find_class(parse("command_manager"), "R1CommandManager")
    assert {"execute", "stop_motion", "initialize", "arm", "disarm", "get_status"} <= {
        n.name for n in manager.body if isinstance(n, ast.FunctionDef)
    }
    audited = find_class(parse("audited_loco_client"), "R1AuditedLocoClient")
    assert [ast.unparse(b) for b in audited.bases] == ["R1LocoClient"]
    loco = parse("loco_client")
    sdk_imports = {n.module for n in ast.walk(loco) if isinstance(n, ast.ImportFrom) and n.module}
    assert "unitree_sdk2py.r1.loco.r1_loco_client" in sdk_imports


def test_imported_r1robot_matches_the_parsed_contract():
    """Import the real class in a fresh interpreter (SDK import only; nothing constructed, no DDS)."""
    if not (UNITREE_PACKAGE / "robot.py").is_file():
        pytest.skip("Unitree R1 project not present")
    script = (
        "import inspect, json, sys\n"
        f"sys.path.insert(0, {str(UNITREE_PACKAGE.parent)!r})\n"
        "from unitree_r1.robot import R1Robot\n"
        "from unitree_r1.command_manager import R1CommandManager\n"
        "sig = inspect.signature(R1Robot)\n"
        "print(json.dumps({'robot': [[p.name, None if p.default is p.empty else p.default] for p in sig.parameters.values()],"
        " 'manager': list(inspect.signature(R1CommandManager).parameters)}))\n"
    )
    # No bytecode files may be written into the Unitree project.
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    result = subprocess.run([sys.executable, "-B", "-c", script], capture_output=True, text=True, timeout=120, env=env)
    if result.returncode != 0:
        pytest.skip(f"Unitree runtime not importable here: {result.stderr.strip().splitlines()[-1:]}")
    imported = json.loads(result.stdout.strip().splitlines()[-1])
    parsed = real_r1robot_signature()
    assert imported["robot"] == [[n, None if p.default is p.empty else p.default] for n, p in parsed.parameters.items()]
    assert imported["manager"] == ["command_client"]


# ---- configuration: explicit and traceable ------------------------------------------------------


def test_config_comes_from_explicit_environment_variables():
    assert UnitreeR1RuntimeConfig.from_env({}) == UnitreeR1RuntimeConfig()
    empty = UnitreeR1RuntimeConfig.from_env({INTERFACE_ENV: "  "})
    assert empty.network_interface is None and empty.unavailable_reason() == f"no network interface configured ({INTERFACE_ENV})"
    config = UnitreeR1RuntimeConfig.from_env({INTERFACE_ENV: "r1test0", INITIALIZE_DDS_ENV: "true", WORKSPACE_ENV: "/tmp/r1ws"})
    assert (config.network_interface, config.initialize_dds, config.workspace) == ("r1test0", True, Path("/tmp/r1ws"))
    assert config.unavailable_reason() is None
    assert UnitreeR1RuntimeConfig().workspace == DEFAULT_WORKSPACE == Path.home() / "robot_project" / "unitree_r1"
    assert UnitreeR1RuntimeConfig().initialize_dds is False  # DDS ownership is opt-in, as in the Unitree CLI


def test_no_interface_name_or_workspace_path_is_hard_coded():
    for path in sorted(UNITREE_DASHBOARD.glob("*.py")):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                value = node.value
                assert not INTERFACE_NAME.fullmatch(value), (path.name, value)
                assert "/home/" not in value, (path.name, value)


# ---- runtime factory --------------------------------------------------------------------------


@pytest.mark.parametrize("initialize_dds", [False, True])
def test_factory_builds_r1robot_with_the_real_signature(initialize_dds):
    robot_class = contract_robot_class()
    loader = RecordingLoader(robot_class)
    runtime = _factory(loader, initialize_dds=initialize_dds)(enable_commands=False)
    assert len(loader.calls) == 1
    assert runtime.arguments == {
        "network_interface": TEST_INTERFACE,
        "enable_commands": False,
        "initialize_dds": initialize_dds,
        "audit_enabled": True,
    }


def test_factory_without_interface_is_unavailable_and_builds_nothing():
    loader = RecordingLoader()
    with pytest.raises(UnitreeRuntimeUnavailable, match=INTERFACE_ENV):
        _factory(loader, interface=None)(enable_commands=False)
    assert loader.calls == []


def test_the_old_g1_call_would_fail_against_the_real_contract():
    """The pre-Stage 09 call R1Robot(enable_commands=...) misses network_interface."""
    with pytest.raises(TypeError):
        contract_robot_class()(enable_commands=False)


# ---- adapter: metadata and status never build the runtime --------------------------------------


def test_descriptor_is_selectable_for_motions():
    """Stage 19: available (motions path); Stage 23: sensors test later; telemetry and teleop pending."""
    adapter = UnitreeR1Adapter(runtime_factory=_factory(RecordingLoader()))
    descriptor = adapter.descriptor
    assert descriptor.id == "unitree_r1"
    assert descriptor.adapter == "UnitreeR1Adapter"
    assert descriptor.integration_state == "available"
    assert descriptor.selectable is True
    assert {k: adapter.capability_support(k) for k in ("telemetry", "teleop", "motions", "sensors")} == {
        # Stage 23: sensors mapped from a loaded runtime's state reader; hardware test later.
        "telemetry": "integration_pending", "teleop": "integration_pending", "motions": "test_later", "sensors": "test_later",
    }


def test_descriptor_reports_implemented_runtime_capabilities():
    capabilities = UnitreeR1Adapter().descriptor.capabilities
    assert (capabilities.telemetry, capabilities.teleop, capabilities.motions, capabilities.sensors) == (True,) * 4
    assert (capabilities.perception, capabilities.navigation) == (False,) * 2
    # Stage 27: arm action service in the R1 project, integration pending (registered, no dashboard path).
    assert capabilities.manipulation is True and UnitreeR1Adapter().capability_support("manipulation") == "integration_pending"
    assert (capabilities.audio, capabilities.ai) == (False, False)


def test_metadata_capability_and_status_queries_build_no_runtime_even_when_configured():
    loader = RecordingLoader()
    adapter = UnitreeR1Adapter(runtime_factory=_factory(loader))
    adapter.descriptor, adapter.capabilities(), adapter.runtime_status(), adapter.get_runtime_status()
    for key in ("telemetry", "teleop"):
        assert adapter.availability(key).error_code == "ROBOT_INTEGRATION_PENDING"
    assert adapter.availability("motions").error_code == "CAPABILITY_UNAVAILABLE"  # unbound: no guard yet
    assert loader.calls == [] and adapter.runtime_loaded is False
    status = adapter.runtime_status()
    assert status.loaded is False and status.attached is False and status.physical_commands_enabled is False
    assert status.detail == f"R1Robot runtime not loaded (lazy; interface {TEST_INTERFACE}, DDS not initialized by this process)"


def test_missing_interface_is_a_clean_unavailable_state():
    loader = RecordingLoader()
    adapter = UnitreeR1Adapter(runtime_factory=_factory(loader, interface=None), command_execution_enabled=True)
    assert INTERFACE_ENV in adapter.runtime_status().detail
    with pytest.raises(UnitreeRuntimeUnavailable):
        adapter.get_runtime()
    with pytest.raises(UnitreeRuntimeUnavailable):
        adapter.execute_command("stop")
    assert adapter.runtime_loaded is False and loader.calls == []
    assert adapter.get_runtime_status()["network_interface"] is None


def test_commands_disabled_by_default_without_runtime_creation():
    loader = RecordingLoader()
    adapter = UnitreeR1Adapter(runtime_factory=_factory(loader))
    with pytest.raises(PermissionError, match="command execution is disabled"):
        adapter.execute_command("start")
    assert loader.calls == [] and adapter.runtime_loaded is False


def test_attach_refuses_and_never_builds_the_runtime():
    from app.robots.paths import AdapterAttachError

    loader = RecordingLoader()
    adapter = UnitreeR1Adapter(runtime_factory=_factory(loader))
    with pytest.raises(AdapterAttachError, match="G35"):
        adapter.attach(None)  # type: ignore[arg-type]
    assert loader.calls == [] and adapter.paths.runtime is None


# ---- adapter: commands route through the real R1CommandManager -------------------------------


def test_enabled_adapter_routes_through_the_real_command_manager():
    """Test-only enabled adapter: the real R1CommandManager receives the command."""
    robot_class = contract_robot_class()
    adapter = UnitreeR1Adapter(runtime_factory=_factory(RecordingLoader(robot_class)), command_execution_enabled=True)
    result = adapter.execute_command("stop")
    runtime = adapter.get_runtime()
    assert type(runtime.command).__name__ == "R1CommandManager"
    assert runtime.command.last_command == "stop"
    assert runtime.command_client.calls == [("stop_motion", "primary")]
    assert result == {"called": "stop_motion"}
    assert runtime.arguments["enable_commands"] is True


def test_runtime_is_built_once_even_under_concurrent_requests():
    robot_class = contract_robot_class()
    loader = RecordingLoader(robot_class)
    adapter = UnitreeR1Adapter(runtime_factory=_factory(loader), command_execution_enabled=True)
    threads = [threading.Thread(target=adapter.get_runtime) for _ in range(8)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    adapter.execute_command("wave_hand", continuous=False)
    assert len(loader.calls) == 1 and len(robot_class.instances) == 1
    assert robot_class.instances[0].command_client.calls == [("wave_hand", False)]


def test_loaded_runtime_status_uses_existing_facade():
    adapter = UnitreeR1Adapter(runtime_factory=_factory(RecordingLoader(contract_robot_class())), command_execution_enabled=True)
    adapter.get_runtime()
    status = adapter.get_runtime_status()
    assert status["runtime_loaded"] is True and status["runtime_status"] == "loaded"
    assert status["command_execution_enabled"] is True
    assert status["system"]["network_interface"] == TEST_INTERFACE
    assert status["system"]["command"]["enable_commands"] is True
    typed = adapter.runtime_status()
    assert typed.loaded is True and typed.attached is False and typed.physical_commands_enabled is True


def test_physical_execution_remains_test_later():
    status = UnitreeR1Adapter().get_runtime_status()
    assert status["hardware_tested"] is False
    assert status["physical_execution"] == "test_later"


# ---- dashboard package boundary -----------------------------------------------------------------


RUNTIME_CLASSES = {"R1Robot", "R1CommandManager", "R1AuditedLocoClient", "R1LocoClient", "R1StateReader"}
# Command names of R1CommandManager.execute() (and aliases).
R1_COMMANDS = {"damp", "stance", "start", "lie_to_stand", "stand_to_lie", "zero_torque", "move", "set_velocity",
               "stop_motion", "wave_hand", "shake_hand", "stop", "velocity", "wave", "shake"}


def test_dashboard_copies_no_unitree_runtime_class_and_adds_no_dispatcher():
    for path in sorted(APP_DIR.rglob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                assert node.name not in RUNTIME_CLASSES, path
                assert not ("Unitree" in node.name and "Command" in node.name), (path, node.name)
    # No dispatch table: no R1 command name appears as a dict key or comparison in the package.
    for path in sorted(UNITREE_DASHBOARD.glob("*.py")):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Dict):
                keys = {k.value for k in node.keys if isinstance(k, ast.Constant)}
                assert not keys & R1_COMMANDS, (path.name, keys & R1_COMMANDS)
            if isinstance(node, ast.Compare):
                consts = {c.value for c in [node.left, *node.comparators] if isinstance(c, ast.Constant)}
                assert not consts & R1_COMMANDS, (path.name, consts & R1_COMMANDS)


def test_adapter_never_calls_runtime_lifecycle_or_motion_methods_itself():
    """The adapter only builds the runtime and forwards to runtime.command.execute()."""
    tree = ast.parse((UNITREE_DASHBOARD / "adapter.py").read_text(encoding="utf-8"))
    called = {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
    assert not called & {"start", "start_state_reader", "stop_move", "stop_motion", "damp", "move", "arm",
                         "initialize_commands", "zero_torque"}


def test_importing_the_package_imports_no_unitree_runtime():
    script = (
        "import json, sys\n"
        "import app.robots.unitree_r1 as pkg\n"
        "a = pkg.UnitreeR1Adapter(); a.descriptor; a.capabilities(); a.runtime_status(); a.get_runtime_status()\n"
        "print(json.dumps(sorted(m for m in sys.modules if m.split('.')[0] in ('unitree_r1', 'unitree_sdk2py', 'cyclonedds'))))\n"
    )
    env = {**os.environ, "PYTHONPATH": str(APP_DIR.parent), INTERFACE_ENV: "r1test0", INITIALIZE_DDS_ENV: "true"}
    result = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True, timeout=60, env=env, cwd=APP_DIR.parent)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout.strip().splitlines()[-1]) == []
