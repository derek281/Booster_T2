"""Stage 07 adapter framework: the adapter owns capabilities and paths (G28).

The adapter contract stays small, capability truth lives in the adapter,
the common backend reaches robot paths only through the adapter, Booster
paths are Booster's own, and Unitree answers every question without a
runtime.
"""

from __future__ import annotations

import ast
import inspect
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

import app.robots.registry as registry_module
from app.config.settings import Settings
from app.main import create_app
from app.models.robots import CAPABILITY_KEYS
from app.robots.base import RobotAdapter
from app.robots.booster_t2 import BOOSTER_T2_SUPPORT, BoosterT2Adapter
from app.robots.capabilities import capability_support, summary_from_support
from app.robots.identity import KNOWN_ROBOT_IDS, RobotIdentityError
from app.robots.paths import NO_PATHS, PATH_KEYS, AdapterAttachError, AdapterContext, RobotPaths
from app.robots.registry import RobotRegistry
from app.robots.unitree_r1 import UnitreeR1Adapter, UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory
from app.services.command_guard import ensure_command_target
from app.services.log_service import LogService
from app.services.robot_scope import RobotScope
from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry
from tests.unitree_contract import RecordingLoader

APP_DIR = Path(__file__).resolve().parents[1] / "app"

CONTRACT = {
    # identity
    "descriptor", "robot_id", "selectable",
    # capabilities
    "capability_map", "capability_support", "capabilities",
    # paths
    "paths", "attach", "availability",
    # status
    "runtime_status", "data_source", "execution_mode",
    # lifecycle (Stage 10, driven only by RobotRuntimeManager)
    "load_runtime", "release_runtime", "runtime_evidence",
    # command guard before any runtime (Stage 19, called once by RobotRuntimeManager)
    "bind",
    # sensors in the common model (Stage 23); never creates a runtime
    "sensor_snapshot",
    # robot-reported safety facts (Stage 24); observation only
    "safety_facts",
    # perception outputs of the robot's own system (Stage 25); display only
    "perception_snapshot",
    # navigation state (Stage 26); commands go through paths.navigation
    "navigation_snapshot",
    "manipulation_snapshot",
    "replay_sources",
    "native_audit",
    # camera streams for the Teleop panels; display only, never starts anything
    "camera_streams", "camera_frame",
    # microphone (Sensors page): status + level, live store for listeners; capture sessions on demand
    "audio_status", "audio_source",
    # RTAB-Map mapping (Navigation page): the robot feed's mapping store, or why there is none
    "mapping_source", "mapping_detail",
    "config_fields",
    # dual-robot mock mode: a runtime holding no process resources may be co-hosted beside a mock owner
    "simulated_runtime",
}


def _context(feed=None):
    return AdapterContext(settings=Settings(mock_mode=feed is None), logs=LogService(50), active=FixedActiveRegistry("booster_t2"), feed=feed)


def _unitree_with_spy(loader):
    """Unitree adapter whose runtime factory is configured (an interface is set) but spied."""
    config = UnitreeR1RuntimeConfig(network_interface="r1test0", initialize_dds=True)
    return UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=config, robot_class_loader=loader))


# ---- contract ---------------------------------------------------------------------------------


def test_adapter_contract_is_small_and_only_descriptor_is_abstract():
    public = {name for name in dir(RobotAdapter) if not name.startswith("_")}
    assert public == CONTRACT
    assert RobotAdapter.__abstractmethods__ == frozenset({"descriptor"})


@pytest.mark.parametrize("adapter_cls", [BoosterT2Adapter, UnitreeR1Adapter])
def test_registered_adapters_implement_the_contract(adapter_cls):
    adapter = adapter_cls()
    assert adapter.robot_id == adapter.descriptor.id
    assert set(adapter.capability_map) == set(CAPABILITY_KEYS)
    assert [e.key for e in adapter.capabilities()] == list(CAPABILITY_KEYS)
    for key in PATH_KEYS:
        assert adapter.availability(key).key == key


# ---- capability ownership ---------------------------------------------------------------------


@pytest.mark.parametrize("adapter_cls", [BoosterT2Adapter, UnitreeR1Adapter])
def test_descriptor_bools_are_derived_from_the_adapter_map(adapter_cls):
    adapter = adapter_cls()
    assert adapter.descriptor.capabilities == summary_from_support(adapter.capability_map)
    for key in CAPABILITY_KEYS:
        own = adapter.capability_support(key)
        derived = capability_support(adapter.descriptor, key)
        # The bool cannot say test_later, nor a pending capability of an available robot
        # (Stage 19): the adapter map is authoritative there; everything else must agree.
        if own == "integration_pending" and adapter.descriptor.integration_state != "integration_pending":
            assert derived == "supported", key
        else:
            assert derived == ("supported" if own == "test_later" else own), key


