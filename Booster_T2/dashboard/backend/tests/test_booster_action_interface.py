"""Stage 17: the dashboard reaches Booster actions only through the Booster
application's action port, loaded lazily from the Booster workspace.

The port's own behaviour is tested in ``<booster_t2>/python/tests``; here: the
boundary, the allowlist against the dashboard catalog, and import laziness.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

from app.robots.booster_t2.actions import action_package_dir, create_action_port, load_action_package
from app.robots.booster_t2.motion_catalog import BY_ID, T2Support

BACKEND = Path(__file__).resolve().parents[1]


def test_the_port_lives_in_the_booster_workspace_not_the_dashboard():
    package = Path(load_action_package().__file__).resolve()
    assert package.parent == (action_package_dir() / "booster_t2_actions").resolve()
    assert BACKEND.parent not in package.parents  # outside dashboard/


def test_every_approved_action_is_a_supported_dashboard_catalog_entry():
    approved = load_action_package().APPROVED
    for action_id, spec in approved.items():
        entry = BY_ID[action_id]
        assert entry.support == T2Support.SUPPORTED, action_id
        assert entry.label == spec.label, action_id
        assert entry.sdk_call.startswith(spec.api + "("), (action_id, entry.sdk_call)
        assert entry.param is None, action_id  # no parameterised action is approved


def test_protected_actions_match_the_catalog_hazards():
    port_pkg = load_action_package()
    protected = {a for a, s in port_pkg.APPROVED.items() if s.hazard == port_pkg.Hazard.PROTECTED}
    assert protected == {"mode_damping", "lie_down"}
    assert BY_ID["mode_damping"].hazard  # the catalog's own hazard note


def test_the_dashboard_port_has_physical_execution_off(monkeypatch):
    for name in ("BOOSTER_T2_PHYSICAL", "DASHBOARD_PHYSICAL_EXECUTION", "DASHBOARD_BOOSTER_PHYSICAL"):
        monkeypatch.setenv(name, "1")
    facts = create_action_port().facts()
    assert facts.physical_enabled is False and facts.real_adapter is True and facts.hardware_reason
    assert facts.simulation is True and facts.cancel is False


def test_loading_the_port_imports_no_ros_or_sdk_in_a_fresh_interpreter():
    code = (
        "import sys; sys.path.insert(0, %r)\n"
        "from app.robots.booster_t2.actions import create_action_port\n"
        "p = create_action_port(); p.facts(); p.approved()\n"
        "print(sorted({m.split('.')[0] for m in sys.modules} & {'rclpy', 'booster_interface', 'booster_robotics_sdk_python', 'unitree_sdk2py'}))"
        % str(BACKEND)
    )
    out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True, cwd=BACKEND).stdout
    assert out.strip() == "[]"


def test_dashboard_code_names_no_loco_api_or_sdk_method():
    """API ids and SDK method names live in the Booster package only."""
    for path in sorted((BACKEND / "app").rglob("*.py")):
        if path.name == "motion_catalog.py":
            continue  # descriptive sdk_call text, display only
        text = path.read_text()
        assert not re.search(r"\b(LocoApiId|SendApiRequest|B1LocoClient|RpcService)\b", text), path
