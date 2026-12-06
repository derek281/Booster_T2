"""Real Unitree R1 runtime contract for dashboard tests (Stage 09, gap G1).

Stage 01 found that the old adapter tests used a fake runtime with a
different constructor, which hid a real ``TypeError``. These helpers take the
contract from the real source in ``~/robot_project/unitree_r1`` instead:

* ``real_r1robot_signature()`` parses ``R1Robot.__init__`` from robot.py (AST:
  nothing is imported, no SDK, no DDS);
* ``contract_robot_class()`` builds a stand-in whose constructor binds its
  arguments against that real signature, so a factory passing wrong or
  missing arguments fails exactly as the real class would;
* ``load_real_command_manager()`` loads the real ``R1CommandManager`` from
  its file (it imports nothing), so routing tests reach the real authority.
"""

from __future__ import annotations

import ast
import importlib.util
import inspect
import os
from pathlib import Path
from typing import Any, Callable, Optional

import pytest

UNITREE_ROOT = Path(os.environ.get("UNITREE_R1_ROOT", "") or Path.home() / "robot_project" / "unitree_r1").expanduser()
UNITREE_PACKAGE = UNITREE_ROOT / "src" / "unitree_r1"


def require_unitree_source() -> None:
    if not (UNITREE_PACKAGE / "robot.py").is_file():
        pytest.skip(f"Unitree R1 project not found at {UNITREE_ROOT}")


def parse(module: str) -> ast.Module:
    require_unitree_source()
    return ast.parse((UNITREE_PACKAGE / f"{module}.py").read_text(encoding="utf-8"))


def find_class(tree: ast.Module, name: str) -> ast.ClassDef:
    return next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == name)


def find_method(cls: ast.ClassDef, name: str) -> ast.FunctionDef:
    return next(n for n in cls.body if isinstance(n, ast.FunctionDef) and n.name == name)


def real_r1robot_signature() -> inspect.Signature:
    """``R1Robot.__init__`` signature (without ``self``) from the real source."""
    init = find_method(find_class(parse("robot"), "R1Robot"), "__init__")
    args = init.args
    positional = args.args[1:]  # drop self
    defaults = [ast.literal_eval(d) for d in args.defaults]
    first_default = len(positional) - len(defaults)
    params = [
        inspect.Parameter(
            a.arg,
            inspect.Parameter.POSITIONAL_OR_KEYWORD,
            default=defaults[i - first_default] if i >= first_default else inspect.Parameter.empty,
        )
        for i, a in enumerate(positional)
    ]
    params += [
        inspect.Parameter(
            a.arg,
            inspect.Parameter.KEYWORD_ONLY,
            default=ast.literal_eval(d) if d is not None else inspect.Parameter.empty,
        )
        for a, d in zip(args.kwonlyargs, args.kw_defaults)
    ]
    return inspect.Signature(params)


def load_real_command_manager() -> type:
    require_unitree_source()
    spec = importlib.util.spec_from_file_location("r1_command_manager_under_test", UNITREE_PACKAGE / "command_manager.py")
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module.R1CommandManager


class RecordingLocoClient:
    """Stands in for R1AuditedLocoClient below the real R1CommandManager (no SDK)."""

    def __init__(self, enable_commands: bool) -> None:
        self.enable_commands = enable_commands
        self.initialized = False
        self.calls: list[tuple] = []

    def is_armed(self) -> bool:
        return False

    def get_posture_state(self) -> str:
        return "UNKNOWN"

    def __getattr__(self, name: str) -> Callable[..., Any]:
        def record(*args: Any) -> dict:
            self.calls.append((name, *args))
            return {"called": name}
        return record


def contract_robot_class(command_manager: Optional[type] = None) -> type:
    """A stand-in for R1Robot whose constructor accepts exactly the real signature."""
    signature = real_r1robot_signature()

    class ContractR1Robot:
        instances: list["ContractR1Robot"] = []

        def __init__(self, *args: Any, **kwargs: Any) -> None:
            bound = signature.bind(*args, **kwargs)  # TypeError on any mismatch
            bound.apply_defaults()
            self.arguments = dict(bound.arguments)
            self.command_client = RecordingLocoClient(bool(self.arguments["enable_commands"]))
            self.command = (command_manager or load_real_command_manager())(command_client=self.command_client)
            ContractR1Robot.instances.append(self)

        def get_system_status(self) -> dict:
            return {"network_interface": self.arguments["network_interface"], "command": self.command.get_status()}

    return ContractR1Robot


class RecordingLoader:
    """robot_class_loader spy: records every load (a load means a runtime is being built)."""

    def __init__(self, robot_class: Optional[type] = None) -> None:
        self.robot_class = robot_class
        self.calls: list[Any] = []

    def __call__(self, config: Any) -> type:
        self.calls.append(config)
        if self.robot_class is None:
            raise AssertionError("R1Robot must not be constructed here")
        return self.robot_class