def test_capability_map_must_name_all_nine_areas():
    with pytest.raises(ValueError):
        summary_from_support({"telemetry": "supported"})


class LaterMotionsAdapter(BoosterT2Adapter):
    capability_map = {**BOOSTER_T2_SUPPORT, "motions": "test_later"}


def test_capability_responses_come_from_the_adapter():
    registry = FixedActiveRegistry("booster_t2", adapters=[LaterMotionsAdapter(), UnitreeR1Adapter()])
    app = create_app(Settings(mock_mode=False), feed=FakeRosFeed(), run_background=False, registry=registry)
    with TestClient(app, **LOCAL) as client:
        caps = {c["key"]: c["support"] for c in client.get("/api/robots/booster_t2/capabilities").json()["capabilities"]}
        assert caps["motions"] == "test_later"
        assert client.get("/api/robots/booster_t2/motions/catalog").status_code == 200  # test_later is usable


# ---- path ownership ---------------------------------------------------------------------------


def test_unattached_booster_has_no_paths():
    adapter = BoosterT2Adapter()
    assert adapter.paths is NO_PATHS
    for key in PATH_KEYS:
        status = adapter.availability(key)
        expected = "CAPABILITY_UNSUPPORTED" if adapter.capability_support(key) == "unsupported" else "CAPABILITY_UNAVAILABLE"
        assert status.available is False and status.error_code == expected
    runtime = adapter.runtime_status()
    assert runtime.loaded is False and runtime.attached is False


def test_attached_booster_owns_the_paths_the_backend_serves(ros_client):
    services = ros_client.app.state.services
    booster = services.registry.adapter("booster_t2")
    assert services.feed_robot_id == "booster_t2"
    assert services.status is booster.paths.telemetry
    assert services.teleop is booster.paths.teleop
    assert services.motions is booster.paths.motions
    assert services.runtime_manager.owner_robot_id == "booster_t2"
    assert booster.paths.runtime is not None
    for key in PATH_KEYS:
        if booster.capability_support(key) == "unsupported":  # navigation (Stage 26): no path
            assert booster.paths.get(key) is None and not booster.availability(key).available
            continue
        assert booster.availability(key).available is True
        assert booster.paths.get(key).robot_id == "booster_t2"
    assert booster.runtime_status().attached is True
    assert booster.runtime_status().physical_commands_enabled is False


def test_robot_scope_holds_no_robot_service():
    assert list(inspect.signature(RobotScope.__init__).parameters) == ["self", "registry"]
    scope = RobotScope(RobotRegistry())
    assert set(vars(scope)) == {"_registry"}


def test_booster_attaches_once_and_only_its_own_feed():
    adapter = BoosterT2Adapter()
    adapter.attach(_context(FakeRosFeed()))
    with pytest.raises(AdapterAttachError):
        adapter.attach(_context(FakeRosFeed()))
    foreign = FakeRosFeed()
    foreign.robot_id = "unitree_r1"
    with pytest.raises(RobotIdentityError):
        BoosterT2Adapter().attach(_context(foreign))


def test_a_unitree_feed_never_falls_into_booster_logic():
    feed = FakeRosFeed()
    feed.robot_id = "unitree_r1"
    with pytest.raises(AdapterAttachError, match="cannot be attached"):
        create_app(Settings(mock_mode=False), feed=feed, run_background=False)
    assert feed.published == []


class _ForeignTelemetry:
    robot_id = "unitree_r1"
    source = "ROS"


def test_a_path_of_another_robot_is_never_available():
    adapter = BoosterT2Adapter()
    adapter._paths = RobotPaths(telemetry=_ForeignTelemetry())  # type: ignore[arg-type]
    status = adapter.availability("telemetry")
    assert status.available is False and status.error_code == "CAPABILITY_UNAVAILABLE"
    assert "serves 'unitree_r1'" in status.detail


def test_legacy_routes_ask_the_adapter(ros_client, ros_feed):
    """Detaching Booster's paths makes the legacy aliases refuse: they hold no service."""
    ros_client.app.state.services.registry.adapter("booster_t2")._paths = NO_PATHS
    for method, url in (("GET", "/api/status"), ("GET", "/api/teleop/status"), ("POST", "/api/teleop/stop"),
                        ("GET", "/api/motions/catalog"), ("POST", "/api/motions/wave_hand/request")):
        response = ros_client.request(method, url)
        assert response.status_code == 503, url
        assert response.json()["detail"]["code"] == "CAPABILITY_UNAVAILABLE", url
    assert ros_feed.published == []


