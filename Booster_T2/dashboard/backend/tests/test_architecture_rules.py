"""Stage 01 architecture lock: the dashboard never reaches a vendor SDK or a
low-level command path (docs/stage01_dashboard_architecture.md, section 7).

Checks every module under app/ with the AST, so docstrings and comments that
say "no LowCmd" do not count; only real imports, names and topic strings do.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path

APP = Path(__file__).resolve().parents[1] / "app"

# Vendor SDKs are reached only through each robot's existing runtime.
FORBIDDEN_MODULE_ROOTS = ("unitree_sdk2py", "booster_robotics_sdk")

# Joint/motor-level command message types (Unitree LowCmd_, Booster LowCmd/MotorCmd).
FORBIDDEN_NAMES = {"LowCmd", "LowCmd_", "MotorCmd", "MotorCmd_"}

# Low-level command topics, as a whole string value.
FORBIDDEN_TOPIC = re.compile(r"^/?(rt/)?(lowcmd|joint_ctrl|arm_sdk)$", re.IGNORECASE)


def _modules() -> list[Path]:
    return sorted(APP.rglob("*.py"))


def _docstring_nodes(tree: ast.AST) -> set[int]:
    ids: set[int] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            body = node.body
            if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant):
                ids.add(id(body[0].value))
    return ids


def _is_forbidden_module(name: str | None) -> bool:
    return bool(name) and name.split(".")[0].startswith(FORBIDDEN_MODULE_ROOTS)


def _violations(path: Path) -> list[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    docstrings = _docstring_nodes(tree)
    label = path.relative_to(APP.parent) if path.is_relative_to(APP.parent) else path.name
    found: list[str] = []

    def add(node: ast.AST, what: str) -> None:
        found.append(f"{label}:{getattr(node, 'lineno', '?')}: {what}")

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if _is_forbidden_module(alias.name):
                    add(node, f"imports {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            if _is_forbidden_module(node.module):
                add(node, f"imports from {node.module}")
            for alias in node.names:
                if alias.name in FORBIDDEN_NAMES:
                    add(node, f"imports {alias.name}")
        elif isinstance(node, ast.Call):
            # importlib.import_module("unitree_sdk2py...") / __import__(...)
            func = node.func
            fname = func.attr if isinstance(func, ast.Attribute) else getattr(func, "id", "")
            if fname in {"import_module", "__import__"} and node.args:
                arg = node.args[0]
                if isinstance(arg, ast.Constant) and isinstance(arg.value, str) and _is_forbidden_module(arg.value):
                    add(node, f"dynamically imports {arg.value}")
        elif isinstance(node, ast.Name) and node.id in FORBIDDEN_NAMES:
            add(node, f"uses {node.id}")
        elif isinstance(node, ast.Attribute) and node.attr in FORBIDDEN_NAMES:
            add(node, f"uses .{node.attr}")
        elif (
            isinstance(node, ast.Constant)
            and isinstance(node.value, str)
            and id(node) not in docstrings
            and FORBIDDEN_TOPIC.match(node.value.strip())
        ):
            add(node, f"references low-level topic {node.value!r}")
    return found


def test_scan_covers_the_backend() -> None:
    names = {p.relative_to(APP).as_posix() for p in _modules()}
    assert {"main.py", "robots/unitree_r1/adapter.py", "robots/unitree_r1/runtime.py", "robots/booster_t2/adapter.py", "robots/booster_t2/ros/teleop_bridge.py"} <= names
    # Stage 06 common API modules
    assert {"api/errors.py", "api/robot_scoped.py", "services/robot_scope.py", "models/common.py"} <= names


def test_no_vendor_sdk_or_low_level_command_path_in_dashboard() -> None:
    violations = [v for path in _modules() for v in _violations(path)]
    assert violations == [], "Architecture rule broken:\n" + "\n".join(violations)


def test_guard_detects_forbidden_patterns(tmp_path: Path) -> None:
    sample = tmp_path / "sample.py"
    sample.write_text(
        '"""Docstring mentioning LowCmd and rt/lowcmd is fine."""\n'
        "import unitree_sdk2py.core.channel\n"
        "from booster_robotics_sdk_python import B1LocoClient\n"
        "from unitree_sdk2py.idl.unitree_hg.msg.dds_ import LowCmd_\n"
        "from importlib import import_module\n"
        'import_module("unitree_sdk2py")\n'
        'TOPIC = "rt/lowcmd"\n'
        'JOINTS = "/joint_ctrl"\n',
        encoding="utf-8",
    )
    joined = "\n".join(_violations(sample))
    for expected in (
        "imports unitree_sdk2py.core.channel",
        "imports from booster_robotics_sdk_python",
        "imports LowCmd_",
        "dynamically imports unitree_sdk2py",
        "'rt/lowcmd'",
        "'/joint_ctrl'",
    ):
        assert expected in joined
    assert ":1:" not in joined  # the docstring is not flagged
