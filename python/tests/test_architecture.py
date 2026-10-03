"""The action interface is high-level only and loads no ROS or SDK at import."""

from __future__ import annotations

import ast
import subprocess
import sys
from pathlib import Path

from booster_t2_actions.catalog import APPROVED, LOCO_API_IDS

PYTHON_DIR = Path(__file__).resolve().parents[1]

PACKAGE = PYTHON_DIR / "booster_t2_actions"
# Low-level or velocity paths that must never be reachable from the allowlist.
FORBIDDEN_APIS = {"Move", "MoveCommand", "ZeroTorqueDrag", "UpperBodyCustomControl", "MoveHandEndEffector",
                  "MoveDualHandEndEffector", "ControlDexterousHand", "ControlGripper", "SwitchGait"}
FORBIDDEN_NAMES = {"LowCmd", "LowCmd_", "MotorCmd", "MotorCmd_", "B1LowCmdPublisher", "subprocess", "Popen", "system"}


def test_allowlist_is_high_level_only():
    assert not FORBIDDEN_APIS & set(LOCO_API_IDS)
    assert {s.api for s in APPROVED.values()} <= set(LOCO_API_IDS)
    assert 2001 not in LOCO_API_IDS.values()  # kMove: locomotion velocity belongs to teleop


def test_no_low_level_command_or_process_launch_in_the_package():
    for path in sorted(PACKAGE.glob("*.py")):
        tree = ast.parse(path.read_text())
        for node in ast.walk(tree):
            name = node.id if isinstance(node, ast.Name) else node.attr if isinstance(node, ast.Attribute) else None
            assert name not in FORBIDDEN_NAMES, (path.name, name)
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                mods = [node.module or ""] if isinstance(node, ast.ImportFrom) else [a.name for a in node.names]
                for mod in mods:
                    assert not mod.startswith(("booster_robotics_sdk", "unitree", "subprocess", "os")), (path.name, mod)
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                assert "lowcmd" not in node.value.lower() and "joint_ctrl" not in node.value, (path.name, node.value)
                assert "tools/booster_real" not in node.value, path.name


def test_import_loads_no_ros_or_sdk_in_a_fresh_interpreter():
    code = (
        "import sys; sys.path.insert(0, %r); import booster_t2_actions as b; "
        "p = b.create_port(); p.facts(); p.approved(); "
        "bad = [m for m in sys.modules if m.split('.')[0] in ('rclpy', 'booster_interface', 'booster_robotics_sdk_python')]; "
        "print(bad)" % str(PYTHON_DIR)
    )
    out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True).stdout.strip()
    assert out == "[]"


def test_only_the_rpc_backend_imports_ros_and_only_inside_a_function():
    for path in sorted(PACKAGE.glob("*.py")):
        tree = ast.parse(path.read_text())
        for node in ast.walk(tree):
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                mods = [node.module or ""] if isinstance(node, ast.ImportFrom) else [a.name for a in node.names]
                if any(m.startswith(("rclpy", "booster_interface")) for m in mods):
                    assert path.name == "rpc_backend.py" and node not in tree.body, (path.name, mods)