# ---- Unitree: every answer without a runtime ---------------------------------------------------


def test_unitree_answers_metadata_capability_path_and_status_without_a_runtime():
    loader = RecordingLoader()
    adapter = _unitree_with_spy(loader)
    adapter.descriptor
    adapter.capabilities()
    for key in CAPABILITY_KEYS:
        adapter.capability_support(key)
    for key in ("telemetry", "teleop"):
        status = adapter.availability(key)
        assert status.available is False and status.error_code == "ROBOT_INTEGRATION_PENDING"
    # Motions (Stage 19): no path until the command guard is bound; then available, still no runtime.
    assert adapter.availability("motions").error_code == "CAPABILITY_UNAVAILABLE"
    adapter.bind(_context())
    assert adapter.availability("motions").available is True
    adapter.paths.motions.catalog(), adapter.paths.motions.prerequisites(), adapter.paths.motions.log()
    runtime = adapter.runtime_status()
    assert (runtime.loaded, runtime.attached, runtime.physical_commands_enabled) == (False, False, False)
    with pytest.raises(AdapterAttachError):
        adapter.attach(_context())
    assert loader.calls == [] and adapter.runtime_loaded is False
    assert "unitree_r1.robot" not in sys.modules
    assert not any(name.split(".")[0] == "unitree_sdk2py" for name in sys.modules)


def test_robot_status_reports_the_adapter_runtime(ros_client):
    booster = ros_client.get("/api/robots/booster_t2/status").json()["runtime"]
    unitree = ros_client.get("/api/robots/unitree_r1/status").json()["runtime"]
    assert booster["loaded"] and booster["attached"] and not booster["physical_commands_enabled"]
    assert (unitree["loaded"], unitree["attached"], unitree["physical_commands_enabled"]) == (False, False, False)
    assert unitree["detail"].startswith("R1Robot runtime not loaded (lazy; ")
    assert ros_client.app.state.services.registry.adapter("unitree_r1").runtime_loaded is False


# ---- registry per app (G3) --------------------------------------------------------------------


def test_each_app_has_its_own_registry_and_adapters():
    assert not hasattr(registry_module, "registry")
    apps = [create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False) for _ in range(2)]
    one, two = (a.state.services.registry for a in apps)
    assert one is not two
    assert one.adapter("booster_t2") is not two.adapter("booster_t2")
    assert one.adapter("booster_t2").paths.telemetry is not two.adapter("booster_t2").paths.telemetry


def test_command_guard_still_reads_the_apps_registry(mismatch_client, mismatch_feed):
    ensure_command_target(mismatch_client.app.state.services.registry, "unitree_r1", "probe")
    assert mismatch_client.post("/api/robots/booster_t2/teleop/stop").status_code == 409
    assert mismatch_feed.published == []


# ---- architecture: robot knowledge stays behind the adapters ---------------------------------


def _tree(relative: str) -> ast.AST:
    return ast.parse((APP_DIR / relative).read_text(encoding="utf-8"))


def test_robot_scope_and_container_know_no_concrete_robot():
    for relative in ("services/robot_scope.py", "services/container.py"):
        for node in ast.walk(_tree(relative)):
            if isinstance(node, ast.ImportFrom):
                assert node.module not in {"app.robots.booster_t2", "app.robots.unitree_r1"}, relative
            if isinstance(node, ast.Constant):
                assert node.value not in KNOWN_ROBOT_IDS, (relative, node.value)
    imported = {n.module for n in ast.walk(_tree("services/robot_scope.py")) if isinstance(n, ast.ImportFrom)}
    assert not imported & {"app.robots.booster_t2.status_service", "app.robots.booster_t2.teleop_service", "app.robots.booster_t2.motion_service"}


ROBOT_CONSTRUCTORS = {"StatusService", "TeleopService", "MotionService", "MockFeed", "RosManager", "R1Robot"}


def test_only_the_booster_adapter_constructs_booster_paths_and_feeds():
    found = []
    for path in sorted(APP_DIR.rglob("*.py")):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Call):
                name = node.func.id if isinstance(node.func, ast.Name) else getattr(node.func, "attr", "")
                if name in ROBOT_CONSTRUCTORS:
                    found.append((path.relative_to(APP_DIR).as_posix(), name))
    assert sorted(found) == sorted([
        ("robots/booster_t2/adapter.py", "MockFeed"),
        ("robots/booster_t2/adapter.py", "RosManager"),
        ("robots/booster_t2/adapter.py", "StatusService"),
        ("robots/booster_t2/adapter.py", "TeleopService"),
        ("robots/booster_t2/adapter.py", "MotionService"),
    ])
