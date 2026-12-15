# Source atlas · Part 49

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_048.md) · [Next part](part_050.md)

<a id="f-d3c53d9f188575"></a>

#### 10.432 Booster_T2/dashboard/backend/tests/test_sensors.py

- Package and format — · python · test/development. 490 lines.
- Role Stage 23: robot-neutral sensor snapshot, Booster and Unitree normalization, isolation..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/models/runtime.py](part_037.md#f-4448b6ac67adf6), [Booster_T2/dashboard/backend/app/models/sensors.py](part_037.md#f-e08d624cba2869), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/robot_msg_convert.py](part_039.md#f-bf56eb6f27e318), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](part_040.md#f-283b9e3d572616), [Booster_T2/dashboard/backend/app/robots/unitree_r1/sensors.py](part_040.md#f-4a2ee28d983b28), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/test_robot_state.py](part_048.md#f-a81d82669c311d), [Booster_T2/dashboard/backend/tests/test_runtime_manager.py](part_048.md#f-f899ae9bc4ab3b).
- Referenced by [Booster_T2/dashboard/backend/tests/test_ai_tasks.py](part_045.md#f-27791be354e15c), [Booster_T2/dashboard/backend/tests/test_config.py](part_046.md#f-30e2ceb74c04ad), [Booster_T2/dashboard/backend/tests/test_logs.py](part_046.md#f-d25f2cec02585e), [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60), [Booster_T2/dashboard/backend/tests/test_navigation.py](part_047.md#f-8dc92f328d5e2c), [Booster_T2/dashboard/backend/tests/test_perception.py](part_047.md#f-132b66a7112316), [Booster_T2/dashboard/backend/tests/test_replay.py](part_048.md#f-c5f340ecf955b9), [Booster_T2/dashboard/backend/tests/test_safety.py](part_048.md#f-974134d5c580eb), [Booster_T2/dashboard/backend/tests/test_sensors_complete.py](#f-35c243341a7fc0).
- Definitions client_for L49, booster_snapshot L54, r1_joint L65, r1_robot_class L76, loaded_unitree L102, SpyFactory L112, test_every_group_is_present_and_typed_for_any_robot L125, test_a_group_cannot_carry_made_up_values L141, test_missing_components_are_none_never_zero L146, test_booster_mock_groups_are_labelled_simulated L156, test_booster_ros_normalization_keeps_detail L165, test_booster_t2_layout_names_and_body_groups_only_when_recognised L186, test_booster_missing_velocity_and_effort_stay_missing L200, test_booster_stale_imu_keeps_values_marked_stale L211, test_booster_without_robot_data_has_no_values L218, test_booster_malformed_low_state_is_an_error L226, test_booster_without_feed_reports_unavailable L235, test_booster_mapping_refuses_another_robots_snapshot L242, test_no_battery_is_not_reported_never_zero L248, test_booster_mock_battery_is_labelled_mock L256, test_unitree_normalization_from_the_state_reader L271, test_unitree_stale_imu_with_fresh_joints L292, test_unitree_missing_joints_effort_and_waiting_streams L299, test_unitree_decoder_error_and_reader_failure_are_errors L312, test_unitree_without_runtime_is_unavailable_and_builds_nothing L322, test_unitree_loaded_but_reader_not_started_is_unavailable L332, test_unitree_sensor_route_never_builds_a_runtime L341, test_unitree_mapping_against_the_real_state_reader L353, test_unitree_sensor_metadata_imports_no_sdk_and_starts_no_dds L397, test_active_unitree_shows_no_booster_data L422, test_a_robot_read_never_touches_the_other_adapter L432, test_a_snapshot_naming_another_robot_is_refused L441, test_unknown_robot_and_unsupported_sensors L451, imported L465, test_common_sensor_code_imports_nothing_robot_specific L476, test_unitree_sensor_mapping_never_builds_or_starts_a_runtime L481, test_robot_sensor_mappings_keep_no_timer_of_their_own L489, SensorR1Robot L79, __init__ L113, __call__ L117, Untouchable L433, Leaky L442, __init__ L80, get_joint_states L89, get_imu_state L93, get_diagnostics L96, sensor_snapshot L434, sensor_snapshot L443.

**Original source with line numbers**

```python
    1  """Stage 23: robot-neutral sensor snapshot, Booster and Unitree normalization, isolation."""
    2  
    3  from __future__ import annotations
    4  
    5  import ast
    6  import asyncio
    7  import json
    8  import subprocess
    9  import sys
   10  import textwrap
   11  from pathlib import Path
   12  
   13  import pytest
   14  from fastapi.testclient import TestClient
   15  from pydantic import ValidationError
   16  
   17  from app.config.settings import Settings
   18  from app.main import create_app
   19  from app.models.sensors import (
   20      GROUP_MODELS,
   21      BatteryValues,
   22      SensorOrigin,
   23      SensorSnapshot,
   24      SensorState,
   25  )
   26  from app.models.status import DataSource
   27  from app.robots.booster_t2 import BoosterT2Adapter
   28  from app.robots.booster_t2.ros import robot_msg_convert as conv
   29  from app.robots.booster_t2.sensors import booster_sensor_snapshot
   30  from app.robots.registry import RobotRegistry
   31  from app.robots.sensors import component, group, number, placeholder_snapshot
   32  from app.robots.unitree_r1 import UnitreeR1Adapter
   33  from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory
   34  from app.services.log_service import LogService
   35  from app.services.runtime_manager import RobotRuntimeManager
   36  from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry, robot_variant
   37  from tests.test_robot_state import SETTINGS, T, full_cache, low_state, put
   38  from tests.test_runtime_manager import TEST_INTERFACE, reader_robot_class
   39  
   40  APP = Path(__file__).resolve().parents[1] / "app"
   41  UNITREE_SRC = Path.home() / "robot_project" / "unitree_r1" / "src"
   42  GROUPS = tuple(GROUP_MODELS)
   43  NOT_REPORTED_BOTH = {"battery", "compute", "contact", "cameras", "depth", "lidar", "audio"}
   44  # Booster T2 (2026-10-07): battery bridged, cameras / depth / microphone from the relayed streams; compute is the
   45  # dashboard computer when host sampling is on (off in tests).
   46  NOT_REPORTED_BOOSTER = {"compute", "contact", "lidar"}
   47  
   48  
   49  def client_for(feed, registry=None, settings=None):
   50      app = create_app(settings or Settings(mock_mode=False), feed=feed, run_background=False, registry=registry)
   51      return TestClient(app, **LOCAL)
   52  
   53  
   54  def booster_snapshot(cache, source=DataSource.ROS):
   55      feed = FakeRosFeed()
   56      feed.cache = cache
   57      feed.source = source
   58      with client_for(feed) as c:
   59          return SensorSnapshot.model_validate(c.get("/api/robots/booster_t2/sensors").json())
   60  
   61  
   62  # ---- R1 runtime stand-in: real R1Robot signature, the real state-reader output shapes ----------
   63  
   64  
   65  def r1_joint(i, name, *, available=True, temperature=(30, 34), tau=0.25):
   66      return {
   67          "logical_index": i, "idl_index": i, "name": name, "available": available,
   68          "mode": 1 if available else None, "q": 0.1 * i if available else None, "dq": 0.0 if available else None,
   69          "tau_est": tau if available else None, "temperature": list(temperature) if available else None,
   70      }
   71  
   72  
   73  R1_NAMES = [f"R1Joint{i}" for i in range(26)]
   74  
   75  
   76  def r1_robot_class(**state):
   77      base = reader_robot_class()
   78  
   79      class SensorR1Robot(base):  # type: ignore[misc, valid-type]
   80          def __init__(self, *args, **kwargs):
   81              super().__init__(*args, **kwargs)
   82              self.streams = dict(state.get("streams", {"lowstate": "OK", "secondary_imu": "OK"}))
   83              self.joints = state.get("joints", [r1_joint(i, n) for i, n in enumerate(R1_NAMES)])
   84              self.imu = state.get("imu", {"available": True, "quaternion": [1.0, 0.0, 0.0, 0.0], "gyroscope": [0.01, 0.02, 0.03],
   85                                           "accelerometer": [0.0, 0.1, 9.81], "rpy": [0.1, -0.05, 1.5]})
   86              self.decoder = state.get("decoder", {"expected_joint_count": 26, "decoder_ok": True, "decoder_error": None})
   87              self.reads = 0
   88  
   89          def get_joint_states(self):
   90              self.reads += 1
   91              return self.joints
   92  
   93          def get_imu_state(self):
   94              return self.imu
   95  
   96          def get_diagnostics(self):
   97              return {"joint_state": self.decoder}
   98  
   99      return SensorR1Robot
  100  
  101  
  102  def loaded_unitree(**state):
  103      """A Unitree adapter whose runtime the manager loaded and started (state reception only)."""
  104      config = UnitreeR1RuntimeConfig(network_interface=TEST_INTERFACE, initialize_dds=True)
  105      adapter = UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=config, robot_class_loader=lambda c: r1_robot_class(**state)))
  106      manager = RobotRuntimeManager(RobotRegistry([BoosterT2Adapter(), adapter]), Settings(), LogService(100))
  107      manager.load("unitree_r1")
  108      asyncio.run(manager.start("unitree_r1"))
  109      return adapter
  110  
  111  
  112  class SpyFactory(UnitreeR1RuntimeFactory):
  113      def __init__(self):
  114          super().__init__(config=UnitreeR1RuntimeConfig(network_interface=TEST_INTERFACE, initialize_dds=True))
  115          self.calls = 0
  116  
  117      def __call__(self, *, enable_commands):
  118          self.calls += 1
  119          raise AssertionError("a sensor read must never build R1Robot")
  120  
  121  
  122  # ---- model -----------------------------------------------------------------------------------
  123  
  124  
  125  def test_every_group_is_present_and_typed_for_any_robot():
  126      snap = placeholder_snapshot("unitree_r1", "integration_pending", "pending")
  127      assert [g.key for g in snap.groups()] == list(GROUPS)
  128      assert all(g.state == SensorState.INTEGRATION_PENDING and not g.supported and g.values is None for g in snap.groups())
  129  
  130  
  131  @pytest.mark.parametrize(
  132      "fields",
  133      [
  134          {"state": SensorState.NOT_REPORTED, "supported": False, "values": BatteryValues(percent=0.0)},  # fake battery
  135          {"state": SensorState.LIVE, "supported": True, "available": True},  # live without values
  136          {"state": SensorState.LIVE, "supported": True, "available": False, "values": BatteryValues(percent=50.0)},
  137          {"state": SensorState.UNAVAILABLE, "supported": False},
  138          {"state": SensorState.NOT_REPORTED, "supported": True},
  139      ],
  140  )
  141  def test_a_group_cannot_carry_made_up_values(fields):
  142      with pytest.raises(ValidationError):
  143          GROUP_MODELS["battery"](key="battery", label="Battery", **fields)
  144  
  145  
  146  def test_missing_components_are_none_never_zero():
  147      assert component([1.0], 2) is None and component(None, 0) is None
  148      assert number(True) is None and number(float("nan")) is None and number("3") is None and number(0) == 0.0
  149      g = group("battery", SensorState.LIVE)  # a live source without values is NO_DATA, not zeros
  150      assert g.state == SensorState.NO_DATA and g.values is None and g.reason
  151  
  152  
  153  # ---- Booster ---------------------------------------------------------------------------------
  154  
  155  
  156  def test_booster_mock_groups_are_labelled_simulated(mock_client):
  157      snap = SensorSnapshot.model_validate(mock_client.get("/api/robots/booster_t2/sensors").json())
  158      assert snap.robot_id == "booster_t2" and snap.origin == SensorOrigin.MOCK and snap.capability == "supported"
  159      for key in ("joints", "imu", "temperatures", "odometry", "network"):
  160          g = getattr(snap, key)
  161          assert g.state == SensorState.LIVE and g.origin == SensorOrigin.MOCK, key
  162      assert snap.robot_specific[0].key == "fall_detection" and snap.robot_specific[0].origin == SensorOrigin.MOCK
  163  
  164  
  165  def test_booster_ros_normalization_keeps_detail():
  166      snap = booster_snapshot(full_cache())
  167      assert snap.origin == SensorOrigin.ROBOT
  168      joints = snap.joints.values
  169      assert joints is not None and snap.joints.state == SensorState.LIVE and snap.joints.source == T.low_state
  170      assert len(joints.joints) == 3 and joints.layout is None and joints.expected_count is None  # 3 motors: layout unknown
  171      assert joints.units == {"position": "rad", "velocity": "rad/s", "effort": "N·m", "temperature": "°C"}
  172      assert joints.joints[0].extensions == {"lost": 1}  # Booster detail kept under extensions
  173      imu = snap.imu.values
  174      assert imu.orientation.roll == pytest.approx(0.1) and imu.orientation.yaw is None  # NaN from the robot -> not reported
  175      assert imu.angular_velocity.unit == "rad/s" and imu.linear_acceleration.z == pytest.approx(9.8) and imu.quaternion is None
  176      assert snap.temperatures.values.max_c == 45.0 and snap.temperatures.values.hottest == "joint 1"
  177      assert snap.odometry.values.x == 1.0 and snap.odometry.values.yaw == 0.5 and snap.odometry.source == T.odometer
  178      assert snap.robot_specific[0].value == "IS_READY"
  179      assert {s.name for s in snap.sources} == {T.low_state, T.robot_states, T.odometer, T.fall_down, T.battery}
  180      assert snap.extensions["booster_t2"]["motors"]["count"] == 3
  181      assert set(snap.extensions) == {"booster_t2"}
  182      # Freshness is the Stage 11 topic freshness (same threshold), not a new timer.
  183      assert snap.joints.freshness.stale_after_ms == SETTINGS.robot_stale_ms
  184  
  185  
  186  def test_booster_t2_layout_names_and_body_groups_only_when_recognised():
  187      cache = full_cache()
  188      put(cache, T.low_state, conv.low_state_to_dict(low_state(temps=[40] * len(conv.T2_JOINT_NAMES))))
  189      joints = booster_snapshot(cache).joints.values
  190      assert joints.layout and joints.expected_count == len(conv.T2_JOINT_NAMES)
  191      assert joints.joints[0].name == conv.T2_JOINT_NAMES[0] and joints.joints[0].group == "Head"
  192      assert joints.joints[-1].group == "Right Leg"
  193  
  194      put(cache, T.low_state, conv.low_state_to_dict(low_state(temps=[40] * 31)))  # unknown layout: not T2-shaped
  195      joints = booster_snapshot(cache).joints.values
  196      assert len(joints.joints) == 31 and joints.layout is None and joints.expected_count is None
  197      assert joints.joints[30].name == "joint 30" and all(j.group is None for j in joints.joints)
  198  
  199  
  200  def test_booster_missing_velocity_and_effort_stay_missing():
  201      cache = full_cache()
  202      data = conv.low_state_to_dict(low_state())
  203      for joint in data["joints"]:
  204          joint.pop("dq", None)
  205          joint["tau"] = None
  206      put(cache, T.low_state, data)
  207      j = booster_snapshot(cache).joints.values.joints[0]
  208      assert j.velocity is None and j.effort is None and j.position == 0.0
  209  
  210  
  211  def test_booster_stale_imu_keeps_values_marked_stale():
  212      snap = booster_snapshot(full_cache(age_s=5.0))
  213      assert snap.imu.state == SensorState.STALE and snap.imu.available and snap.imu.freshness.stale
  214      assert "stale after" in snap.imu.reason
  215      assert next(s for s in snap.sources if s.key == "low_state").rate_hz is None  # no current rate when stale
  216  
  217  
  218  def test_booster_without_robot_data_has_no_values():
  219      snap = booster_snapshot(FakeRosFeed().cache)
  220      for key in ("joints", "imu", "temperatures", "odometry"):
  221          g = getattr(snap, key)
  222          assert g.state == SensorState.NO_DATA and g.values is None and g.supported, key
  223      assert snap.robot_specific[0].value is None
  224  
  225  
  226  def test_booster_malformed_low_state_is_an_error():
  227      cache = full_cache()
  228      cache._entries[T.low_state] = cache._entries[T.low_state].__class__(
  229          raw="{bad", received_mono=cache._entries[T.low_state].received_mono, received_wall_ms=1.0, count=1, rate_hz=None
  230      )
  231      snap = booster_snapshot(cache)
  232      assert snap.joints.state == SensorState.ERROR and snap.joints.values is None and "invalid JSON" in snap.joints.reason
  233  
  234  
  235  def test_booster_without_feed_reports_unavailable():
  236      snap = BoosterT2Adapter().sensor_snapshot()
  237      assert snap.origin == SensorOrigin.NONE
  238      assert snap.joints.state == SensorState.UNAVAILABLE and snap.joints.supported and "not attached" in snap.joints.reason
  239      assert snap.cameras.devices == ["Head stereo camera", "Waist stereo camera"]
  240  
  241  
  242  def test_booster_mapping_refuses_another_robots_snapshot(mock_client):
  243      snap = mock_client.app.state.services.status.snapshot().model_copy(update={"robot_id": "unitree_r1"})
  244      with pytest.raises(ValueError):
  245          booster_sensor_snapshot(snap, "supported")
  246  
  247  
  248  def test_no_battery_is_not_reported_never_zero():
  249      snap = loaded_unitree().sensor_snapshot()
  250      battery = snap.battery
  251      assert battery.state == SensorState.NOT_REPORTED and battery.values is None and not battery.supported and not battery.available
  252      assert battery.reason
  253      assert {g.key for g in snap.groups() if g.state == SensorState.NOT_REPORTED} == NOT_REPORTED_BOTH | {"odometry"}
  254  
  255  
  256  def test_booster_mock_battery_is_labelled_mock(mock_client):
  257      snap = SensorSnapshot.model_validate(mock_client.get("/api/robots/booster_t2/sensors").json())
  258      battery = snap.battery
  259      assert battery.state == SensorState.LIVE and battery.origin == SensorOrigin.MOCK and battery.source == T.battery
  260      assert 0 < battery.values.percent <= 100 and battery.values.voltage_v > 0 and battery.values.charging is False
  261      assert {g.key for g in snap.groups() if g.state == SensorState.NOT_REPORTED} == NOT_REPORTED_BOOSTER
  262      # Mock mode relays no camera image and no sound: unavailable, with the reason (never simulated).
  263      for key in ("cameras", "depth", "audio"):
  264          g = getattr(snap, key)
  265          assert g.state == SensorState.UNAVAILABLE and g.values is None and "Mock mode" in g.reason, key
  266  
  267  
  268  # ---- Unitree ---------------------------------------------------------------------------------
  269  
  270  
  271  def test_unitree_normalization_from_the_state_reader():
  272      snap = loaded_unitree().sensor_snapshot()
  273      assert snap.robot_id == "unitree_r1" and snap.origin == SensorOrigin.ROBOT and snap.capability == "test_later"
  274      joints = snap.joints.values
  275      assert snap.joints.state == SensorState.LIVE and snap.joints.source == "rt/lowstate"
  276      assert len(joints.joints) == 26 and joints.expected_count == 26 and joints.layout.startswith("R1")
  277      j = joints.joints[3]
  278      assert (j.name, j.index, j.group) == ("R1Joint3", 3, None)  # R1 names; no Booster body groups
  279      assert j.effort == 0.25 and j.temperature_c == 34.0  # tau_est; higher of temperature[2]
  280      assert j.extensions["temperature_raw"] == [30, 34] and j.extensions["idl_index"] == 3
  281      imu = snap.imu.values
  282      assert snap.imu.source == "rt/secondary_imu"
  283      assert (imu.quaternion.w, imu.quaternion.z) == (1.0, 0.0) and imu.orientation.yaw == 1.5
  284      assert imu.linear_acceleration.unit == "m/s²" and imu.angular_velocity.z == 0.03
  285      assert snap.temperatures.values.max_c == 34.0
  286      assert snap.network.values.transport == "DDS" and snap.network.values.link == "CONNECTED"
  287      assert snap.odometry.state == SensorState.NOT_REPORTED  # the R1 runtime reads no odometry
  288      assert snap.extensions == {"unitree_r1": {"hardware_tested": False, "state_reception": "test_later", "available_joint_count": 26}}
  289      assert snap.robot_specific == []
  290  
  291  
  292  def test_unitree_stale_imu_with_fresh_joints():
  293      snap = loaded_unitree(streams={"lowstate": "OK", "secondary_imu": "STALE"}).sensor_snapshot()
  294      assert snap.joints.state == SensorState.LIVE and not snap.joints.freshness.stale
  295      assert snap.imu.state == SensorState.STALE and snap.imu.available and snap.imu.freshness.stale
  296      assert {s.key: s.rate_hz is None for s in snap.sources}["secondary_imu"]
  297  
  298  
  299  def test_unitree_missing_joints_effort_and_waiting_streams():
  300      joints = [r1_joint(i, n, available=i < 20, tau=None) for i, n in enumerate(R1_NAMES)]
  301      snap = loaded_unitree(joints=joints).sensor_snapshot()
  302      rows = snap.joints.values.joints
  303      assert all(j.effort is None for j in rows)
  304      assert not rows[25].reported and rows[25].position is None and rows[25].temperature_c is None
  305      assert snap.extensions["unitree_r1"]["available_joint_count"] == 20
  306  
  307      waiting = loaded_unitree(streams={"lowstate": "WAITING", "secondary_imu": "WAITING"}, imu={"available": False}).sensor_snapshot()
  308      assert waiting.joints.state == SensorState.NO_DATA and waiting.imu.state == SensorState.NO_DATA
  309      assert waiting.joints.values is None and waiting.imu.values is None
  310  
  311  
  312  def test_unitree_decoder_error_and_reader_failure_are_errors():
  313      snap = loaded_unitree(decoder={"decoder_ok": False, "decoder_error": "TypeError: bad"}).sensor_snapshot()
  314      assert snap.joints.state == SensorState.ERROR and "bad" in snap.joints.reason and snap.joints.values is None
  315  
  316      adapter = loaded_unitree()
  317      adapter._runtime.get_joint_states = lambda: (_ for _ in ()).throw(RuntimeError("reader down"))
  318      snap = adapter.sensor_snapshot()
  319      assert snap.joints.state == SensorState.ERROR and "reader down" in snap.joints.reason
  320  
  321  
  322  def test_unitree_without_runtime_is_unavailable_and_builds_nothing():
  323      factory = SpyFactory()
  324      adapter = UnitreeR1Adapter(runtime_factory=factory)
  325      snap = adapter.sensor_snapshot()
  326      assert factory.calls == 0 and not adapter.runtime_loaded
  327      for key in ("joints", "imu", "temperatures", "network"):
  328          g = getattr(snap, key)
  329          assert g.state == SensorState.UNAVAILABLE and g.supported and g.values is None and "not loaded" in g.reason
  330  
  331  
  332  def test_unitree_loaded_but_reader_not_started_is_unavailable():
  333      config = UnitreeR1RuntimeConfig(network_interface=TEST_INTERFACE, initialize_dds=True)
  334      adapter = UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=config, robot_class_loader=lambda c: r1_robot_class()))
  335      adapter.get_runtime()
  336      snap = adapter.sensor_snapshot()
  337      assert snap.joints.state == SensorState.UNAVAILABLE and "not started" in snap.joints.reason
  338      assert adapter._runtime.reader_starts == 0 and adapter._runtime.reads == 0  # nothing started, nothing read
  339  
  340  
  341  def test_unitree_sensor_route_never_builds_a_runtime():
  342      factory = SpyFactory()
  343      registry = RobotRegistry([BoosterT2Adapter(), UnitreeR1Adapter(runtime_factory=factory)])
  344      with client_for(FakeRosFeed(), registry) as c:
  345          for robot in ("unitree_r1", "active"):
  346              assert c.get(f"/api/robots/{robot}/sensors").status_code == 200
  347          assert c.post("/api/robots/active/unitree_r1").status_code == 200
  348          body = c.get("/api/robots/active/sensors").json()
  349      assert body["robot_id"] == "unitree_r1" and factory.calls == 0
  350  
  351  
  352  @pytest.mark.skipif(not (UNITREE_SRC / "unitree_r1" / "state_reader.py").is_file(), reason="Unitree R1 project not found")
  353  def test_unitree_mapping_against_the_real_state_reader():
  354      """The real R1StateReader (no DDS: initialize_dds False, never started) fed with decoded messages."""
  355      script = textwrap.dedent(
  356          f"""
  357          import json, sys
  358          from types import SimpleNamespace as NS
  359          sys.path.insert(0, {str(Path(__file__).resolve().parents[1])!r})
  360          sys.path.insert(0, {str(UNITREE_SRC)!r})
  361          try:
  362              import unitree_r1.state_reader as sr
  363          except ImportError as exc:
  364              print(json.dumps({{"skip": str(exc)}})); raise SystemExit(0)
  365          def no_dds(*a, **k):
  366              raise AssertionError("DDS must not be initialized")
  367          sr.ChannelFactoryInitialize = no_dds
  368          reader = sr.R1StateReader("lo", initialize_dds=False)
  369          motor = lambda i: NS(mode=1, q=0.01 * i, dq=0.0, tau_est=0.5, temperature=[31, 36])
  370          reader._lowstate_handler(NS(motor_state=[motor(i) for i in range(35)]))
  371          reader._imu_handler(NS(quaternion=[1.0, 0.0, 0.0, 0.0], gyroscope=[0.0, 0.0, 0.1], accelerometer=[0.0, 0.0, 9.8], rpy=[0.0, 0.1, 0.2]))
  372          class Runtime:
  373              state_started = True
  374              get_stream_health = staticmethod(reader.get_stream_health)
  375              get_joint_states = staticmethod(reader.get_joint_states)
  376              get_imu_state = staticmethod(reader.get_imu_state)
  377              get_diagnostics = staticmethod(reader.get_diagnostics)
  378          from app.robots.unitree_r1.sensors import unitree_sensor_snapshot
  379          snap = unitree_sensor_snapshot(Runtime(), "test_later")
  380          print(json.dumps({{"snap": snap.model_dump(mode="json"), "subscribed": reader.lowstate_subscriber is not None,
  381                             "expected": len(sr.JOINT_MAPPING)}}))
  382          """
  383      )
  384      out = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True, timeout=120)
  385      assert out.returncode == 0, out.stderr[-2000:]
  386      result = json.loads(out.stdout.strip().splitlines()[-1])
  387      if "skip" in result:
  388          pytest.skip(f"Unitree SDK not importable: {result['skip']}")
  389      snap = SensorSnapshot.model_validate(result["snap"])
  390      assert not result["subscribed"]  # never started
  391      assert snap.joints.state == SensorState.LIVE and len(snap.joints.values.joints) == result["expected"]
  392      assert snap.joints.values.expected_count == result["expected"]
  393      assert snap.joints.values.joints[0].temperature_c == 36.0 and snap.joints.values.joints[0].effort == 0.5
  394      assert snap.imu.state == SensorState.LIVE and snap.imu.values.orientation.yaw == pytest.approx(0.2)
  395  
  396  
  397  def test_unitree_sensor_metadata_imports_no_sdk_and_starts_no_dds():
  398      """A fresh process: the sensor route for Unitree imports neither the R1 runtime nor its SDK."""
  399      script = textwrap.dedent(
  400          f"""
  401          import json, sys
  402          sys.path.insert(0, {str(Path(__file__).resolve().parents[1])!r})
  403          from fastapi.testclient import TestClient
  404          from app.config.settings import Settings
  405          from app.main import create_app
  406          app = create_app(Settings(mock_mode=True), run_background=False)
  407          with TestClient(app, base_url="http://127.0.0.1:8000", client=("127.0.0.1", 50000)) as c:
  408              body = c.get("/api/robots/unitree_r1/sensors").json()
  409          loaded = sorted(m for m in sys.modules if m.startswith(("unitree_sdk2py", "unitree_r1", "cyclonedds")))
  410          print(json.dumps({{"state": body["joints"]["state"], "loaded": loaded}}))
  411          """
  412      )
  413      out = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True, timeout=120)
  414      assert out.returncode == 0, out.stderr[-2000:]
  415      result = json.loads(out.stdout.strip().splitlines()[-1])
  416      assert result == {"state": "UNAVAILABLE", "loaded": []}
  417  
  418  
  419  # ---- isolation ---------------------------------------------------------------------------------
  420  
  421  
  422  def test_active_unitree_shows_no_booster_data():
  423      feed = FakeRosFeed().robot_live()
  424      with client_for(feed, FixedActiveRegistry("unitree_r1")) as c:
  425          booster = c.get("/api/robots/booster_t2/sensors").json()
  426          active = c.get("/api/robots/active/sensors").json()
  427      assert booster["joints"]["state"] == "LIVE"
  428      assert active["robot_id"] == "unitree_r1" and active["joints"]["values"] is None
  429      assert "booster_t2" not in active["extensions"] and "/low_state" not in json.dumps(active)
  430  
  431  
  432  def test_a_robot_read_never_touches_the_other_adapter():
  433      class Untouchable(UnitreeR1Adapter):
  434          def sensor_snapshot(self):
  435              raise AssertionError("Unitree sensors read for a Booster request")
  436  
  437      with client_for(FakeRosFeed().robot_live(), RobotRegistry([BoosterT2Adapter(), Untouchable()])) as c:
  438          assert c.get("/api/robots/booster_t2/sensors").json()["robot_id"] == "booster_t2"
  439  
  440  
  441  def test_a_snapshot_naming_another_robot_is_refused():
  442      class Leaky(UnitreeR1Adapter):
  443          def sensor_snapshot(self):
  444              return placeholder_snapshot("booster_t2", "supported", "leak")
  445  
  446      with client_for(FakeRosFeed(), RobotRegistry([BoosterT2Adapter(), Leaky()])) as c:
  447          r = c.get("/api/robots/unitree_r1/sensors")
  448      assert r.status_code == 503 and r.json()["detail"]["code"] == "CAPABILITY_UNAVAILABLE"
  449  
  450  
  451  def test_unknown_robot_and_unsupported_sensors():
  452      with client_for(FakeRosFeed(), RobotRegistry([BoosterT2Adapter(), robot_variant("unitree_r1", capabilities={"sensors": False})])) as c:
  453          assert c.get("/api/robots/nao/sensors").json()["detail"]["code"] == "ROBOT_NOT_FOUND"
  454          body = c.get("/api/robots/unitree_r1/sensors").json()
  455      assert body["capability"] == "unsupported" and {body[k]["state"] for k in GROUPS} == {"UNSUPPORTED"}
  456  
  457  
  458  # ---- architecture --------------------------------------------------------------------------------
  459  
  460  
  461  COMMON_SENSOR_MODULES = ("models/sensors.py", "robots/sensors.py", "services/sensor_service.py", "robots/base.py")
  462  ROBOT_SPECIFIC = ("app.robots.booster_t2", "app.robots.unitree_r1", "rclpy", "unitree_sdk2py", "unitree_r1", "booster_interface", "cyclonedds")
  463  
  464  
  465  def imported(path: Path) -> set[str]:
  466      names: set[str] = set()
  467      for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
  468          if isinstance(node, ast.Import):
  469              names.update(a.name for a in node.names)
  470          elif isinstance(node, ast.ImportFrom) and node.module:
  471              names.add(node.module)
  472      return names
  473  
  474  
  475  @pytest.mark.parametrize("module", COMMON_SENSOR_MODULES)
  476  def test_common_sensor_code_imports_nothing_robot_specific(module):
  477      bad = {n for n in imported(APP / module) if n.startswith(ROBOT_SPECIFIC)}
  478      assert not bad, f"{module} imports {bad}"
  479  
  480  
  481  def test_unitree_sensor_mapping_never_builds_or_starts_a_runtime():
  482      tree = ast.parse((APP / "robots/unitree_r1/sensors.py").read_text(encoding="utf-8"))
  483      called = {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
  484      assert not called & {"get_runtime", "start_state_reader", "load_runtime", "start", "initialize_commands", "arm", "execute"}
  485      assert not {n for n in imported(APP / "robots/unitree_r1/sensors.py") if n.startswith(("unitree_sdk2py", "unitree_r1."))}
  486  
  487  
  488  @pytest.mark.parametrize("module", ["robots/booster_t2/sensors.py", "robots/unitree_r1/sensors.py"])
  489  def test_robot_sensor_mappings_keep_no_timer_of_their_own(module):
  490      assert "time" not in imported(APP / module)  # freshness comes from the Stage 11 sources
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 23: robot-neutral sensor snapshot, Booster and Unitree normalization, isolation.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import asyncio | Python import | import asyncio | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | import subprocess | Python import | import subprocess | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | import textwrap | Python import | import textwrap | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from pydantic import ValidationError | Python import | from pydantic import ValidationError | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.models.sensors import ( | Python import | from app.models.sensors import GROUP_MODELS, BatteryValues, SensorOrigin, SensorSnapshot, SensorState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | GROUP_MODELS, | Statement / continuation | Contributes GROUP_MODELS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | BatteryValues, | Statement / continuation | Contributes BatteryValues, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | SensorOrigin, | Statement / continuation | Contributes SensorOrigin, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | SensorSnapshot, | Statement / continuation | Contributes SensorSnapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | SensorState, | Statement / continuation | Contributes SensorState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | from app.models.status import DataSource | Python import | from app.models.status import DataSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.robots.booster_t2.ros import robot_msg_convert as conv | Python import | from app.robots.booster_t2.ros import robot_msg_convert as conv | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from app.robots.booster_t2.sensors import booster_sensor_snapshot | Python import | from app.robots.booster_t2.sensors import booster_sensor_snapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from app.robots.sensors import component, group, number, placeholder_snapshot | Python import | from app.robots.sensors import component, group, number, placeholder_snapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from app.robots.unitree_r1 import UnitreeR1Adapter | Python import | from app.robots.unitree_r1 import UnitreeR1Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory | Python import | from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 | from app.services.runtime_manager import RobotRuntimeManager | Python import | from app.services.runtime_manager import RobotRuntimeManager | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 36 | from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry, robot_variant | Python import | from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry, robot_variant | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 37 | from tests.test_robot_state import SETTINGS, T, full_cache, low_state, put | Python import | from tests.test_robot_state import SETTINGS, T, full_cache, low_state, put | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 38 | from tests.test_runtime_manager import TEST_INTERFACE, reader_robot_class | Python import | from tests.test_runtime_manager import TEST_INTERFACE, reader_robot_class | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | APP = Path(__file__).resolve().parents[1] / "app" | Assignment / annotation | Updates APP from Path(__file__).resolve().parents[1] / 'app'. | Evaluated in module / file scope; state changes may affect later calls. | APP |
| 41 | UNITREE_SRC = Path.home() / "robot_project" / "unitree_r1" / "src" | Assignment / annotation | Updates UNITREE_SRC from Path.home() / 'robot_project' / 'unitree_r1' / 'src'. | Evaluated in module / file scope; state changes may affect later calls. | UNITREE_SRC |
| 42 | GROUPS = tuple(GROUP_MODELS) | Assignment / annotation | Updates GROUPS from tuple(GROUP_MODELS). | Evaluated in module / file scope; state changes may affect later calls. | GROUPS |
| 43 | NOT_REPORTED_BOTH = {"battery", "compute", "contact", "cameras", "depth", "lidar", "audio"} | Assignment / annotation | Updates NOT_REPORTED_BOTH from {'battery', 'compute', 'contact', 'cameras', 'depth', 'lidar', 'audio'}. | Evaluated in module / file scope; state changes may affect later calls. | NOT_REPORTED_BOTH |
| 44 | # Booster T2 (2026-10-07): battery bridged, cameras / depth / microphone from the relayed streams; compute is the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | # dashboard computer when host sampling is on (off in tests). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 46 | NOT_REPORTED_BOOSTER = {"compute", "contact", "lidar"} | Assignment / annotation | Updates NOT_REPORTED_BOOSTER from {'compute', 'contact', 'lidar'}. | Evaluated in module / file scope; state changes may affect later calls. | NOT_REPORTED_BOOSTER |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | def client_for(feed, registry=None, settings=None): | Function definition | Binds client_for with arguments feed, registry=None, settings=None . | Defines the callable during module or class initialization; body runs on invocation. | client_for |
| 50 | app = create_app(settings or Settings(mock_mode=False), feed=feed, run_background=False, registry=registry) | Assignment / annotation | Updates app from create_app(settings or Settings(mock_mode=False), feed=feed, run_background=False, registry=registry). | Evaluated in client_for; state changes may affect later calls. | app |
| 51 | return TestClient(app, **LOCAL) | Return | Exits with TestClient(app, **LOCAL). | Control and any result return to the caller. | Caller |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | def booster_snapshot(cache, source=DataSource.ROS): | Function definition | Binds booster_snapshot with arguments cache, source=DataSource.ROS . | Defines the callable during module or class initialization; body runs on invocation. | booster_snapshot |
| 55 | feed = FakeRosFeed() | Assignment / annotation | Updates feed from FakeRosFeed(). | Evaluated in booster_snapshot; state changes may affect later calls. | feed |
| 56 | feed.cache = cache | Assignment / annotation | Updates feed.cache from cache. | Evaluated in booster_snapshot; state changes may affect later calls. | feed.cache |
| 57 | feed.source = source | Assignment / annotation | Updates feed.source from source. | Evaluated in booster_snapshot; state changes may affect later calls. | feed.source |
| 58 | with client_for(feed) as c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 59 | return SensorSnapshot.model_validate(c.get("/api/robots/booster_t2/sensors").json()) | Return | Exits with SensorSnapshot.model_validate(c.get('/api/robots/booster_t2/sensors').json()). | Control and any result return to the caller. | Caller |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | # ---- R1 runtime stand-in: real R1Robot signature, the real state-reader output shapes ---------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | def r1_joint(i, name, *, available=True, temperature=(30, 34), tau=0.25): | Function definition | Binds r1_joint with arguments i, name, *, available=True, temperature=(30, 34), tau=0.25 . | Defines the callable during module or class initialization; body runs on invocation. | r1_joint |
| 66 | return { | Return | Exits with {'logical_index': i, 'idl_index': i, 'name': name, 'available': available, 'mode': 1 if available else None, 'q': 0.1 * i if available else None…. | Control and any result return to the caller. | Caller |
| 67 | "logical_index": i, "idl_index": i, "name": name, "available": available, | Statement / continuation | Contributes "logical_index": i, "idl_index": i, "name": name, "available": available, to the surrounding expression, declaration or configuration. | Interpreted in r1_joint; effects depend on adjacent lines. | Enclosing construct |
| 68 | "mode": 1 if available else None, "q": 0.1 * i if available else None, "dq": 0.0 if available else None, | Statement / continuation | Contributes "mode": 1 if available else None, "q": 0.1 * i if available else None, "dq": 0.0 if available else None, to the surrounding expression, declaration or configuration. | Interpreted in r1_joint; effects depend on adjacent lines. | Enclosing construct |
| 69 | "tau_est": tau if available else None, "temperature": list(temperature) if available else None, | Function or method call | Applies list to temperature. | Runs when r1_joint reaches the expression. | list |
| 70 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | R1_NAMES = [f"R1Joint{i}" for i in range(26)] | Assignment / annotation | Updates R1_NAMES from [f'R1Joint{i}' for i in range(26)]. | Evaluated in module / file scope; state changes may affect later calls. | R1_NAMES |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | def r1_robot_class(**state): | Function definition | Binds r1_robot_class with arguments **state . | Defines the callable during module or class initialization; body runs on invocation. | r1_robot_class |
| 77 | base = reader_robot_class() | Assignment / annotation | Updates base from reader_robot_class(). | Evaluated in r1_robot_class; state changes may affect later calls. | base |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | class SensorR1Robot(base):  # type: ignore[misc, valid-type] | Class definition | Binds SensorR1Robot with bases base. | Class body is evaluated when the definition is reached. | SensorR1Robot |
| 80 | def __init__(self, *args, **kwargs): | Function definition | Binds __init__ with arguments self, *args, **kwargs . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 81 | super().__init__(*args, **kwargs) | Function or method call | Applies super().__init__ to *args. | Runs when r1_robot_class.SensorR1Robot.__init__ reaches the expression. | super().__init__ |
| 82 | self.streams = dict(state.get("streams", {"lowstate": "OK", "secondary_imu": "OK"})) | Assignment / annotation | Updates self.streams from dict(state.get('streams', {'lowstate': 'OK', 'secondary_imu': 'OK'})). | Evaluated in r1_robot_class.SensorR1Robot.__init__; state changes may affect later calls. | self.streams |
| 83 | self.joints = state.get("joints", [r1_joint(i, n) for i, n in enumerate(R1_NAMES)]) | Assignment / annotation | Updates self.joints from state.get('joints', [r1_joint(i, n) for i, n in enumerate(R1_NAMES)]). | Evaluated in r1_robot_class.SensorR1Robot.__init__; state changes may affect later calls. | self.joints |
| 84 | self.imu = state.get("imu", {"available": True, "quaternion": [1.0, 0.0, 0.0, 0.0], "gyroscope": [0.01, 0.02, 0.03], | Assignment / annotation | Updates self.imu from state.get('imu', {'available': True, 'quaternion': [1.0, 0.0, 0.0, 0.0], 'gyroscope': [0.01, 0.02, 0.03], 'accelerometer': [0.0, 0.1, 9.81], 'rpy': [0.1, -0.05…. | Evaluated in r1_robot_class.SensorR1Robot.__init__; state changes may affect later calls. | self.imu |
| 85 | "accelerometer": [0.0, 0.1, 9.81], "rpy": [0.1, -0.05, 1.5]}) | Statement / continuation | Contributes "accelerometer": [0.0, 0.1, 9.81], "rpy": [0.1, -0.05, 1.5]}) to the surrounding expression, declaration or configuration. | Interpreted in r1_robot_class.SensorR1Robot.__init__; effects depend on adjacent lines. | Enclosing construct |
| 86 | self.decoder = state.get("decoder", {"expected_joint_count": 26, "decoder_ok": True, "decoder_error": None}) | Assignment / annotation | Updates self.decoder from state.get('decoder', {'expected_joint_count': 26, 'decoder_ok': True, 'decoder_error': None}). | Evaluated in r1_robot_class.SensorR1Robot.__init__; state changes may affect later calls. | self.decoder |
| 87 | self.reads = 0 | Assignment / annotation | Updates self.reads from 0. | Evaluated in r1_robot_class.SensorR1Robot.__init__; state changes may affect later calls. | self.reads |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | def get_joint_states(self): | Function definition | Binds get_joint_states with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | get_joint_states |
| 90 | self.reads += 1 | Assignment / annotation | Updates self.reads from 1. | Evaluated in r1_robot_class.SensorR1Robot.get_joint_states; state changes may affect later calls. | self.reads |
| 91 | return self.joints | Return | Exits with self.joints. | Control and any result return to the caller. | Caller |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | def get_imu_state(self): | Function definition | Binds get_imu_state with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | get_imu_state |
| 94 | return self.imu | Return | Exits with self.imu. | Control and any result return to the caller. | Caller |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | def get_diagnostics(self): | Function definition | Binds get_diagnostics with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | get_diagnostics |
| 97 | return {"joint_state": self.decoder} | Return | Exits with {'joint_state': self.decoder}. | Control and any result return to the caller. | Caller |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | return SensorR1Robot | Return | Exits with SensorR1Robot. | Control and any result return to the caller. | Caller |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | def loaded_unitree(**state): | Function definition | Binds loaded_unitree with arguments **state . | Defines the callable during module or class initialization; body runs on invocation. | loaded_unitree |
| 103 | """A Unitree adapter whose runtime the manager loaded and started (state reception only).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 104 | config = UnitreeR1RuntimeConfig(network_interface=TEST_INTERFACE, initialize_dds=True) | Assignment / annotation | Updates config from UnitreeR1RuntimeConfig(network_interface=TEST_INTERFACE, initialize_dds=True). | Evaluated in loaded_unitree; state changes may affect later calls. | config |
| 105 | adapter = UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=config, robot_class_loader=lambda c: r1_robot_class(**state))) | Assignment / annotation | Updates adapter from UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=config, robot_class_loader=lambda c: r1_robot_class(**state))). | Evaluated in loaded_unitree; state changes may affect later calls. | adapter |
| 106 | manager = RobotRuntimeManager(RobotRegistry([BoosterT2Adapter(), adapter]), Settings(), LogService(100)) | Assignment / annotation | Updates manager from RobotRuntimeManager(RobotRegistry([BoosterT2Adapter(), adapter]), Settings(), LogService(100)). | Evaluated in loaded_unitree; state changes may affect later calls. | manager |
| 107 | manager.load("unitree_r1") | Function or method call | Applies manager.load to 'unitree_r1'. | Runs when loaded_unitree reaches the expression. | manager.load |
| 108 | asyncio.run(manager.start("unitree_r1")) | API call | Invokes asyncio.run with the resolved arguments. | manager.start('unitree_r1'). Runs in loaded_unitree. | asyncio.run |
| 109 | return adapter | Return | Exits with adapter. | Control and any result return to the caller. | Caller |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | class SpyFactory(UnitreeR1RuntimeFactory): | Class definition | Binds SpyFactory with bases UnitreeR1RuntimeFactory. | Class body is evaluated when the definition is reached. | SpyFactory |
| 113 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 114 | super().__init__(config=UnitreeR1RuntimeConfig(network_interface=TEST_INTERFACE, initialize_dds=True)) | Function or method call | Applies super().__init__ to the configured arguments. | Runs when SpyFactory.__init__ reaches the expression. | super().__init__ |
| 115 | self.calls = 0 | Assignment / annotation | Updates self.calls from 0. | Evaluated in SpyFactory.__init__; state changes may affect later calls. | self.calls |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | def __call__(self, *, enable_commands): | Function definition | Binds __call__ with arguments self, *, enable_commands . | Defines the callable during module or class initialization; body runs on invocation. | __call__ |
| 118 | self.calls += 1 | Assignment / annotation | Updates self.calls from 1. | Evaluated in SpyFactory.__call__; state changes may affect later calls. | self.calls |
| 119 | raise AssertionError("a sensor read must never build R1Robot") | Exception | Raises AssertionError('a sensor read must never build R1Robot'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | # ---- model ----------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | def test_every_group_is_present_and_typed_for_any_robot(): | Function definition | Binds test_every_group_is_present_and_typed_for_any_robot with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_every_group_is_present_and_typed_for_any_robot |
| 126 | snap = placeholder_snapshot("unitree_r1", "integration_pending", "pending") | Assignment / annotation | Updates snap from placeholder_snapshot('unitree_r1', 'integration_pending', 'pending'). | Evaluated in test_every_group_is_present_and_typed_for_any_robot; state changes may affect later calls. | snap |
| 127 | assert [g.key for g in snap.groups()] == list(GROUPS) | Assertion | Checks [g.key for g in snap.groups()] == list(GROUPS). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 128 | assert all(g.state == SensorState.INTEGRATION_PENDING and not g.supported and g.values is None for g in snap.groups()) | Assertion | Checks all((g.state == SensorState.INTEGRATION_PENDING and (not g.supported) and (g.values is None) for g in snap.groups())). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | @pytest.mark.parametrize( | Function or method call | Applies pytest.mark.parametrize to 'fields', [{'state': SensorState.NOT_REPORTED, 'supported': False, 'values': BatteryValues(percent=0.0)}, {'state': SensorState.LIVE, 'supported…. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 132 | "fields", | Statement / continuation | Contributes "fields", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 | {"state": SensorState.NOT_REPORTED, "supported": False, "values": BatteryValues(percent=0.0)},  # fake battery | Function or method call | Applies BatteryValues to the configured arguments. | Runs when module / file scope reaches the expression. | BatteryValues |
| 135 | {"state": SensorState.LIVE, "supported": True, "available": True},  # live without values | Statement / continuation | Contributes {"state": SensorState.LIVE, "supported": True, "available": True}, # live without values to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | {"state": SensorState.LIVE, "supported": True, "available": False, "values": BatteryValues(percent=50.0)}, | Function or method call | Applies BatteryValues to the configured arguments. | Runs when module / file scope reaches the expression. | BatteryValues |
| 137 | {"state": SensorState.UNAVAILABLE, "supported": False}, | Statement / continuation | Contributes {"state": SensorState.UNAVAILABLE, "supported": False}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | {"state": SensorState.NOT_REPORTED, "supported": True}, | Statement / continuation | Contributes {"state": SensorState.NOT_REPORTED, "supported": True}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 140 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 141 | def test_a_group_cannot_carry_made_up_values(fields): | Function definition | Binds test_a_group_cannot_carry_made_up_values with arguments fields . | Defines the callable during module or class initialization; body runs on invocation. | test_a_group_cannot_carry_made_up_values |
| 142 | with pytest.raises(ValidationError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 143 | GROUP_MODELS["battery"](key="battery", label="Battery", **fields) | Function or method call | Applies GROUP_MODELS['battery'] to the configured arguments. | Runs when test_a_group_cannot_carry_made_up_values reaches the expression. | GROUP_MODELS['battery'] |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | def test_missing_components_are_none_never_zero(): | Function definition | Binds test_missing_components_are_none_never_zero with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_missing_components_are_none_never_zero |
| 147 | assert component([1.0], 2) is None and component(None, 0) is None | Assertion | Checks component([1.0], 2) is None and component(None, 0) is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 148 | assert number(True) is None and number(float("nan")) is None and number("3") is None and number(0) == 0.0 | Assertion | Checks number(True) is None and number(float('nan')) is None and (number('3') is None) and (number(0) == 0.0). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 149 | g = group("battery", SensorState.LIVE)  # a live source without values is NO_DATA, not zeros | Assignment / annotation | Updates g from group('battery', SensorState.LIVE). | Evaluated in test_missing_components_are_none_never_zero; state changes may affect later calls. | g |
| 150 | assert g.state == SensorState.NO_DATA and g.values is None and g.reason | Assertion | Checks g.state == SensorState.NO_DATA and g.values is None and g.reason. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | # ---- Booster --------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | def test_booster_mock_groups_are_labelled_simulated(mock_client): | Function definition | Binds test_booster_mock_groups_are_labelled_simulated with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_mock_groups_are_labelled_simulated |
| 157 | snap = SensorSnapshot.model_validate(mock_client.get("/api/robots/booster_t2/sensors").json()) | Assignment / annotation | Updates snap from SensorSnapshot.model_validate(mock_client.get('/api/robots/booster_t2/sensors').json()). | Evaluated in test_booster_mock_groups_are_labelled_simulated; state changes may affect later calls. | snap |
| 158 | assert snap.robot_id == "booster_t2" and snap.origin == SensorOrigin.MOCK and snap.capability == "supported" | Assertion | Checks snap.robot_id == 'booster_t2' and snap.origin == SensorOrigin.MOCK and (snap.capability == 'supported'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 159 | for key in ("joints", "imu", "temperatures", "odometry", "network"): | Iteration | Binds key for members of ('joints', 'imu', 'temperatures', 'odometry', 'network'). | Repeats the enclosed operations in test_booster_mock_groups_are_labelled_simulated. | Loop body |
| 160 | g = getattr(snap, key) | Assignment / annotation | Updates g from getattr(snap, key). | Evaluated in test_booster_mock_groups_are_labelled_simulated; state changes may affect later calls. | g |
| 161 | assert g.state == SensorState.LIVE and g.origin == SensorOrigin.MOCK, key | Assertion | Checks g.state == SensorState.LIVE and g.origin == SensorOrigin.MOCK. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 162 | assert snap.robot_specific[0].key == "fall_detection" and snap.robot_specific[0].origin == SensorOrigin.MOCK | Assertion | Checks snap.robot_specific[0].key == 'fall_detection' and snap.robot_specific[0].origin == SensorOrigin.MOCK. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | def test_booster_ros_normalization_keeps_detail(): | Function definition | Binds test_booster_ros_normalization_keeps_detail with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_ros_normalization_keeps_detail |
| 166 | snap = booster_snapshot(full_cache()) | Assignment / annotation | Updates snap from booster_snapshot(full_cache()). | Evaluated in test_booster_ros_normalization_keeps_detail; state changes may affect later calls. | snap |
| 167 | assert snap.origin == SensorOrigin.ROBOT | Assertion | Checks snap.origin == SensorOrigin.ROBOT. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 168 | joints = snap.joints.values | Assignment / annotation | Updates joints from snap.joints.values. | Evaluated in test_booster_ros_normalization_keeps_detail; state changes may affect later calls. | joints |
| 169 | assert joints is not None and snap.joints.state == SensorState.LIVE and snap.joints.source == T.low_state | Assertion | Checks joints is not None and snap.joints.state == SensorState.LIVE and (snap.joints.source == T.low_state). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 170 | assert len(joints.joints) == 3 and joints.layout is None and joints.expected_count is None  # 3 motors: layout unknown | Assertion | Checks len(joints.joints) == 3 and joints.layout is None and (joints.expected_count is None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 171 | assert joints.units == {"position": "rad", "velocity": "rad/s", "effort": "N·m", "temperature": "°C"} | Assertion | Checks joints.units == {'position': 'rad', 'velocity': 'rad/s', 'effort': 'N·m', 'temperature': '°C'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 172 | assert joints.joints[0].extensions == {"lost": 1}  # Booster detail kept under extensions | Assertion | Checks joints.joints[0].extensions == {'lost': 1}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 173 | imu = snap.imu.values | Assignment / annotation | Updates imu from snap.imu.values. | Evaluated in test_booster_ros_normalization_keeps_detail; state changes may affect later calls. | imu |
| 174 | assert imu.orientation.roll == pytest.approx(0.1) and imu.orientation.yaw is None  # NaN from the robot -&gt; not reported | Assertion | Checks imu.orientation.roll == pytest.approx(0.1) and imu.orientation.yaw is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 175 | assert imu.angular_velocity.unit == "rad/s" and imu.linear_acceleration.z == pytest.approx(9.8) and imu.quaternion is None | Assertion | Checks imu.angular_velocity.unit == 'rad/s' and imu.linear_acceleration.z == pytest.approx(9.8) and (imu.quaternion is None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 176 | assert snap.temperatures.values.max_c == 45.0 and snap.temperatures.values.hottest == "joint 1" | Assertion | Checks snap.temperatures.values.max_c == 45.0 and snap.temperatures.values.hottest == 'joint 1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 177 | assert snap.odometry.values.x == 1.0 and snap.odometry.values.yaw == 0.5 and snap.odometry.source == T.odometer | Assertion | Checks snap.odometry.values.x == 1.0 and snap.odometry.values.yaw == 0.5 and (snap.odometry.source == T.odometer). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 178 | assert snap.robot_specific[0].value == "IS_READY" | Assertion | Checks snap.robot_specific[0].value == 'IS_READY'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 179 | assert {s.name for s in snap.sources} == {T.low_state, T.robot_states, T.odometer, T.fall_down, T.battery} | Assertion | Checks {s.name for s in snap.sources} == {T.low_state, T.robot_states, T.odometer, T.fall_down, T.battery}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 180 | assert snap.extensions["booster_t2"]["motors"]["count"] == 3 | Assertion | Checks snap.extensions['booster_t2']['motors']['count'] == 3. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 181 | assert set(snap.extensions) == {"booster_t2"} | Assertion | Checks set(snap.extensions) == {'booster_t2'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 182 | # Freshness is the Stage 11 topic freshness (same threshold), not a new timer. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 183 | assert snap.joints.freshness.stale_after_ms == SETTINGS.robot_stale_ms | Assertion | Checks snap.joints.freshness.stale_after_ms == SETTINGS.robot_stale_ms. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | def test_booster_t2_layout_names_and_body_groups_only_when_recognised(): | Function definition | Binds test_booster_t2_layout_names_and_body_groups_only_when_recognised with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_t2_layout_names_and_body_groups_only_when_recognised |
| 187 | cache = full_cache() | Assignment / annotation | Updates cache from full_cache(). | Evaluated in test_booster_t2_layout_names_and_body_groups_only_when_recognised; state changes may affect later calls. | cache |
| 188 | put(cache, T.low_state, conv.low_state_to_dict(low_state(temps=[40] * len(conv.T2_JOINT_NAMES)))) | Function or method call | Applies put to cache, T.low_state, conv.low_state_to_dict(low_state(temps=[40] * len(conv.T2_JOINT_NAMES))). | Runs when test_booster_t2_layout_names_and_body_groups_only_when_recognised reaches the expression. | put |
| 189 | joints = booster_snapshot(cache).joints.values | Assignment / annotation | Updates joints from booster_snapshot(cache).joints.values. | Evaluated in test_booster_t2_layout_names_and_body_groups_only_when_recognised; state changes may affect later calls. | joints |
| 190 | assert joints.layout and joints.expected_count == len(conv.T2_JOINT_NAMES) | Assertion | Checks joints.layout and joints.expected_count == len(conv.T2_JOINT_NAMES). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 191 | assert joints.joints[0].name == conv.T2_JOINT_NAMES[0] and joints.joints[0].group == "Head" | Assertion | Checks joints.joints[0].name == conv.T2_JOINT_NAMES[0] and joints.joints[0].group == 'Head'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 192 | assert joints.joints[-1].group == "Right Leg" | Assertion | Checks joints.joints[-1].group == 'Right Leg'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | put(cache, T.low_state, conv.low_state_to_dict(low_state(temps=[40] * 31)))  # unknown layout: not T2-shaped | Function or method call | Applies put to cache, T.low_state, conv.low_state_to_dict(low_state(temps=[40] * 31)). | Runs when test_booster_t2_layout_names_and_body_groups_only_when_recognised reaches the expression. | put |
| 195 | joints = booster_snapshot(cache).joints.values | Assignment / annotation | Updates joints from booster_snapshot(cache).joints.values. | Evaluated in test_booster_t2_layout_names_and_body_groups_only_when_recognised; state changes may affect later calls. | joints |
| 196 | assert len(joints.joints) == 31 and joints.layout is None and joints.expected_count is None | Assertion | Checks len(joints.joints) == 31 and joints.layout is None and (joints.expected_count is None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 197 | assert joints.joints[30].name == "joint 30" and all(j.group is None for j in joints.joints) | Assertion | Checks joints.joints[30].name == 'joint 30' and all((j.group is None for j in joints.joints)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | def test_booster_missing_velocity_and_effort_stay_missing(): | Function definition | Binds test_booster_missing_velocity_and_effort_stay_missing with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_missing_velocity_and_effort_stay_missing |
| 201 | cache = full_cache() | Assignment / annotation | Updates cache from full_cache(). | Evaluated in test_booster_missing_velocity_and_effort_stay_missing; state changes may affect later calls. | cache |
| 202 | data = conv.low_state_to_dict(low_state()) | Assignment / annotation | Updates data from conv.low_state_to_dict(low_state()). | Evaluated in test_booster_missing_velocity_and_effort_stay_missing; state changes may affect later calls. | data |
| 203 | for joint in data["joints"]: | Iteration | Binds joint for members of data['joints']. | Repeats the enclosed operations in test_booster_missing_velocity_and_effort_stay_missing. | Loop body |
| 204 | joint.pop("dq", None) | Function or method call | Applies joint.pop to 'dq', None. | Runs when test_booster_missing_velocity_and_effort_stay_missing reaches the expression. | joint.pop |
| 205 | joint["tau"] = None | Assignment / annotation | Updates joint['tau'] from None. | Evaluated in test_booster_missing_velocity_and_effort_stay_missing; state changes may affect later calls. | joint['tau'] |
| 206 | put(cache, T.low_state, data) | Function or method call | Applies put to cache, T.low_state, data. | Runs when test_booster_missing_velocity_and_effort_stay_missing reaches the expression. | put |
| 207 | j = booster_snapshot(cache).joints.values.joints[0] | Assignment / annotation | Updates j from booster_snapshot(cache).joints.values.joints[0]. | Evaluated in test_booster_missing_velocity_and_effort_stay_missing; state changes may affect later calls. | j |
| 208 | assert j.velocity is None and j.effort is None and j.position == 0.0 | Assertion | Checks j.velocity is None and j.effort is None and (j.position == 0.0). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 | def test_booster_stale_imu_keeps_values_marked_stale(): | Function definition | Binds test_booster_stale_imu_keeps_values_marked_stale with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_stale_imu_keeps_values_marked_stale |
| 212 | snap = booster_snapshot(full_cache(age_s=5.0)) | Assignment / annotation | Updates snap from booster_snapshot(full_cache(age_s=5.0)). | Evaluated in test_booster_stale_imu_keeps_values_marked_stale; state changes may affect later calls. | snap |
| 213 | assert snap.imu.state == SensorState.STALE and snap.imu.available and snap.imu.freshness.stale | Assertion | Checks snap.imu.state == SensorState.STALE and snap.imu.available and snap.imu.freshness.stale. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 214 | assert "stale after" in snap.imu.reason | Assertion | Checks 'stale after' in snap.imu.reason. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 215 | assert next(s for s in snap.sources if s.key == "low_state").rate_hz is None  # no current rate when stale | Assertion | Checks next((s for s in snap.sources if s.key == 'low_state')).rate_hz is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 | def test_booster_without_robot_data_has_no_values(): | Function definition | Binds test_booster_without_robot_data_has_no_values with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_without_robot_data_has_no_values |
| 219 | snap = booster_snapshot(FakeRosFeed().cache) | Assignment / annotation | Updates snap from booster_snapshot(FakeRosFeed().cache). | Evaluated in test_booster_without_robot_data_has_no_values; state changes may affect later calls. | snap |
| 220 | for key in ("joints", "imu", "temperatures", "odometry"): | Iteration | Binds key for members of ('joints', 'imu', 'temperatures', 'odometry'). | Repeats the enclosed operations in test_booster_without_robot_data_has_no_values. | Loop body |
| 221 | g = getattr(snap, key) | Assignment / annotation | Updates g from getattr(snap, key). | Evaluated in test_booster_without_robot_data_has_no_values; state changes may affect later calls. | g |
| 222 | assert g.state == SensorState.NO_DATA and g.values is None and g.supported, key | Assertion | Checks g.state == SensorState.NO_DATA and g.values is None and g.supported. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 223 | assert snap.robot_specific[0].value is None | Assertion | Checks snap.robot_specific[0].value is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 | def test_booster_malformed_low_state_is_an_error(): | Function definition | Binds test_booster_malformed_low_state_is_an_error with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_malformed_low_state_is_an_error |
| 227 | cache = full_cache() | Assignment / annotation | Updates cache from full_cache(). | Evaluated in test_booster_malformed_low_state_is_an_error; state changes may affect later calls. | cache |
| 228 | cache._entries[T.low_state] = cache._entries[T.low_state].__class__( | Assignment / annotation | Updates cache._entries[T.low_state] from cache._entries[T.low_state].__class__(raw='{bad', received_mono=cache._entries[T.low_state].received_mono, received_wall_ms=1.0, count=1, rate_hz=None). | Evaluated in test_booster_malformed_low_state_is_an_error; state changes may affect later calls. | cache._entries[T.low_state] |
| 229 | raw="{bad", received_mono=cache._entries[T.low_state].received_mono, received_wall_ms=1.0, count=1, rate_hz=None | Statement / continuation | Contributes raw="{bad", received_mono=cache._entries[T.low_state].received_mono, received_wall_ms=1.0, count=1, rate_hz=None to the surrounding expression, declaration or configuration. | Interpreted in test_booster_malformed_low_state_is_an_error; effects depend on adjacent lines. | Enclosing construct |
| 230 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 231 | snap = booster_snapshot(cache) | Assignment / annotation | Updates snap from booster_snapshot(cache). | Evaluated in test_booster_malformed_low_state_is_an_error; state changes may affect later calls. | snap |
| 232 | assert snap.joints.state == SensorState.ERROR and snap.joints.values is None and "invalid JSON" in snap.joints.reason | Assertion | Checks snap.joints.state == SensorState.ERROR and snap.joints.values is None and ('invalid JSON' in snap.joints.reason). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 235 | def test_booster_without_feed_reports_unavailable(): | Function definition | Binds test_booster_without_feed_reports_unavailable with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_without_feed_reports_unavailable |
| 236 | snap = BoosterT2Adapter().sensor_snapshot() | Assignment / annotation | Updates snap from BoosterT2Adapter().sensor_snapshot(). | Evaluated in test_booster_without_feed_reports_unavailable; state changes may affect later calls. | snap |
| 237 | assert snap.origin == SensorOrigin.NONE | Assertion | Checks snap.origin == SensorOrigin.NONE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 238 | assert snap.joints.state == SensorState.UNAVAILABLE and snap.joints.supported and "not attached" in snap.joints.reason | Assertion | Checks snap.joints.state == SensorState.UNAVAILABLE and snap.joints.supported and ('not attached' in snap.joints.reason). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 239 | assert snap.cameras.devices == ["Head stereo camera", "Waist stereo camera"] | Assertion | Checks snap.cameras.devices == ['Head stereo camera', 'Waist stereo camera']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 | def test_booster_mapping_refuses_another_robots_snapshot(mock_client): | Function definition | Binds test_booster_mapping_refuses_another_robots_snapshot with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_mapping_refuses_another_robots_snapshot |
| 243 | snap = mock_client.app.state.services.status.snapshot().model_copy(update={"robot_id": "unitree_r1"}) | Assignment / annotation | Updates snap from mock_client.app.state.services.status.snapshot().model_copy(update={'robot_id': 'unitree_r1'}). | Evaluated in test_booster_mapping_refuses_another_robots_snapshot; state changes may affect later calls. | snap |
| 244 | with pytest.raises(ValueError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 245 | booster_sensor_snapshot(snap, "supported") | Function or method call | Applies booster_sensor_snapshot to snap, 'supported'. | Runs when test_booster_mapping_refuses_another_robots_snapshot reaches the expression. | booster_sensor_snapshot |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | def test_no_battery_is_not_reported_never_zero(): | Function definition | Binds test_no_battery_is_not_reported_never_zero with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_no_battery_is_not_reported_never_zero |
| 249 | snap = loaded_unitree().sensor_snapshot() | Assignment / annotation | Updates snap from loaded_unitree().sensor_snapshot(). | Evaluated in test_no_battery_is_not_reported_never_zero; state changes may affect later calls. | snap |
| 250 | battery = snap.battery | Assignment / annotation | Updates battery from snap.battery. | Evaluated in test_no_battery_is_not_reported_never_zero; state changes may affect later calls. | battery |
| 251 | assert battery.state == SensorState.NOT_REPORTED and battery.values is None and not battery.supported and not battery.available | Assertion | Checks battery.state == SensorState.NOT_REPORTED and battery.values is None and (not battery.supported) and (not battery.available). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 252 | assert battery.reason | Assertion | Checks battery.reason. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 253 | assert {g.key for g in snap.groups() if g.state == SensorState.NOT_REPORTED} == NOT_REPORTED_BOTH \| {"odometry"} | Assertion | Checks {g.key for g in snap.groups() if g.state == SensorState.NOT_REPORTED} == NOT_REPORTED_BOTH \| {'odometry'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 255 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 256 | def test_booster_mock_battery_is_labelled_mock(mock_client): | Function definition | Binds test_booster_mock_battery_is_labelled_mock with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_mock_battery_is_labelled_mock |
| 257 | snap = SensorSnapshot.model_validate(mock_client.get("/api/robots/booster_t2/sensors").json()) | Assignment / annotation | Updates snap from SensorSnapshot.model_validate(mock_client.get('/api/robots/booster_t2/sensors').json()). | Evaluated in test_booster_mock_battery_is_labelled_mock; state changes may affect later calls. | snap |
| 258 | battery = snap.battery | Assignment / annotation | Updates battery from snap.battery. | Evaluated in test_booster_mock_battery_is_labelled_mock; state changes may affect later calls. | battery |
| 259 | assert battery.state == SensorState.LIVE and battery.origin == SensorOrigin.MOCK and battery.source == T.battery | Assertion | Checks battery.state == SensorState.LIVE and battery.origin == SensorOrigin.MOCK and (battery.source == T.battery). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 260 | assert 0 &lt; battery.values.percent &lt;= 100 and battery.values.voltage_v &gt; 0 and battery.values.charging is False | Assertion | Checks 0 &lt; battery.values.percent &lt;= 100 and battery.values.voltage_v &gt; 0 and (battery.values.charging is False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 261 | assert {g.key for g in snap.groups() if g.state == SensorState.NOT_REPORTED} == NOT_REPORTED_BOOSTER | Assertion | Checks {g.key for g in snap.groups() if g.state == SensorState.NOT_REPORTED} == NOT_REPORTED_BOOSTER. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 262 | # Mock mode relays no camera image and no sound: unavailable, with the reason (never simulated). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 263 | for key in ("cameras", "depth", "audio"): | Iteration | Binds key for members of ('cameras', 'depth', 'audio'). | Repeats the enclosed operations in test_booster_mock_battery_is_labelled_mock. | Loop body |
| 264 | g = getattr(snap, key) | Assignment / annotation | Updates g from getattr(snap, key). | Evaluated in test_booster_mock_battery_is_labelled_mock; state changes may affect later calls. | g |
| 265 | assert g.state == SensorState.UNAVAILABLE and g.values is None and "Mock mode" in g.reason, key | Assertion | Checks g.state == SensorState.UNAVAILABLE and g.values is None and ('Mock mode' in g.reason). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 266 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | # ---- Unitree --------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 271 | def test_unitree_normalization_from_the_state_reader(): | Function definition | Binds test_unitree_normalization_from_the_state_reader with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_normalization_from_the_state_reader |
| 272 | snap = loaded_unitree().sensor_snapshot() | Assignment / annotation | Updates snap from loaded_unitree().sensor_snapshot(). | Evaluated in test_unitree_normalization_from_the_state_reader; state changes may affect later calls. | snap |
| 273 | assert snap.robot_id == "unitree_r1" and snap.origin == SensorOrigin.ROBOT and snap.capability == "test_later" | Assertion | Checks snap.robot_id == 'unitree_r1' and snap.origin == SensorOrigin.ROBOT and (snap.capability == 'test_later'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 274 | joints = snap.joints.values | Assignment / annotation | Updates joints from snap.joints.values. | Evaluated in test_unitree_normalization_from_the_state_reader; state changes may affect later calls. | joints |
| 275 | assert snap.joints.state == SensorState.LIVE and snap.joints.source == "rt/lowstate" | Assertion | Checks snap.joints.state == SensorState.LIVE and snap.joints.source == 'rt/lowstate'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 276 | assert len(joints.joints) == 26 and joints.expected_count == 26 and joints.layout.startswith("R1") | Assertion | Checks len(joints.joints) == 26 and joints.expected_count == 26 and joints.layout.startswith('R1'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 277 | j = joints.joints[3] | Assignment / annotation | Updates j from joints.joints[3]. | Evaluated in test_unitree_normalization_from_the_state_reader; state changes may affect later calls. | j |
| 278 | assert (j.name, j.index, j.group) == ("R1Joint3", 3, None)  # R1 names; no Booster body groups | Assertion | Checks (j.name, j.index, j.group) == ('R1Joint3', 3, None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 279 | assert j.effort == 0.25 and j.temperature_c == 34.0  # tau_est; higher of temperature[2] | Assertion | Checks j.effort == 0.25 and j.temperature_c == 34.0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 280 | assert j.extensions["temperature_raw"] == [30, 34] and j.extensions["idl_index"] == 3 | Assertion | Checks j.extensions['temperature_raw'] == [30, 34] and j.extensions['idl_index'] == 3. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 281 | imu = snap.imu.values | Assignment / annotation | Updates imu from snap.imu.values. | Evaluated in test_unitree_normalization_from_the_state_reader; state changes may affect later calls. | imu |
| 282 | assert snap.imu.source == "rt/secondary_imu" | Assertion | Checks snap.imu.source == 'rt/secondary_imu'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 283 | assert (imu.quaternion.w, imu.quaternion.z) == (1.0, 0.0) and imu.orientation.yaw == 1.5 | Assertion | Checks (imu.quaternion.w, imu.quaternion.z) == (1.0, 0.0) and imu.orientation.yaw == 1.5. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 284 | assert imu.linear_acceleration.unit == "m/s²" and imu.angular_velocity.z == 0.03 | Assertion | Checks imu.linear_acceleration.unit == 'm/s²' and imu.angular_velocity.z == 0.03. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 285 | assert snap.temperatures.values.max_c == 34.0 | Assertion | Checks snap.temperatures.values.max_c == 34.0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 286 | assert snap.network.values.transport == "DDS" and snap.network.values.link == "CONNECTED" | Assertion | Checks snap.network.values.transport == 'DDS' and snap.network.values.link == 'CONNECTED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 287 | assert snap.odometry.state == SensorState.NOT_REPORTED  # the R1 runtime reads no odometry | Assertion | Checks snap.odometry.state == SensorState.NOT_REPORTED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 288 | assert snap.extensions == {"unitree_r1": {"hardware_tested": False, "state_reception": "test_later", "available_joint_count": 26}} | Assertion | Checks snap.extensions == {'unitree_r1': {'hardware_tested': False, 'state_reception': 'test_later', 'available_joint_count': 26}}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 289 | assert snap.robot_specific == [] | Assertion | Checks snap.robot_specific == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 291 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 292 | def test_unitree_stale_imu_with_fresh_joints(): | Function definition | Binds test_unitree_stale_imu_with_fresh_joints with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_stale_imu_with_fresh_joints |
| 293 | snap = loaded_unitree(streams={"lowstate": "OK", "secondary_imu": "STALE"}).sensor_snapshot() | Assignment / annotation | Updates snap from loaded_unitree(streams={'lowstate': 'OK', 'secondary_imu': 'STALE'}).sensor_snapshot(). | Evaluated in test_unitree_stale_imu_with_fresh_joints; state changes may affect later calls. | snap |
| 294 | assert snap.joints.state == SensorState.LIVE and not snap.joints.freshness.stale | Assertion | Checks snap.joints.state == SensorState.LIVE and (not snap.joints.freshness.stale). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 295 | assert snap.imu.state == SensorState.STALE and snap.imu.available and snap.imu.freshness.stale | Assertion | Checks snap.imu.state == SensorState.STALE and snap.imu.available and snap.imu.freshness.stale. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 296 | assert {s.key: s.rate_hz is None for s in snap.sources}["secondary_imu"] | Assertion | Checks {s.key: s.rate_hz is None for s in snap.sources}['secondary_imu']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 297 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 298 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 299 | def test_unitree_missing_joints_effort_and_waiting_streams(): | Function definition | Binds test_unitree_missing_joints_effort_and_waiting_streams with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_missing_joints_effort_and_waiting_streams |
| 300 | joints = [r1_joint(i, n, available=i &lt; 20, tau=None) for i, n in enumerate(R1_NAMES)] | Assignment / annotation | Updates joints from [r1_joint(i, n, available=i &lt; 20, tau=None) for i, n in enumerate(R1_NAMES)]. | Evaluated in test_unitree_missing_joints_effort_and_waiting_streams; state changes may affect later calls. | joints |
| 301 | snap = loaded_unitree(joints=joints).sensor_snapshot() | Assignment / annotation | Updates snap from loaded_unitree(joints=joints).sensor_snapshot(). | Evaluated in test_unitree_missing_joints_effort_and_waiting_streams; state changes may affect later calls. | snap |
| 302 | rows = snap.joints.values.joints | Assignment / annotation | Updates rows from snap.joints.values.joints. | Evaluated in test_unitree_missing_joints_effort_and_waiting_streams; state changes may affect later calls. | rows |
| 303 | assert all(j.effort is None for j in rows) | Assertion | Checks all((j.effort is None for j in rows)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 304 | assert not rows[25].reported and rows[25].position is None and rows[25].temperature_c is None | Assertion | Checks not rows[25].reported and rows[25].position is None and (rows[25].temperature_c is None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 305 | assert snap.extensions["unitree_r1"]["available_joint_count"] == 20 | Assertion | Checks snap.extensions['unitree_r1']['available_joint_count'] == 20. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 306 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 307 | waiting = loaded_unitree(streams={"lowstate": "WAITING", "secondary_imu": "WAITING"}, imu={"available": False}).sensor_snapshot() | Assignment / annotation | Updates waiting from loaded_unitree(streams={'lowstate': 'WAITING', 'secondary_imu': 'WAITING'}, imu={'available': False}).sensor_snapshot(). | Evaluated in test_unitree_missing_joints_effort_and_waiting_streams; state changes may affect later calls. | waiting |
| 308 | assert waiting.joints.state == SensorState.NO_DATA and waiting.imu.state == SensorState.NO_DATA | Assertion | Checks waiting.joints.state == SensorState.NO_DATA and waiting.imu.state == SensorState.NO_DATA. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 309 | assert waiting.joints.values is None and waiting.imu.values is None | Assertion | Checks waiting.joints.values is None and waiting.imu.values is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 310 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 311 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 312 | def test_unitree_decoder_error_and_reader_failure_are_errors(): | Function definition | Binds test_unitree_decoder_error_and_reader_failure_are_errors with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_decoder_error_and_reader_failure_are_errors |
| 313 | snap = loaded_unitree(decoder={"decoder_ok": False, "decoder_error": "TypeError: bad"}).sensor_snapshot() | Assignment / annotation | Updates snap from loaded_unitree(decoder={'decoder_ok': False, 'decoder_error': 'TypeError: bad'}).sensor_snapshot(). | Evaluated in test_unitree_decoder_error_and_reader_failure_are_errors; state changes may affect later calls. | snap |
| 314 | assert snap.joints.state == SensorState.ERROR and "bad" in snap.joints.reason and snap.joints.values is None | Assertion | Checks snap.joints.state == SensorState.ERROR and 'bad' in snap.joints.reason and (snap.joints.values is None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 315 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 316 | adapter = loaded_unitree() | Assignment / annotation | Updates adapter from loaded_unitree(). | Evaluated in test_unitree_decoder_error_and_reader_failure_are_errors; state changes may affect later calls. | adapter |
| 317 | adapter._runtime.get_joint_states = lambda: (_ for _ in ()).throw(RuntimeError("reader down")) | Assignment / annotation | Updates adapter._runtime.get_joint_states from lambda: (_ for _ in ()).throw(RuntimeError('reader down')). | Evaluated in test_unitree_decoder_error_and_reader_failure_are_errors; state changes may affect later calls. | adapter._runtime.get_joint_states |
| 318 | snap = adapter.sensor_snapshot() | Assignment / annotation | Updates snap from adapter.sensor_snapshot(). | Evaluated in test_unitree_decoder_error_and_reader_failure_are_errors; state changes may affect later calls. | snap |
| 319 | assert snap.joints.state == SensorState.ERROR and "reader down" in snap.joints.reason | Assertion | Checks snap.joints.state == SensorState.ERROR and 'reader down' in snap.joints.reason. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 320 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 321 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 322 | def test_unitree_without_runtime_is_unavailable_and_builds_nothing(): | Function definition | Binds test_unitree_without_runtime_is_unavailable_and_builds_nothing with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_without_runtime_is_unavailable_and_builds_nothing |
| 323 | factory = SpyFactory() | Assignment / annotation | Updates factory from SpyFactory(). | Evaluated in test_unitree_without_runtime_is_unavailable_and_builds_nothing; state changes may affect later calls. | factory |
| 324 | adapter = UnitreeR1Adapter(runtime_factory=factory) | Assignment / annotation | Updates adapter from UnitreeR1Adapter(runtime_factory=factory). | Evaluated in test_unitree_without_runtime_is_unavailable_and_builds_nothing; state changes may affect later calls. | adapter |
| 325 | snap = adapter.sensor_snapshot() | Assignment / annotation | Updates snap from adapter.sensor_snapshot(). | Evaluated in test_unitree_without_runtime_is_unavailable_and_builds_nothing; state changes may affect later calls. | snap |
| 326 | assert factory.calls == 0 and not adapter.runtime_loaded | Assertion | Checks factory.calls == 0 and (not adapter.runtime_loaded). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 327 | for key in ("joints", "imu", "temperatures", "network"): | Iteration | Binds key for members of ('joints', 'imu', 'temperatures', 'network'). | Repeats the enclosed operations in test_unitree_without_runtime_is_unavailable_and_builds_nothing. | Loop body |
| 328 | g = getattr(snap, key) | Assignment / annotation | Updates g from getattr(snap, key). | Evaluated in test_unitree_without_runtime_is_unavailable_and_builds_nothing; state changes may affect later calls. | g |
| 329 | assert g.state == SensorState.UNAVAILABLE and g.supported and g.values is None and "not loaded" in g.reason | Assertion | Checks g.state == SensorState.UNAVAILABLE and g.supported and (g.values is None) and ('not loaded' in g.reason). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 330 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 331 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 332 | def test_unitree_loaded_but_reader_not_started_is_unavailable(): | Function definition | Binds test_unitree_loaded_but_reader_not_started_is_unavailable with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_loaded_but_reader_not_started_is_unavailable |
| 333 | config = UnitreeR1RuntimeConfig(network_interface=TEST_INTERFACE, initialize_dds=True) | Assignment / annotation | Updates config from UnitreeR1RuntimeConfig(network_interface=TEST_INTERFACE, initialize_dds=True). | Evaluated in test_unitree_loaded_but_reader_not_started_is_unavailable; state changes may affect later calls. | config |
| 334 | adapter = UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=config, robot_class_loader=lambda c: r1_robot_class())) | Assignment / annotation | Updates adapter from UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=config, robot_class_loader=lambda c: r1_robot_class())). | Evaluated in test_unitree_loaded_but_reader_not_started_is_unavailable; state changes may affect later calls. | adapter |
| 335 | adapter.get_runtime() | Function or method call | Applies adapter.get_runtime to the configured arguments. | Runs when test_unitree_loaded_but_reader_not_started_is_unavailable reaches the expression. | adapter.get_runtime |
| 336 | snap = adapter.sensor_snapshot() | Assignment / annotation | Updates snap from adapter.sensor_snapshot(). | Evaluated in test_unitree_loaded_but_reader_not_started_is_unavailable; state changes may affect later calls. | snap |
| 337 | assert snap.joints.state == SensorState.UNAVAILABLE and "not started" in snap.joints.reason | Assertion | Checks snap.joints.state == SensorState.UNAVAILABLE and 'not started' in snap.joints.reason. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 338 | assert adapter._runtime.reader_starts == 0 and adapter._runtime.reads == 0  # nothing started, nothing read | Assertion | Checks adapter._runtime.reader_starts == 0 and adapter._runtime.reads == 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 339 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 340 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 341 | def test_unitree_sensor_route_never_builds_a_runtime(): | Function definition | Binds test_unitree_sensor_route_never_builds_a_runtime with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_sensor_route_never_builds_a_runtime |
| 342 | factory = SpyFactory() | Assignment / annotation | Updates factory from SpyFactory(). | Evaluated in test_unitree_sensor_route_never_builds_a_runtime; state changes may affect later calls. | factory |
| 343 | registry = RobotRegistry([BoosterT2Adapter(), UnitreeR1Adapter(runtime_factory=factory)]) | Assignment / annotation | Updates registry from RobotRegistry([BoosterT2Adapter(), UnitreeR1Adapter(runtime_factory=factory)]). | Evaluated in test_unitree_sensor_route_never_builds_a_runtime; state changes may affect later calls. | registry |
| 344 | with client_for(FakeRosFeed(), registry) as c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 345 | for robot in ("unitree_r1", "active"): | Iteration | Binds robot for members of ('unitree_r1', 'active'). | Repeats the enclosed operations in test_unitree_sensor_route_never_builds_a_runtime. | Loop body |
| 346 | assert c.get(f"/api/robots/{robot}/sensors").status_code == 200 | Assertion | Checks c.get(f'/api/robots/{robot}/sensors').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 347 | assert c.post("/api/robots/active/unitree_r1").status_code == 200 | Assertion | Checks c.post('/api/robots/active/unitree_r1').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 348 | body = c.get("/api/robots/active/sensors").json() | Assignment / annotation | Updates body from c.get('/api/robots/active/sensors').json(). | Evaluated in test_unitree_sensor_route_never_builds_a_runtime; state changes may affect later calls. | body |
| 349 | assert body["robot_id"] == "unitree_r1" and factory.calls == 0 | Assertion | Checks body['robot_id'] == 'unitree_r1' and factory.calls == 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 350 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 351 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 352 | @pytest.mark.skipif(not (UNITREE_SRC / "unitree_r1" / "state_reader.py").is_file(), reason="Unitree R1 project not found") | Function or method call | Applies pytest.mark.skipif to not (UNITREE_SRC / 'unitree_r1' / 'state_reader.py').is_file(). | Runs when module / file scope reaches the expression. | pytest.mark.skipif |
| 353 | def test_unitree_mapping_against_the_real_state_reader(): | Function definition | Binds test_unitree_mapping_against_the_real_state_reader with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_mapping_against_the_real_state_reader |
| 354 | """The real R1StateReader (no DDS: initialize_dds False, never started) fed with decoded messages.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 355 | script = textwrap.dedent( | Assignment / annotation | Updates script from textwrap.dedent(f'\\n import json, sys\\n from types import SimpleNamespace as NS\\n sys.path.insert(0, {str(Path(__file__).resolve().parents[1])!r})\\n sys.path.i…. | Evaluated in test_unitree_mapping_against_the_real_state_reader; state changes may affect later calls. | script |
| 356 | f""" | Statement / continuation | Contributes f""" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 357 | import json, sys | Statement / continuation | Contributes import json, sys to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 358 | from types import SimpleNamespace as NS | Statement / continuation | Contributes from types import SimpleNamespace as NS to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 359 | sys.path.insert(0, {str(Path(__file__).resolve().parents[1])!r}) | Function or method call | Applies str to Path(__file__).resolve().parents[1]. | Runs when test_unitree_mapping_against_the_real_state_reader reaches the expression. | str |
| 360 | sys.path.insert(0, {str(UNITREE_SRC)!r}) | Function or method call | Applies str to UNITREE_SRC. | Runs when test_unitree_mapping_against_the_real_state_reader reaches the expression. | str |
| 361 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 362 | import unitree_r1.state_reader as sr | Statement / continuation | Contributes import unitree_r1.state_reader as sr to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 363 | except ImportError as exc: | Statement / continuation | Contributes except ImportError as exc: to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 364 | print(json.dumps({{"skip": str(exc)}})); raise SystemExit(0) | Statement / continuation | Contributes print(json.dumps({{"skip": str(exc)}})); raise SystemExit(0) to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 365 | def no_dds(*a, **k): | Statement / continuation | Contributes def no_dds(*a, **k): to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 366 | raise AssertionError("DDS must not be initialized") | Statement / continuation | Contributes raise AssertionError("DDS must not be initialized") to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 367 | sr.ChannelFactoryInitialize = no_dds | Statement / continuation | Contributes sr.ChannelFactoryInitialize = no_dds to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 368 | reader = sr.R1StateReader("lo", initialize_dds=False) | Statement / continuation | Contributes reader = sr.R1StateReader("lo", initialize_dds=False) to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 369 | motor = lambda i: NS(mode=1, q=0.01 * i, dq=0.0, tau_est=0.5, temperature=[31, 36]) | Statement / continuation | Contributes motor = lambda i: NS(mode=1, q=0.01 * i, dq=0.0, tau_est=0.5, temperature=[31, 36]) to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 370 | reader._lowstate_handler(NS(motor_state=[motor(i) for i in range(35)])) | Statement / continuation | Contributes reader._lowstate_handler(NS(motor_state=[motor(i) for i in range(35)])) to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 371 | reader._imu_handler(NS(quaternion=[1.0, 0.0, 0.0, 0.0], gyroscope=[0.0, 0.0, 0.1], accelerometer=[0.0, 0.0, 9.8], rpy=[0.0, 0.1, 0.2])) | Statement / continuation | Contributes reader._imu_handler(NS(quaternion=[1.0, 0.0, 0.0, 0.0], gyroscope=[0.0, 0.0, 0.1], accelerometer=[0.0, 0.0, 9.8], rpy=[0.0, 0.1, 0.2])) to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 372 | class Runtime: | Statement / continuation | Contributes class Runtime: to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 373 | state_started = True | Statement / continuation | Contributes state_started = True to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 374 | get_stream_health = staticmethod(reader.get_stream_health) | Statement / continuation | Contributes get_stream_health = staticmethod(reader.get_stream_health) to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 375 | get_joint_states = staticmethod(reader.get_joint_states) | Statement / continuation | Contributes get_joint_states = staticmethod(reader.get_joint_states) to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 376 | get_imu_state = staticmethod(reader.get_imu_state) | Statement / continuation | Contributes get_imu_state = staticmethod(reader.get_imu_state) to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 377 | get_diagnostics = staticmethod(reader.get_diagnostics) | Statement / continuation | Contributes get_diagnostics = staticmethod(reader.get_diagnostics) to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 378 | from app.robots.unitree_r1.sensors import unitree_sensor_snapshot | Statement / continuation | Contributes from app.robots.unitree_r1.sensors import unitree_sensor_snapshot to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 379 | snap = unitree_sensor_snapshot(Runtime(), "test_later") | Statement / continuation | Contributes snap = unitree_sensor_snapshot(Runtime(), "test_later") to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 380 | print(json.dumps({{"snap": snap.model_dump(mode="json"), "subscribed": reader.lowstate_subscriber is not None, | Statement / continuation | Contributes print(json.dumps({{"snap": snap.model_dump(mode="json"), "subscribed": reader.lowstate_subscriber is not None, to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 381 | "expected": len(sr.JOINT_MAPPING)}})) | Statement / continuation | Contributes "expected": len(sr.JOINT_MAPPING)}})) to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 382 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_mapping_against_the_real_state_reader; effects depend on adjacent lines. | Enclosing construct |
| 383 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 384 | out = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True, timeout=120) | API call | Invokes subprocess.run with the resolved arguments. | [sys.executable, '-c', script], capture_output=True, text=True, timeout=120. Runs in test_unitree_mapping_against_the_real_state_reader. | subprocess.run |
| 385 | assert out.returncode == 0, out.stderr[-2000:] | Assertion | Checks out.returncode == 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 386 | result = json.loads(out.stdout.strip().splitlines()[-1]) | Assignment / annotation | Updates result from json.loads(out.stdout.strip().splitlines()[-1]). | Evaluated in test_unitree_mapping_against_the_real_state_reader; state changes may affect later calls. | result |
| 387 | if "skip" in result: | Conditional | Checks 'skip' in result. | Only the matching branch executes in test_unitree_mapping_against_the_real_state_reader. | Branch body |
| 388 | pytest.skip(f"Unitree SDK not importable: {result['skip']}") | Function or method call | Applies pytest.skip to f'Unitree SDK not importable: {result['skip']}'. | Runs when test_unitree_mapping_against_the_real_state_reader reaches the expression. | pytest.skip |
| 389 | snap = SensorSnapshot.model_validate(result["snap"]) | Assignment / annotation | Updates snap from SensorSnapshot.model_validate(result['snap']). | Evaluated in test_unitree_mapping_against_the_real_state_reader; state changes may affect later calls. | snap |
| 390 | assert not result["subscribed"]  # never started | Assertion | Checks not result['subscribed']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 391 | assert snap.joints.state == SensorState.LIVE and len(snap.joints.values.joints) == result["expected"] | Assertion | Checks snap.joints.state == SensorState.LIVE and len(snap.joints.values.joints) == result['expected']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 392 | assert snap.joints.values.expected_count == result["expected"] | Assertion | Checks snap.joints.values.expected_count == result['expected']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 393 | assert snap.joints.values.joints[0].temperature_c == 36.0 and snap.joints.values.joints[0].effort == 0.5 | Assertion | Checks snap.joints.values.joints[0].temperature_c == 36.0 and snap.joints.values.joints[0].effort == 0.5. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 394 | assert snap.imu.state == SensorState.LIVE and snap.imu.values.orientation.yaw == pytest.approx(0.2) | Assertion | Checks snap.imu.state == SensorState.LIVE and snap.imu.values.orientation.yaw == pytest.approx(0.2). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 395 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 396 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 397 | def test_unitree_sensor_metadata_imports_no_sdk_and_starts_no_dds(): | Function definition | Binds test_unitree_sensor_metadata_imports_no_sdk_and_starts_no_dds with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_sensor_metadata_imports_no_sdk_and_starts_no_dds |
| 398 | """A fresh process: the sensor route for Unitree imports neither the R1 runtime nor its SDK.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 399 | script = textwrap.dedent( | Assignment / annotation | Updates script from textwrap.dedent(f'\\n import json, sys\\n sys.path.insert(0, {str(Path(__file__).resolve().parents[1])!r})\\n from fastapi.testclient import TestClient\\n from app…. | Evaluated in test_unitree_sensor_metadata_imports_no_sdk_and_starts_no_dds; state changes may affect later calls. | script |
| 400 | f""" | Statement / continuation | Contributes f""" to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_sensor_metadata_imports_no_sdk_and_starts_no_dds; effects depend on adjacent lines. | Enclosing construct |
| 401 | import json, sys | Statement / continuation | Contributes import json, sys to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_sensor_metadata_imports_no_sdk_and_starts_no_dds; effects depend on adjacent lines. | Enclosing construct |
| 402 | sys.path.insert(0, {str(Path(__file__).resolve().parents[1])!r}) | Function or method call | Applies str to Path(__file__).resolve().parents[1]. | Runs when test_unitree_sensor_metadata_imports_no_sdk_and_starts_no_dds reaches the expression. | str |
| 403 | from fastapi.testclient import TestClient | Statement / continuation | Contributes from fastapi.testclient import TestClient to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_sensor_metadata_imports_no_sdk_and_starts_no_dds; effects depend on adjacent lines. | Enclosing construct |
| 404 | from app.config.settings import Settings | Statement / continuation | Contributes from app.config.settings import Settings to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_sensor_metadata_imports_no_sdk_and_starts_no_dds; effects depend on adjacent lines. | Enclosing construct |
| 405 | from app.main import create_app | Statement / continuation | Contributes from app.main import create_app to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_sensor_metadata_imports_no_sdk_and_starts_no_dds; effects depend on adjacent lines. | Enclosing construct |
| 406 | app = create_app(Settings(mock_mode=True), run_background=False) | Statement / continuation | Contributes app = create_app(Settings(mock_mode=True), run_background=False) to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_sensor_metadata_imports_no_sdk_and_starts_no_dds; effects depend on adjacent lines. | Enclosing construct |
| 407 | with TestClient(app, base_url="http://127.0.0.1:8000", client=("127.0.0.1", 50000)) as c: | Statement / continuation | Contributes with TestClient(app, base_url="http://127.0.0.1:8000", client=("127.0.0.1", 50000)) as c: to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_sensor_metadata_imports_no_sdk_and_starts_no_dds; effects depend on adjacent lines. | Enclosing construct |
| 408 | body = c.get("/api/robots/unitree_r1/sensors").json() | Statement / continuation | Contributes body = c.get("/api/robots/unitree_r1/sensors").json() to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_sensor_metadata_imports_no_sdk_and_starts_no_dds; effects depend on adjacent lines. | Enclosing construct |
| 409 | loaded = sorted(m for m in sys.modules if m.startswith(("unitree_sdk2py", "unitree_r1", "cyclonedds"))) | Statement / continuation | Contributes loaded = sorted(m for m in sys.modules if m.startswith(("unitree_sdk2py", "unitree_r1", "cyclonedds"))) to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_sensor_metadata_imports_no_sdk_and_starts_no_dds; effects depend on adjacent lines. | Enclosing construct |
| 410 | print(json.dumps({{"state": body["joints"]["state"], "loaded": loaded}})) | Statement / continuation | Contributes print(json.dumps({{"state": body["joints"]["state"], "loaded": loaded}})) to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_sensor_metadata_imports_no_sdk_and_starts_no_dds; effects depend on adjacent lines. | Enclosing construct |
| 411 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_sensor_metadata_imports_no_sdk_and_starts_no_dds; effects depend on adjacent lines. | Enclosing construct |
| 412 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 413 | out = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True, timeout=120) | API call | Invokes subprocess.run with the resolved arguments. | [sys.executable, '-c', script], capture_output=True, text=True, timeout=120. Runs in test_unitree_sensor_metadata_imports_no_sdk_and_starts_no_dds. | subprocess.run |
| 414 | assert out.returncode == 0, out.stderr[-2000:] | Assertion | Checks out.returncode == 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 415 | result = json.loads(out.stdout.strip().splitlines()[-1]) | Assignment / annotation | Updates result from json.loads(out.stdout.strip().splitlines()[-1]). | Evaluated in test_unitree_sensor_metadata_imports_no_sdk_and_starts_no_dds; state changes may affect later calls. | result |
| 416 | assert result == {"state": "UNAVAILABLE", "loaded": []} | Assertion | Checks result == {'state': 'UNAVAILABLE', 'loaded': []}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 417 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 418 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 419 | # ---- isolation --------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 420 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 421 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 422 | def test_active_unitree_shows_no_booster_data(): | Function definition | Binds test_active_unitree_shows_no_booster_data with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_active_unitree_shows_no_booster_data |
| 423 | feed = FakeRosFeed().robot_live() | Assignment / annotation | Updates feed from FakeRosFeed().robot_live(). | Evaluated in test_active_unitree_shows_no_booster_data; state changes may affect later calls. | feed |
| 424 | with client_for(feed, FixedActiveRegistry("unitree_r1")) as c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 425 | booster = c.get("/api/robots/booster_t2/sensors").json() | Assignment / annotation | Updates booster from c.get('/api/robots/booster_t2/sensors').json(). | Evaluated in test_active_unitree_shows_no_booster_data; state changes may affect later calls. | booster |
| 426 | active = c.get("/api/robots/active/sensors").json() | Assignment / annotation | Updates active from c.get('/api/robots/active/sensors').json(). | Evaluated in test_active_unitree_shows_no_booster_data; state changes may affect later calls. | active |
| 427 | assert booster["joints"]["state"] == "LIVE" | Assertion | Checks booster['joints']['state'] == 'LIVE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 428 | assert active["robot_id"] == "unitree_r1" and active["joints"]["values"] is None | Assertion | Checks active['robot_id'] == 'unitree_r1' and active['joints']['values'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 429 | assert "booster_t2" not in active["extensions"] and "/low_state" not in json.dumps(active) | Assertion | Checks 'booster_t2' not in active['extensions'] and '/low_state' not in json.dumps(active). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 430 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 431 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 432 | def test_a_robot_read_never_touches_the_other_adapter(): | Function definition | Binds test_a_robot_read_never_touches_the_other_adapter with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_robot_read_never_touches_the_other_adapter |
| 433 | class Untouchable(UnitreeR1Adapter): | Class definition | Binds Untouchable with bases UnitreeR1Adapter. | Class body is evaluated when the definition is reached. | Untouchable |
| 434 | def sensor_snapshot(self): | Function definition | Binds sensor_snapshot with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | sensor_snapshot |
| 435 | raise AssertionError("Unitree sensors read for a Booster request") | Exception | Raises AssertionError('Unitree sensors read for a Booster request'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 436 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 437 | with client_for(FakeRosFeed().robot_live(), RobotRegistry([BoosterT2Adapter(), Untouchable()])) as c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 438 | assert c.get("/api/robots/booster_t2/sensors").json()["robot_id"] == "booster_t2" | Assertion | Checks c.get('/api/robots/booster_t2/sensors').json()['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 439 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 440 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 441 | def test_a_snapshot_naming_another_robot_is_refused(): | Function definition | Binds test_a_snapshot_naming_another_robot_is_refused with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_snapshot_naming_another_robot_is_refused |
| 442 | class Leaky(UnitreeR1Adapter): | Class definition | Binds Leaky with bases UnitreeR1Adapter. | Class body is evaluated when the definition is reached. | Leaky |
| 443 | def sensor_snapshot(self): | Function definition | Binds sensor_snapshot with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | sensor_snapshot |
| 444 | return placeholder_snapshot("booster_t2", "supported", "leak") | Return | Exits with placeholder_snapshot('booster_t2', 'supported', 'leak'). | Control and any result return to the caller. | Caller |
| 445 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 446 | with client_for(FakeRosFeed(), RobotRegistry([BoosterT2Adapter(), Leaky()])) as c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 447 | r = c.get("/api/robots/unitree_r1/sensors") | Assignment / annotation | Updates r from c.get('/api/robots/unitree_r1/sensors'). | Evaluated in test_a_snapshot_naming_another_robot_is_refused; state changes may affect later calls. | r |
| 448 | assert r.status_code == 503 and r.json()["detail"]["code"] == "CAPABILITY_UNAVAILABLE" | Assertion | Checks r.status_code == 503 and r.json()['detail']['code'] == 'CAPABILITY_UNAVAILABLE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 449 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 450 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 451 | def test_unknown_robot_and_unsupported_sensors(): | Function definition | Binds test_unknown_robot_and_unsupported_sensors with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unknown_robot_and_unsupported_sensors |
| 452 | with client_for(FakeRosFeed(), RobotRegistry([BoosterT2Adapter(), robot_variant("unitree_r1", capabilities={"sensors": False})])) as c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 453 | assert c.get("/api/robots/nao/sensors").json()["detail"]["code"] == "ROBOT_NOT_FOUND" | Assertion | Checks c.get('/api/robots/nao/sensors').json()['detail']['code'] == 'ROBOT_NOT_FOUND'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 454 | body = c.get("/api/robots/unitree_r1/sensors").json() | Assignment / annotation | Updates body from c.get('/api/robots/unitree_r1/sensors').json(). | Evaluated in test_unknown_robot_and_unsupported_sensors; state changes may affect later calls. | body |
| 455 | assert body["capability"] == "unsupported" and {body[k]["state"] for k in GROUPS} == {"UNSUPPORTED"} | Assertion | Checks body['capability'] == 'unsupported' and {body[k]['state'] for k in GROUPS} == {'UNSUPPORTED'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 456 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 457 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 458 | # ---- architecture -------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 459 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 460 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 461 | COMMON_SENSOR_MODULES = ("models/sensors.py", "robots/sensors.py", "services/sensor_service.py", "robots/base.py") | Assignment / annotation | Updates COMMON_SENSOR_MODULES from ('models/sensors.py', 'robots/sensors.py', 'services/sensor_service.py', 'robots/base.py'). | Evaluated in module / file scope; state changes may affect later calls. | COMMON_SENSOR_MODULES |
| 462 | ROBOT_SPECIFIC = ("app.robots.booster_t2", "app.robots.unitree_r1", "rclpy", "unitree_sdk2py", "unitree_r1", "booster_interface", "cyclonedds") | Assignment / annotation | Updates ROBOT_SPECIFIC from ('app.robots.booster_t2', 'app.robots.unitree_r1', 'rclpy', 'unitree_sdk2py', 'unitree_r1', 'booster_interface', 'cyclonedds'). | Evaluated in module / file scope; state changes may affect later calls. | ROBOT_SPECIFIC |
| 463 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 464 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 465 | def imported(path: Path) -&gt; set[str]: | Function definition | Binds imported with arguments path: Path . | Defines the callable during module or class initialization; body runs on invocation. | imported |
| 466 | names: set[str] = set() | Assignment / annotation | Updates names from set(). | Evaluated in imported; state changes may affect later calls. | names |
| 467 | for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))): | API call | Invokes path.read_text with the resolved arguments. | encoding='utf-8'. Runs in imported. | path.read_text |
| 468 | if isinstance(node, ast.Import): | Conditional | Checks isinstance(node, ast.Import). | Only the matching branch executes in imported. | Branch body |
| 469 | names.update(a.name for a in node.names) | Function or method call | Applies names.update to (a.name for a in node.names). | Runs when imported reaches the expression. | names.update |
| 470 | elif isinstance(node, ast.ImportFrom) and node.module: | Conditional | Checks isinstance(node, ast.ImportFrom) and node.module. | Only the matching branch executes in imported. | Branch body |
| 471 | names.add(node.module) | Function or method call | Applies names.add to node.module. | Runs when imported reaches the expression. | names.add |
| 472 | return names | Return | Exits with names. | Control and any result return to the caller. | Caller |
| 473 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 474 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 475 | @pytest.mark.parametrize("module", COMMON_SENSOR_MODULES) | Function or method call | Applies pytest.mark.parametrize to 'module', COMMON_SENSOR_MODULES. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 476 | def test_common_sensor_code_imports_nothing_robot_specific(module): | Function definition | Binds test_common_sensor_code_imports_nothing_robot_specific with arguments module . | Defines the callable during module or class initialization; body runs on invocation. | test_common_sensor_code_imports_nothing_robot_specific |
| 477 | bad = {n for n in imported(APP / module) if n.startswith(ROBOT_SPECIFIC)} | Assignment / annotation | Updates bad from {n for n in imported(APP / module) if n.startswith(ROBOT_SPECIFIC)}. | Evaluated in test_common_sensor_code_imports_nothing_robot_specific; state changes may affect later calls. | bad |
| 478 | assert not bad, f"{module} imports {bad}" | Assertion | Checks not bad. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 479 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 480 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 481 | def test_unitree_sensor_mapping_never_builds_or_starts_a_runtime(): | Function definition | Binds test_unitree_sensor_mapping_never_builds_or_starts_a_runtime with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_sensor_mapping_never_builds_or_starts_a_runtime |
| 482 | tree = ast.parse((APP / "robots/unitree_r1/sensors.py").read_text(encoding="utf-8")) | API call | Invokes (APP / 'robots/unitree_r1/sensors.py').read_text with the resolved arguments. | encoding='utf-8'. Runs in test_unitree_sensor_mapping_never_builds_or_starts_a_runtime. | (APP / 'robots/unitree_r1/sensors.py').read_text |
| 483 | called = {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)} | Assignment / annotation | Updates called from {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}. | Evaluated in test_unitree_sensor_mapping_never_builds_or_starts_a_runtime; state changes may affect later calls. | called |
| 484 | assert not called & {"get_runtime", "start_state_reader", "load_runtime", "start", "initialize_commands", "arm", "execute"} | Assertion | Checks not called & {'get_runtime', 'start_state_reader', 'load_runtime', 'start', 'initialize_commands', 'arm', 'execute'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 485 | assert not {n for n in imported(APP / "robots/unitree_r1/sensors.py") if n.startswith(("unitree_sdk2py", "unitree_r1."))} | Assertion | Checks not {n for n in imported(APP / 'robots/unitree_r1/sensors.py') if n.startswith(('unitree_sdk2py', 'unitree_r1.'))}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 486 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 487 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 488 | @pytest.mark.parametrize("module", ["robots/booster_t2/sensors.py", "robots/unitree_r1/sensors.py"]) | Function or method call | Applies pytest.mark.parametrize to 'module', ['robots/booster_t2/sensors.py', 'robots/unitree_r1/sensors.py']. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 489 | def test_robot_sensor_mappings_keep_no_timer_of_their_own(module): | Function definition | Binds test_robot_sensor_mappings_keep_no_timer_of_their_own with arguments module . | Defines the callable during module or class initialization; body runs on invocation. | test_robot_sensor_mappings_keep_no_timer_of_their_own |
| 490 | assert "time" not in imported(APP / module)  # freshness comes from the Stage 11 sources | Assertion | Checks 'time' not in imported(APP / module). | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-35c243341a7fc0"></a>

#### 10.433 Booster_T2/dashboard/backend/tests/test_sensors_complete.py

- Package and format — · python · test/development. 152 lines.
- Role Sensors tab completion (2026-10-07): battery bridged from the SDK, cameras / depth / microphone from the.
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/audio.py](part_036.md#f-5b049c67ca26c3), [Booster_T2/dashboard/backend/app/models/cameras.py](part_036.md#f-a7e417b2c9e6ca), [Booster_T2/dashboard/backend/app/models/sensors.py](part_037.md#f-e08d624cba2869), [Booster_T2/dashboard/backend/app/robots/booster_t2/audio.py](part_037.md#f-2c0b4738934fe0), [Booster_T2/dashboard/backend/app/robots/booster_t2/cameras.py](part_038.md#f-abac149eb6bc3d), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/robot_msg_convert.py](part_039.md#f-bf56eb6f27e318), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde), [Booster_T2/dashboard/backend/app/robots/unitree_r1/sensors.py](part_040.md#f-4a2ee28d983b28), [Booster_T2/dashboard/backend/app/services/host_stats.py](part_041.md#f-5f28f4e9287103), [Booster_T2/dashboard/backend/app/services/sensor_service.py](part_043.md#f-f7dfd55466d734), [Booster_T2/dashboard/backend/tests/test_robot_state.py](part_048.md#f-a81d82669c311d), [Booster_T2/dashboard/backend/tests/test_sensors.py](#f-d3c53d9f188575).
- Referenced by No incoming static filename match.
- Definitions battery_msg L23, test_battery_message_conversion_keeps_unknowns_unknown L27, test_battery_reaches_the_sensors_with_its_own_freshness L34, test_a_slow_battery_turns_stale_not_zero L44, test_no_battery_message_says_which_node_brings_it L51, test_battery_topic_is_listed_with_the_other_robot_topics L57, stream L66, cams L72, test_camera_and_depth_groups_come_from_the_relayed_streams L76, test_cameras_partly_live_say_so_and_waiting_streams_are_no_data L85, test_cameras_unavailable_carry_the_reason_and_known_hardware L93, test_microphone_group_follows_the_audio_stream L106, fake_proc L120, test_host_load_from_proc L128, test_compute_is_the_dashboard_computer_only_when_the_robot_reports_none L138, test_unreadable_proc_is_an_error_not_zero L149.

**Original source with line numbers**

```python
    1  """Sensors tab completion (2026-10-07): battery bridged from the SDK, cameras / depth / microphone from the
    2  streams the dashboard relays, and the dashboard computer's own load as Compute."""
    3  
    4  from __future__ import annotations
    5  
    6  from types import SimpleNamespace
    7  
    8  import pytest
    9  
   10  from app.models.audio import AudioStatus, AudioStreamState
   11  from app.models.cameras import CameraList, CameraStream, CameraStreamState
   12  from app.models.sensors import SensorOrigin, SensorState
   13  from app.robots.booster_t2.ros import robot_msg_convert as conv
   14  from app.robots.sensors import audio_group, camera_groups
   15  from app.services.host_stats import HostStats
   16  from app.services.sensor_service import SensorService
   17  from tests.test_robot_state import T, full_cache, put, tr
   18  from tests.test_sensors import booster_snapshot
   19  
   20  # ---- battery -----------------------------------------------------------------------------------
   21  
   22  
   23  def battery_msg(percentage=0.82, voltage=48.6, current=-5.5, temperature=float("nan"), status=2):
   24      return SimpleNamespace(percentage=percentage, voltage=voltage, current=current, temperature=temperature, power_supply_status=status)
   25  
   26  
   27  def test_battery_message_conversion_keeps_unknowns_unknown():
   28      assert conv.battery_to_dict(battery_msg()) == {"percent": 82.0, "voltage": 48.6, "current": -5.5, "temperature": None, "charging": False}
   29      unknown = conv.battery_to_dict(battery_msg(percentage=float("nan"), status=0))
   30      assert unknown["percent"] is None and unknown["charging"] is None  # never inferred from the current
   31      assert conv.battery_to_dict(battery_msg(status=1))["charging"] is True
   32  
   33  
   34  def test_battery_reaches_the_sensors_with_its_own_freshness():
   35      cache = full_cache()
   36      put(cache, T.battery, conv.battery_to_dict(battery_msg()))
   37      battery = booster_snapshot(cache).battery
   38      assert battery.state == SensorState.LIVE and battery.origin == SensorOrigin.ROBOT and battery.source == "/booster_t2/battery_state"
   39      v = battery.values
   40      assert (v.percent, v.voltage_v, v.current_a, v.temperature_c, v.charging) == (82.0, 48.6, -5.5, None, False)
   41      assert battery.freshness.stale_after_ms == 5000
   42  
   43  
   44  def test_a_slow_battery_turns_stale_not_zero():
   45      cache = full_cache()
   46      put(cache, T.battery, conv.battery_to_dict(battery_msg()), age_s=6.0)
   47      battery = booster_snapshot(cache).battery
   48      assert battery.state == SensorState.STALE and battery.values.percent == 82.0 and "stale after 5000 ms" in battery.reason
   49  
   50  
   51  def test_no_battery_message_says_which_node_brings_it():
   52      battery = booster_snapshot(full_cache()).battery
   53      assert battery.state == SensorState.NO_DATA and battery.values is None and battery.supported
   54      assert "booster_t2_actions_node" in battery.reason
   55  
   56  
   57  def test_battery_topic_is_listed_with_the_other_robot_topics():
   58      state = tr(full_cache())
   59      assert [t.key for t in state.topics] == ["low_state", "robot_states", "odometer", "fall_down", "battery"]
   60      assert state.battery is None
   61  
   62  
   63  # ---- cameras / depth / microphone ------------------------------------------------------------
   64  
   65  
   66  def stream(key, kind, state=CameraStreamState.LIVE, age=40):
   67      return CameraStream(key=key, label=f"{key} label", kind=kind, topic=f"/camera/{key}", position="head", state=state, detail=f"{key} detail",
   68                          fps=15.0 if state == CameraStreamState.LIVE else 0.0, age_ms=age, width=640, height=480, encoding="rgb8",
   69                          frame_url=f"/f/{key}")
   70  
   71  
   72  def cams(*streams, available=True, detail="2 of 2 camera streams live"):
   73      return CameraList(robot_id="booster_t2", available=available, detail=detail, cameras=list(streams))
   74  
   75  
   76  def test_camera_and_depth_groups_come_from_the_relayed_streams():
   77      g = camera_groups(cams(stream("head_color", "color"), stream("waist_depth", "depth", age=120)), SensorOrigin.ROBOT, hardware=["Head cam"])
   78      cameras, depth = g["cameras"], g["depth"]
   79      assert cameras.state == SensorState.LIVE and cameras.source == "/camera/head_color" and cameras.devices == ["head_color label"]
   80      device = cameras.values.devices[0]
   81      assert (device["width"], device["height"], device["fps"], device["state"]) == (640, 480, 15.0, "LIVE")
   82      assert depth.state == SensorState.LIVE and depth.freshness.age_ms == 120
   83  
   84  
   85  def test_cameras_partly_live_say_so_and_waiting_streams_are_no_data():
   86      g = camera_groups(cams(stream("a", "color"), stream("b", "color", CameraStreamState.STALE, 5000)), SensorOrigin.ROBOT)
   87      assert g["cameras"].state == SensorState.LIVE and g["cameras"].reason == "1 of 2 colour streams live"
   88      assert g["depth"].state == SensorState.NO_DATA and "No depth camera stream" in g["depth"].reason
   89      waiting = camera_groups(cams(stream("a", "color", CameraStreamState.WAITING, None)), SensorOrigin.ROBOT)["cameras"]
   90      assert waiting.state == SensorState.NO_DATA and waiting.values is None and waiting.reason == "a detail" and waiting.devices == ["a label"]
   91  
   92  
   93  def test_cameras_unavailable_carry_the_reason_and_known_hardware():
   94      g = camera_groups(cams(available=False, detail="Mock mode: no camera images"), SensorOrigin.MOCK, hardware=["Head cam"])
   95      assert g["cameras"].state == SensorState.UNAVAILABLE and g["cameras"].devices == ["Head cam"] and "Mock mode" in g["cameras"].reason
   96  
   97  
   98  @pytest.mark.parametrize("state,expected", [
   99      (AudioStreamState.LIVE, SensorState.LIVE),
  100      (AudioStreamState.STALE, SensorState.STALE),
  101      (AudioStreamState.IDLE, SensorState.NO_DATA),
  102      (AudioStreamState.CONNECTING, SensorState.NO_DATA),
  103      (AudioStreamState.ERROR, SensorState.ERROR),
  104      (AudioStreamState.UNAVAILABLE, SensorState.UNAVAILABLE),
  105  ])
  106  def test_microphone_group_follows_the_audio_stream(state, expected):
  107      audio = AudioStatus(robot_id="booster_t2", available=state != AudioStreamState.UNAVAILABLE, state=state, detail="detail", service="audio svc",
  108                          sample_rate=16000, channels=1, age_ms=30, level_dbfs=-42.0)
  109      g = audio_group(audio, SensorOrigin.ROBOT)
  110      assert g.state == expected and g.devices == ["Microphone"]
  111      if expected in (SensorState.LIVE, SensorState.STALE):
  112          assert g.values.devices[0]["sample_rate"] == 16000 and g.values.devices[0]["level_dbfs"] == -42.0
  113      if state == AudioStreamState.IDLE:
  114          assert "On demand" in g.reason
  115  
  116  
  117  # ---- compute: the dashboard computer --------------------------------------------------------
  118  
  119  
  120  def fake_proc(tmp_path, busy, total):
  121      (tmp_path / "proc").mkdir(exist_ok=True)
  122      idle = total - busy
  123      (tmp_path / "proc" / "stat").write_text(f"cpu  {busy} 0 0 {idle} 0 0 0 0 0 0\n")
  124      (tmp_path / "proc" / "meminfo").write_text("MemTotal:       16000000 kB\nMemAvailable:    4000000 kB\n")
  125      return str(tmp_path / "proc")
  126  
  127  
  128  def test_host_load_from_proc(tmp_path, monkeypatch):
  129      proc = fake_proc(tmp_path, 100, 1000)
  130      host = HostStats(perception_cpu=lambda: 87.5, proc=proc, sys_root=str(tmp_path), nvidia_smi=None)
  131      fake_proc(tmp_path, 400, 2000)  # +300 busy of +1000
  132      r = host.reading()
  133      assert r.cpu_percent == 30.0 and r.memory_percent == 75.0 and r.memory_total_gb == pytest.approx(15.3, abs=0.1)
  134      assert r.perception_cpu_percent == 87.5 and r.gpu_name is None and r.cpu_temperature_c is None and r.error is None
  135      assert host.reading() is r  # sampled at most every SAMPLE_S
  136  
  137  
  138  def test_compute_is_the_dashboard_computer_only_when_the_robot_reports_none(tmp_path, mock_client):
  139      service = SensorService(mock_client.app.state.services.robots, HostStats(proc=fake_proc(tmp_path, 1, 10), sys_root=str(tmp_path),
  140                                                                             nvidia_smi=None))
  141      compute = service.snapshot("booster_t2").compute
  142      assert compute.state == SensorState.LIVE and compute.origin == SensorOrigin.DASHBOARD
  143      assert compute.source.startswith("Dashboard computer (") and compute.values.memory_percent == 75.0
  144      assert "does not report its own load" in compute.reason
  145      plain = SensorService(mock_client.app.state.services.robots).snapshot("booster_t2").compute
  146      assert plain.state == SensorState.NOT_REPORTED  # no host sampling: the robot's own (absent) report stays
  147  
  148  
  149  def test_unreadable_proc_is_an_error_not_zero(tmp_path, mock_client):
  150      service = SensorService(mock_client.app.state.services.robots, HostStats(proc=str(tmp_path / "none"), sys_root=str(tmp_path), nvidia_smi=None))
  151      compute = service.snapshot("booster_t2").compute
  152      assert compute.state == SensorState.ERROR and compute.values is None and "does not expose" in compute.reason
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Sensors tab completion (2026-10-07): battery bridged from the SDK, cameras / depth / microphone from the | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 | streams the dashboard relays, and the dashboard computer's own load as Compute.""" | Statement / continuation | Contributes streams the dashboard relays, and the dashboard computer's own load as Compute.""" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | from types import SimpleNamespace | Python import | from types import SimpleNamespace | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from app.models.audio import AudioStatus, AudioStreamState | Python import | from app.models.audio import AudioStatus, AudioStreamState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from app.models.cameras import CameraList, CameraStream, CameraStreamState | Python import | from app.models.cameras import CameraList, CameraStream, CameraStreamState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from app.models.sensors import SensorOrigin, SensorState | Python import | from app.models.sensors import SensorOrigin, SensorState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from app.robots.booster_t2.ros import robot_msg_convert as conv | Python import | from app.robots.booster_t2.ros import robot_msg_convert as conv | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from app.robots.sensors import audio_group, camera_groups | Python import | from app.robots.sensors import audio_group, camera_groups | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from app.services.host_stats import HostStats | Python import | from app.services.host_stats import HostStats | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.services.sensor_service import SensorService | Python import | from app.services.sensor_service import SensorService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from tests.test_robot_state import T, full_cache, put, tr | Python import | from tests.test_robot_state import T, full_cache, put, tr | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from tests.test_sensors import booster_snapshot | Python import | from tests.test_sensors import booster_snapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | # ---- battery ----------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | def battery_msg(percentage=0.82, voltage=48.6, current=-5.5, temperature=float("nan"), status=2): | Function definition | Binds battery_msg with arguments percentage=0.82, voltage=48.6, current=-5.5, temperature=float('nan'), status=2 . | Defines the callable during module or class initialization; body runs on invocation. | battery_msg |
| 24 | return SimpleNamespace(percentage=percentage, voltage=voltage, current=current, temperature=temperature, power_supply_status=status) | Return | Exits with SimpleNamespace(percentage=percentage, voltage=voltage, current=current, temperature=temperature, power_supply_status=status). | Control and any result return to the caller. | Caller |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | def test_battery_message_conversion_keeps_unknowns_unknown(): | Function definition | Binds test_battery_message_conversion_keeps_unknowns_unknown with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_battery_message_conversion_keeps_unknowns_unknown |
| 28 | assert conv.battery_to_dict(battery_msg()) == {"percent": 82.0, "voltage": 48.6, "current": -5.5, "temperature": None, "charging": False} | Assertion | Checks conv.battery_to_dict(battery_msg()) == {'percent': 82.0, 'voltage': 48.6, 'current': -5.5, 'temperature': None, 'charging': False}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 29 | unknown = conv.battery_to_dict(battery_msg(percentage=float("nan"), status=0)) | Assignment / annotation | Updates unknown from conv.battery_to_dict(battery_msg(percentage=float('nan'), status=0)). | Evaluated in test_battery_message_conversion_keeps_unknowns_unknown; state changes may affect later calls. | unknown |
| 30 | assert unknown["percent"] is None and unknown["charging"] is None  # never inferred from the current | Assertion | Checks unknown['percent'] is None and unknown['charging'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 31 | assert conv.battery_to_dict(battery_msg(status=1))["charging"] is True | Assertion | Checks conv.battery_to_dict(battery_msg(status=1))['charging'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | def test_battery_reaches_the_sensors_with_its_own_freshness(): | Function definition | Binds test_battery_reaches_the_sensors_with_its_own_freshness with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_battery_reaches_the_sensors_with_its_own_freshness |
| 35 | cache = full_cache() | Assignment / annotation | Updates cache from full_cache(). | Evaluated in test_battery_reaches_the_sensors_with_its_own_freshness; state changes may affect later calls. | cache |
| 36 | put(cache, T.battery, conv.battery_to_dict(battery_msg())) | Function or method call | Applies put to cache, T.battery, conv.battery_to_dict(battery_msg()). | Runs when test_battery_reaches_the_sensors_with_its_own_freshness reaches the expression. | put |
| 37 | battery = booster_snapshot(cache).battery | Assignment / annotation | Updates battery from booster_snapshot(cache).battery. | Evaluated in test_battery_reaches_the_sensors_with_its_own_freshness; state changes may affect later calls. | battery |
| 38 | assert battery.state == SensorState.LIVE and battery.origin == SensorOrigin.ROBOT and battery.source == "/booster_t2/battery_state" | Assertion | Checks battery.state == SensorState.LIVE and battery.origin == SensorOrigin.ROBOT and (battery.source == '/booster_t2/battery_state'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 39 | v = battery.values | Assignment / annotation | Updates v from battery.values. | Evaluated in test_battery_reaches_the_sensors_with_its_own_freshness; state changes may affect later calls. | v |
| 40 | assert (v.percent, v.voltage_v, v.current_a, v.temperature_c, v.charging) == (82.0, 48.6, -5.5, None, False) | Assertion | Checks (v.percent, v.voltage_v, v.current_a, v.temperature_c, v.charging) == (82.0, 48.6, -5.5, None, False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 41 | assert battery.freshness.stale_after_ms == 5000 | Assertion | Checks battery.freshness.stale_after_ms == 5000. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | def test_a_slow_battery_turns_stale_not_zero(): | Function definition | Binds test_a_slow_battery_turns_stale_not_zero with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_slow_battery_turns_stale_not_zero |
| 45 | cache = full_cache() | Assignment / annotation | Updates cache from full_cache(). | Evaluated in test_a_slow_battery_turns_stale_not_zero; state changes may affect later calls. | cache |
| 46 | put(cache, T.battery, conv.battery_to_dict(battery_msg()), age_s=6.0) | Function or method call | Applies put to cache, T.battery, conv.battery_to_dict(battery_msg()). | Runs when test_a_slow_battery_turns_stale_not_zero reaches the expression. | put |
| 47 | battery = booster_snapshot(cache).battery | Assignment / annotation | Updates battery from booster_snapshot(cache).battery. | Evaluated in test_a_slow_battery_turns_stale_not_zero; state changes may affect later calls. | battery |
| 48 | assert battery.state == SensorState.STALE and battery.values.percent == 82.0 and "stale after 5000 ms" in battery.reason | Assertion | Checks battery.state == SensorState.STALE and battery.values.percent == 82.0 and ('stale after 5000 ms' in battery.reason). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | def test_no_battery_message_says_which_node_brings_it(): | Function definition | Binds test_no_battery_message_says_which_node_brings_it with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_no_battery_message_says_which_node_brings_it |
| 52 | battery = booster_snapshot(full_cache()).battery | Assignment / annotation | Updates battery from booster_snapshot(full_cache()).battery. | Evaluated in test_no_battery_message_says_which_node_brings_it; state changes may affect later calls. | battery |
| 53 | assert battery.state == SensorState.NO_DATA and battery.values is None and battery.supported | Assertion | Checks battery.state == SensorState.NO_DATA and battery.values is None and battery.supported. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 54 | assert "booster_t2_actions_node" in battery.reason | Assertion | Checks 'booster_t2_actions_node' in battery.reason. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | def test_battery_topic_is_listed_with_the_other_robot_topics(): | Function definition | Binds test_battery_topic_is_listed_with_the_other_robot_topics with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_battery_topic_is_listed_with_the_other_robot_topics |
| 58 | state = tr(full_cache()) | Assignment / annotation | Updates state from tr(full_cache()). | Evaluated in test_battery_topic_is_listed_with_the_other_robot_topics; state changes may affect later calls. | state |
| 59 | assert [t.key for t in state.topics] == ["low_state", "robot_states", "odometer", "fall_down", "battery"] | Assertion | Checks [t.key for t in state.topics] == ['low_state', 'robot_states', 'odometer', 'fall_down', 'battery']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 60 | assert state.battery is None | Assertion | Checks state.battery is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | # ---- cameras / depth / microphone ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | def stream(key, kind, state=CameraStreamState.LIVE, age=40): | Function definition | Binds stream with arguments key, kind, state=CameraStreamState.LIVE, age=40 . | Defines the callable during module or class initialization; body runs on invocation. | stream |
| 67 | return CameraStream(key=key, label=f"{key} label", kind=kind, topic=f"/camera/{key}", position="head", state=state, detail=f"{key} detail", | Return | Exits with CameraStream(key=key, label=f'{key} label', kind=kind, topic=f'/camera/{key}', position='head', state=state, detail=f'{key} detail', fps=15.0 if…. | Control and any result return to the caller. | Caller |
| 68 | fps=15.0 if state == CameraStreamState.LIVE else 0.0, age_ms=age, width=640, height=480, encoding="rgb8", | Statement / continuation | Contributes fps=15.0 if state == CameraStreamState.LIVE else 0.0, age_ms=age, width=640, height=480, encoding="rgb8", to the surrounding expression, declaration or configuration. | Interpreted in stream; effects depend on adjacent lines. | Enclosing construct |
| 69 | frame_url=f"/f/{key}") | Statement / continuation | Contributes frame_url=f"/f/{key}") to the surrounding expression, declaration or configuration. | Interpreted in stream; effects depend on adjacent lines. | Enclosing construct |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | def cams(*streams, available=True, detail="2 of 2 camera streams live"): | Function definition | Binds cams with arguments *streams, available=True, detail='2 of 2 camera streams live' . | Defines the callable during module or class initialization; body runs on invocation. | cams |
| 73 | return CameraList(robot_id="booster_t2", available=available, detail=detail, cameras=list(streams)) | Return | Exits with CameraList(robot_id='booster_t2', available=available, detail=detail, cameras=list(streams)). | Control and any result return to the caller. | Caller |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | def test_camera_and_depth_groups_come_from_the_relayed_streams(): | Function definition | Binds test_camera_and_depth_groups_come_from_the_relayed_streams with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_camera_and_depth_groups_come_from_the_relayed_streams |
| 77 | g = camera_groups(cams(stream("head_color", "color"), stream("waist_depth", "depth", age=120)), SensorOrigin.ROBOT, hardware=["Head cam"]) | Assignment / annotation | Updates g from camera_groups(cams(stream('head_color', 'color'), stream('waist_depth', 'depth', age=120)), SensorOrigin.ROBOT, hardware=['Head cam']). | Evaluated in test_camera_and_depth_groups_come_from_the_relayed_streams; state changes may affect later calls. | g |
| 78 | cameras, depth = g["cameras"], g["depth"] | Assignment / annotation | Updates (cameras, depth) from (g['cameras'], g['depth']). | Evaluated in test_camera_and_depth_groups_come_from_the_relayed_streams; state changes may affect later calls. | (cameras, depth) |
| 79 | assert cameras.state == SensorState.LIVE and cameras.source == "/camera/head_color" and cameras.devices == ["head_color label"] | Assertion | Checks cameras.state == SensorState.LIVE and cameras.source == '/camera/head_color' and (cameras.devices == ['head_color label']). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 80 | device = cameras.values.devices[0] | Assignment / annotation | Updates device from cameras.values.devices[0]. | Evaluated in test_camera_and_depth_groups_come_from_the_relayed_streams; state changes may affect later calls. | device |
| 81 | assert (device["width"], device["height"], device["fps"], device["state"]) == (640, 480, 15.0, "LIVE") | Assertion | Checks (device['width'], device['height'], device['fps'], device['state']) == (640, 480, 15.0, 'LIVE'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 82 | assert depth.state == SensorState.LIVE and depth.freshness.age_ms == 120 | Assertion | Checks depth.state == SensorState.LIVE and depth.freshness.age_ms == 120. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | def test_cameras_partly_live_say_so_and_waiting_streams_are_no_data(): | Function definition | Binds test_cameras_partly_live_say_so_and_waiting_streams_are_no_data with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_cameras_partly_live_say_so_and_waiting_streams_are_no_data |
| 86 | g = camera_groups(cams(stream("a", "color"), stream("b", "color", CameraStreamState.STALE, 5000)), SensorOrigin.ROBOT) | Assignment / annotation | Updates g from camera_groups(cams(stream('a', 'color'), stream('b', 'color', CameraStreamState.STALE, 5000)), SensorOrigin.ROBOT). | Evaluated in test_cameras_partly_live_say_so_and_waiting_streams_are_no_data; state changes may affect later calls. | g |
| 87 | assert g["cameras"].state == SensorState.LIVE and g["cameras"].reason == "1 of 2 colour streams live" | Assertion | Checks g['cameras'].state == SensorState.LIVE and g['cameras'].reason == '1 of 2 colour streams live'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 88 | assert g["depth"].state == SensorState.NO_DATA and "No depth camera stream" in g["depth"].reason | Assertion | Checks g['depth'].state == SensorState.NO_DATA and 'No depth camera stream' in g['depth'].reason. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 89 | waiting = camera_groups(cams(stream("a", "color", CameraStreamState.WAITING, None)), SensorOrigin.ROBOT)["cameras"] | Assignment / annotation | Updates waiting from camera_groups(cams(stream('a', 'color', CameraStreamState.WAITING, None)), SensorOrigin.ROBOT)['cameras']. | Evaluated in test_cameras_partly_live_say_so_and_waiting_streams_are_no_data; state changes may affect later calls. | waiting |
| 90 | assert waiting.state == SensorState.NO_DATA and waiting.values is None and waiting.reason == "a detail" and waiting.devices == ["a label"] | Assertion | Checks waiting.state == SensorState.NO_DATA and waiting.values is None and (waiting.reason == 'a detail') and (waiting.devices == ['a label']). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | def test_cameras_unavailable_carry_the_reason_and_known_hardware(): | Function definition | Binds test_cameras_unavailable_carry_the_reason_and_known_hardware with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_cameras_unavailable_carry_the_reason_and_known_hardware |
| 94 | g = camera_groups(cams(available=False, detail="Mock mode: no camera images"), SensorOrigin.MOCK, hardware=["Head cam"]) | Assignment / annotation | Updates g from camera_groups(cams(available=False, detail='Mock mode: no camera images'), SensorOrigin.MOCK, hardware=['Head cam']). | Evaluated in test_cameras_unavailable_carry_the_reason_and_known_hardware; state changes may affect later calls. | g |
| 95 | assert g["cameras"].state == SensorState.UNAVAILABLE and g["cameras"].devices == ["Head cam"] and "Mock mode" in g["cameras"].reason | Assertion | Checks g['cameras'].state == SensorState.UNAVAILABLE and g['cameras'].devices == ['Head cam'] and ('Mock mode' in g['cameras'].reason). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | @pytest.mark.parametrize("state,expected", [ | Function or method call | Applies pytest.mark.parametrize to 'state,expected', [(AudioStreamState.LIVE, SensorState.LIVE), (AudioStreamState.STALE, SensorState.STALE), (AudioStreamState.IDLE, SensorState.N…. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 99 | (AudioStreamState.LIVE, SensorState.LIVE), | Statement / continuation | Contributes (AudioStreamState.LIVE, SensorState.LIVE), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | (AudioStreamState.STALE, SensorState.STALE), | Statement / continuation | Contributes (AudioStreamState.STALE, SensorState.STALE), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | (AudioStreamState.IDLE, SensorState.NO_DATA), | Statement / continuation | Contributes (AudioStreamState.IDLE, SensorState.NO_DATA), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | (AudioStreamState.CONNECTING, SensorState.NO_DATA), | Statement / continuation | Contributes (AudioStreamState.CONNECTING, SensorState.NO_DATA), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | (AudioStreamState.ERROR, SensorState.ERROR), | Statement / continuation | Contributes (AudioStreamState.ERROR, SensorState.ERROR), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | (AudioStreamState.UNAVAILABLE, SensorState.UNAVAILABLE), | Statement / continuation | Contributes (AudioStreamState.UNAVAILABLE, SensorState.UNAVAILABLE), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | def test_microphone_group_follows_the_audio_stream(state, expected): | Function definition | Binds test_microphone_group_follows_the_audio_stream with arguments state, expected . | Defines the callable during module or class initialization; body runs on invocation. | test_microphone_group_follows_the_audio_stream |
| 107 | audio = AudioStatus(robot_id="booster_t2", available=state != AudioStreamState.UNAVAILABLE, state=state, detail="detail", service="audio svc", | Assignment / annotation | Updates audio from AudioStatus(robot_id='booster_t2', available=state != AudioStreamState.UNAVAILABLE, state=state, detail='detail', service='audio svc', sample_rate=16000, chann…. | Evaluated in test_microphone_group_follows_the_audio_stream; state changes may affect later calls. | audio |
| 108 | sample_rate=16000, channels=1, age_ms=30, level_dbfs=-42.0) | Statement / continuation | Contributes sample_rate=16000, channels=1, age_ms=30, level_dbfs=-42.0) to the surrounding expression, declaration or configuration. | Interpreted in test_microphone_group_follows_the_audio_stream; effects depend on adjacent lines. | Enclosing construct |
| 109 | g = audio_group(audio, SensorOrigin.ROBOT) | Assignment / annotation | Updates g from audio_group(audio, SensorOrigin.ROBOT). | Evaluated in test_microphone_group_follows_the_audio_stream; state changes may affect later calls. | g |
| 110 | assert g.state == expected and g.devices == ["Microphone"] | Assertion | Checks g.state == expected and g.devices == ['Microphone']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 111 | if expected in (SensorState.LIVE, SensorState.STALE): | Conditional | Checks expected in (SensorState.LIVE, SensorState.STALE). | Only the matching branch executes in test_microphone_group_follows_the_audio_stream. | Branch body |
| 112 | assert g.values.devices[0]["sample_rate"] == 16000 and g.values.devices[0]["level_dbfs"] == -42.0 | Assertion | Checks g.values.devices[0]['sample_rate'] == 16000 and g.values.devices[0]['level_dbfs'] == -42.0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 113 | if state == AudioStreamState.IDLE: | Conditional | Checks state == AudioStreamState.IDLE. | Only the matching branch executes in test_microphone_group_follows_the_audio_stream. | Branch body |
| 114 | assert "On demand" in g.reason | Assertion | Checks 'On demand' in g.reason. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | # ---- compute: the dashboard computer -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | def fake_proc(tmp_path, busy, total): | Function definition | Binds fake_proc with arguments tmp_path, busy, total . | Defines the callable during module or class initialization; body runs on invocation. | fake_proc |
| 121 | (tmp_path / "proc").mkdir(exist_ok=True) | Function or method call | Applies (tmp_path / 'proc').mkdir to the configured arguments. | Runs when fake_proc reaches the expression. | (tmp_path / 'proc').mkdir |
| 122 | idle = total - busy | Assignment / annotation | Updates idle from total - busy. | Evaluated in fake_proc; state changes may affect later calls. | idle |
| 123 | (tmp_path / "proc" / "stat").write_text(f"cpu  {busy} 0 0 {idle} 0 0 0 0 0 0\\n") | Function or method call | Applies (tmp_path / 'proc' / 'stat').write_text to f'cpu {busy} 0 0 {idle} 0 0 0 0 0 0\\n'. | Runs when fake_proc reaches the expression. | (tmp_path / 'proc' / 'stat').write_text |
| 124 | (tmp_path / "proc" / "meminfo").write_text("MemTotal:       16000000 kB\\nMemAvailable:    4000000 kB\\n") | Function or method call | Applies (tmp_path / 'proc' / 'meminfo').write_text to 'MemTotal: 16000000 kB\\nMemAvailable: 4000000 kB\\n'. | Runs when fake_proc reaches the expression. | (tmp_path / 'proc' / 'meminfo').write_text |
| 125 | return str(tmp_path / "proc") | Return | Exits with str(tmp_path / 'proc'). | Control and any result return to the caller. | Caller |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | def test_host_load_from_proc(tmp_path, monkeypatch): | Function definition | Binds test_host_load_from_proc with arguments tmp_path, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_host_load_from_proc |
| 129 | proc = fake_proc(tmp_path, 100, 1000) | Assignment / annotation | Updates proc from fake_proc(tmp_path, 100, 1000). | Evaluated in test_host_load_from_proc; state changes may affect later calls. | proc |
| 130 | host = HostStats(perception_cpu=lambda: 87.5, proc=proc, sys_root=str(tmp_path), nvidia_smi=None) | Assignment / annotation | Updates host from HostStats(perception_cpu=lambda: 87.5, proc=proc, sys_root=str(tmp_path), nvidia_smi=None). | Evaluated in test_host_load_from_proc; state changes may affect later calls. | host |
| 131 | fake_proc(tmp_path, 400, 2000)  # +300 busy of +1000 | Function or method call | Applies fake_proc to tmp_path, 400, 2000. | Runs when test_host_load_from_proc reaches the expression. | fake_proc |
| 132 | r = host.reading() | Assignment / annotation | Updates r from host.reading(). | Evaluated in test_host_load_from_proc; state changes may affect later calls. | r |
| 133 | assert r.cpu_percent == 30.0 and r.memory_percent == 75.0 and r.memory_total_gb == pytest.approx(15.3, abs=0.1) | Assertion | Checks r.cpu_percent == 30.0 and r.memory_percent == 75.0 and (r.memory_total_gb == pytest.approx(15.3, abs=0.1)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 134 | assert r.perception_cpu_percent == 87.5 and r.gpu_name is None and r.cpu_temperature_c is None and r.error is None | Assertion | Checks r.perception_cpu_percent == 87.5 and r.gpu_name is None and (r.cpu_temperature_c is None) and (r.error is None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 135 | assert host.reading() is r  # sampled at most every SAMPLE_S | Assertion | Checks host.reading() is r. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | def test_compute_is_the_dashboard_computer_only_when_the_robot_reports_none(tmp_path, mock_client): | Function definition | Binds test_compute_is_the_dashboard_computer_only_when_the_robot_reports_none with arguments tmp_path, mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_compute_is_the_dashboard_computer_only_when_the_robot_reports_none |
| 139 | service = SensorService(mock_client.app.state.services.robots, HostStats(proc=fake_proc(tmp_path, 1, 10), sys_root=str(tmp_path), | Assignment / annotation | Updates service from SensorService(mock_client.app.state.services.robots, HostStats(proc=fake_proc(tmp_path, 1, 10), sys_root=str(tmp_path), nvidia_smi=None)). | Evaluated in test_compute_is_the_dashboard_computer_only_when_the_robot_reports_none; state changes may affect later calls. | service |
| 140 | nvidia_smi=None)) | Statement / continuation | Contributes nvidia_smi=None)) to the surrounding expression, declaration or configuration. | Interpreted in test_compute_is_the_dashboard_computer_only_when_the_robot_reports_none; effects depend on adjacent lines. | Enclosing construct |
| 141 | compute = service.snapshot("booster_t2").compute | Assignment / annotation | Updates compute from service.snapshot('booster_t2').compute. | Evaluated in test_compute_is_the_dashboard_computer_only_when_the_robot_reports_none; state changes may affect later calls. | compute |
| 142 | assert compute.state == SensorState.LIVE and compute.origin == SensorOrigin.DASHBOARD | Assertion | Checks compute.state == SensorState.LIVE and compute.origin == SensorOrigin.DASHBOARD. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 143 | assert compute.source.startswith("Dashboard computer (") and compute.values.memory_percent == 75.0 | Assertion | Checks compute.source.startswith('Dashboard computer (') and compute.values.memory_percent == 75.0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 144 | assert "does not report its own load" in compute.reason | Assertion | Checks 'does not report its own load' in compute.reason. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 145 | plain = SensorService(mock_client.app.state.services.robots).snapshot("booster_t2").compute | Assignment / annotation | Updates plain from SensorService(mock_client.app.state.services.robots).snapshot('booster_t2').compute. | Evaluated in test_compute_is_the_dashboard_computer_only_when_the_robot_reports_none; state changes may affect later calls. | plain |
| 146 | assert plain.state == SensorState.NOT_REPORTED  # no host sampling: the robot's own (absent) report stays | Assertion | Checks plain.state == SensorState.NOT_REPORTED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | def test_unreadable_proc_is_an_error_not_zero(tmp_path, mock_client): | Function definition | Binds test_unreadable_proc_is_an_error_not_zero with arguments tmp_path, mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_unreadable_proc_is_an_error_not_zero |
| 150 | service = SensorService(mock_client.app.state.services.robots, HostStats(proc=str(tmp_path / "none"), sys_root=str(tmp_path), nvidia_smi=None)) | Assignment / annotation | Updates service from SensorService(mock_client.app.state.services.robots, HostStats(proc=str(tmp_path / 'none'), sys_root=str(tmp_path), nvidia_smi=None)). | Evaluated in test_unreadable_proc_is_an_error_not_zero; state changes may affect later calls. | service |
| 151 | compute = service.snapshot("booster_t2").compute | Assignment / annotation | Updates compute from service.snapshot('booster_t2').compute. | Evaluated in test_unreadable_proc_is_an_error_not_zero; state changes may affect later calls. | compute |
| 152 | assert compute.state == SensorState.ERROR and compute.values is None and "does not expose" in compute.reason | Assertion | Checks compute.state == SensorState.ERROR and compute.values is None and ('does not expose' in compute.reason). | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-0601d0ba98edf7"></a>

#### 10.434 Booster_T2/dashboard/backend/tests/test_status_derivation.py

- Package and format — · python · test/development. 62 lines.
- Role test status derivation — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/robot_translator.py](part_038.md#f-99938a1af5ec02), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/topic_cache.py](part_039.md#f-b98826b593a825), [Booster_T2/dashboard/backend/app/robots/booster_t2/status_service.py](part_039.md#f-6af06d793df7de).
- Referenced by No incoming static filename match.
- Definitions fresh L5, bridge L9, teleop L13, test_dry_run_default L18, test_requested_is_not_executing L22, test_executing_requires_bridge_and_teleop L26, test_stale_teleop_never_executing L32, test_stale_or_missing_bridge L37, _alerts_for L42, test_watchdog_timeout_warns_only_while_deadman_held L60.

**Original source with line numbers**

```python
    1  from app.models.status import BridgeStatus, ExecutionState, Freshness, TeleopState, TeleopStatus
    2  from app.robots.booster_t2.status_service import derive_execution
    3  
    4  
    5  def fresh(stale=False, received=True):
    6      return Freshness(received=received, stale=stale, age_ms=10, last_update=1.0, stale_after_ms=1000)
    7  
    8  
    9  def bridge(enabled, **kw):
   10      return BridgeStatus(execution_enabled=enabled, freshness=kw.get("f", fresh()))
   11  
   12  
   13  def teleop(dry_run=True, requested=False, f=None):
   14      return TeleopStatus(state=TeleopState.DRY_RUN, dry_run_only=dry_run,
   15                          execute_requested=requested, freshness=f or fresh())
   16  
   17  
   18  def test_dry_run_default():
   19      assert derive_execution(bridge(False), teleop()) == ExecutionState.DRY_RUN
   20  
   21  
   22  def test_requested_is_not_executing():
   23      assert derive_execution(bridge(False), teleop(requested=True)) == ExecutionState.EXEC_REQUESTED
   24  
   25  
   26  def test_executing_requires_bridge_and_teleop():
   27      assert derive_execution(bridge(True), teleop(dry_run=True)) == ExecutionState.DRY_RUN
   28      assert derive_execution(bridge(False), teleop(dry_run=False)) == ExecutionState.DRY_RUN
   29      assert derive_execution(bridge(True), teleop(dry_run=False)) == ExecutionState.EXECUTING
   30  
   31  
   32  def test_stale_teleop_never_executing():
   33      stale_teleop = teleop(dry_run=False, f=fresh(stale=True))
   34      assert derive_execution(bridge(True), stale_teleop) == ExecutionState.DRY_RUN
   35  
   36  
   37  def test_stale_or_missing_bridge():
   38      assert derive_execution(bridge(True, f=fresh(stale=True)), teleop()) == ExecutionState.STALE
   39      assert derive_execution(bridge(None, f=fresh(received=False)), teleop()) == ExecutionState.UNAVAILABLE
   40  
   41  
   42  def _alerts_for(deadman):
   43      import time
   44  
   45      from app.models.status import DataSource, Link, LinkState
   46      from app.robots.booster_t2.ros.topic_cache import TopicCache
   47      from app.config.settings import Settings
   48      from app.robots.booster_t2.robot_translator import translate_robot_state
   49      from app.robots.booster_t2.status_service import derive_alerts
   50  
   51      teleop_status = TeleopStatus(
   52          state=TeleopState.STOP_REQUIRED, reason="WATCHDOG_TIMEOUT", deadman=deadman,
   53          stop_required=True, freshness=fresh(),
   54      )
   55      robot = translate_robot_state(TopicCache(), Settings(), Link(state=LinkState.MOCK, detail=""), DataSource.MOCK, time.monotonic())
   56      ros = Link(state=LinkState.MOCK, detail="")
   57      return [a.message for a in derive_alerts(DataSource.MOCK, ros, bridge(False), teleop_status, robot)]
   58  
   59  
   60  def test_watchdog_timeout_warns_only_while_deadman_held():
   61      assert "Stop required: WATCHDOG_TIMEOUT" in _alerts_for(deadman=True)
   62      assert "Stop required: WATCHDOG_TIMEOUT" not in _alerts_for(deadman=False)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | from app.models.status import BridgeStatus, ExecutionState, Freshness, TeleopState, TeleopStatus | Python import | from app.models.status import BridgeStatus, ExecutionState, Freshness, TeleopState, TeleopStatus | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 | from app.robots.booster_t2.status_service import derive_execution | Python import | from app.robots.booster_t2.status_service import derive_execution | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | def fresh(stale=False, received=True): | Function definition | Binds fresh with arguments stale=False, received=True . | Defines the callable during module or class initialization; body runs on invocation. | fresh |
| 6 | return Freshness(received=received, stale=stale, age_ms=10, last_update=1.0, stale_after_ms=1000) | Return | Exits with Freshness(received=received, stale=stale, age_ms=10, last_update=1.0, stale_after_ms=1000). | Control and any result return to the caller. | Caller |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | def bridge(enabled, **kw): | Function definition | Binds bridge with arguments enabled, **kw . | Defines the callable during module or class initialization; body runs on invocation. | bridge |
| 10 | return BridgeStatus(execution_enabled=enabled, freshness=kw.get("f", fresh())) | Return | Exits with BridgeStatus(execution_enabled=enabled, freshness=kw.get('f', fresh())). | Control and any result return to the caller. | Caller |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | def teleop(dry_run=True, requested=False, f=None): | Function definition | Binds teleop with arguments dry_run=True, requested=False, f=None . | Defines the callable during module or class initialization; body runs on invocation. | teleop |
| 14 | return TeleopStatus(state=TeleopState.DRY_RUN, dry_run_only=dry_run, | Return | Exits with TeleopStatus(state=TeleopState.DRY_RUN, dry_run_only=dry_run, execute_requested=requested, freshness=f or fresh()). | Control and any result return to the caller. | Caller |
| 15 | execute_requested=requested, freshness=f or fresh()) | Function or method call | Applies fresh to the configured arguments. | Runs when teleop reaches the expression. | fresh |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | def test_dry_run_default(): | Function definition | Binds test_dry_run_default with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_dry_run_default |
| 19 | assert derive_execution(bridge(False), teleop()) == ExecutionState.DRY_RUN | Assertion | Checks derive_execution(bridge(False), teleop()) == ExecutionState.DRY_RUN. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | def test_requested_is_not_executing(): | Function definition | Binds test_requested_is_not_executing with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_requested_is_not_executing |
| 23 | assert derive_execution(bridge(False), teleop(requested=True)) == ExecutionState.EXEC_REQUESTED | Assertion | Checks derive_execution(bridge(False), teleop(requested=True)) == ExecutionState.EXEC_REQUESTED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | def test_executing_requires_bridge_and_teleop(): | Function definition | Binds test_executing_requires_bridge_and_teleop with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_executing_requires_bridge_and_teleop |
| 27 | assert derive_execution(bridge(True), teleop(dry_run=True)) == ExecutionState.DRY_RUN | Assertion | Checks derive_execution(bridge(True), teleop(dry_run=True)) == ExecutionState.DRY_RUN. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 28 | assert derive_execution(bridge(False), teleop(dry_run=False)) == ExecutionState.DRY_RUN | Assertion | Checks derive_execution(bridge(False), teleop(dry_run=False)) == ExecutionState.DRY_RUN. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 29 | assert derive_execution(bridge(True), teleop(dry_run=False)) == ExecutionState.EXECUTING | Assertion | Checks derive_execution(bridge(True), teleop(dry_run=False)) == ExecutionState.EXECUTING. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | def test_stale_teleop_never_executing(): | Function definition | Binds test_stale_teleop_never_executing with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_stale_teleop_never_executing |
| 33 | stale_teleop = teleop(dry_run=False, f=fresh(stale=True)) | Assignment / annotation | Updates stale_teleop from teleop(dry_run=False, f=fresh(stale=True)). | Evaluated in test_stale_teleop_never_executing; state changes may affect later calls. | stale_teleop |
| 34 | assert derive_execution(bridge(True), stale_teleop) == ExecutionState.DRY_RUN | Assertion | Checks derive_execution(bridge(True), stale_teleop) == ExecutionState.DRY_RUN. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | def test_stale_or_missing_bridge(): | Function definition | Binds test_stale_or_missing_bridge with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_stale_or_missing_bridge |
| 38 | assert derive_execution(bridge(True, f=fresh(stale=True)), teleop()) == ExecutionState.STALE | Assertion | Checks derive_execution(bridge(True, f=fresh(stale=True)), teleop()) == ExecutionState.STALE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 39 | assert derive_execution(bridge(None, f=fresh(received=False)), teleop()) == ExecutionState.UNAVAILABLE | Assertion | Checks derive_execution(bridge(None, f=fresh(received=False)), teleop()) == ExecutionState.UNAVAILABLE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | def _alerts_for(deadman): | Function definition | Binds _alerts_for with arguments deadman . | Defines the callable during module or class initialization; body runs on invocation. | _alerts_for |
| 43 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | from app.models.status import DataSource, Link, LinkState | Python import | from app.models.status import DataSource, Link, LinkState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 46 | from app.robots.booster_t2.ros.topic_cache import TopicCache | Python import | from app.robots.booster_t2.ros.topic_cache import TopicCache | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 47 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 48 | from app.robots.booster_t2.robot_translator import translate_robot_state | Python import | from app.robots.booster_t2.robot_translator import translate_robot_state | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 49 | from app.robots.booster_t2.status_service import derive_alerts | Python import | from app.robots.booster_t2.status_service import derive_alerts | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | teleop_status = TeleopStatus( | Assignment / annotation | Updates teleop_status from TeleopStatus(state=TeleopState.STOP_REQUIRED, reason='WATCHDOG_TIMEOUT', deadman=deadman, stop_required=True, freshness=fresh()). | Evaluated in _alerts_for; state changes may affect later calls. | teleop_status |
| 52 | state=TeleopState.STOP_REQUIRED, reason="WATCHDOG_TIMEOUT", deadman=deadman, | Statement / continuation | Contributes state=TeleopState.STOP_REQUIRED, reason="WATCHDOG_TIMEOUT", deadman=deadman, to the surrounding expression, declaration or configuration. | Interpreted in _alerts_for; effects depend on adjacent lines. | Enclosing construct |
| 53 | stop_required=True, freshness=fresh(), | Function or method call | Applies fresh to the configured arguments. | Runs when _alerts_for reaches the expression. | fresh |
| 54 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | robot = translate_robot_state(TopicCache(), Settings(), Link(state=LinkState.MOCK, detail=""), DataSource.MOCK, time.monotonic()) | Assignment / annotation | Updates robot from translate_robot_state(TopicCache(), Settings(), Link(state=LinkState.MOCK, detail=''), DataSource.MOCK, time.monotonic()). | Evaluated in _alerts_for; state changes may affect later calls. | robot |
| 56 | ros = Link(state=LinkState.MOCK, detail="") | Assignment / annotation | Updates ros from Link(state=LinkState.MOCK, detail=''). | Evaluated in _alerts_for; state changes may affect later calls. | ros |
| 57 | return [a.message for a in derive_alerts(DataSource.MOCK, ros, bridge(False), teleop_status, robot)] | Return | Exits with [a.message for a in derive_alerts(DataSource.MOCK, ros, bridge(False), teleop_status, robot)]. | Control and any result return to the caller. | Caller |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | def test_watchdog_timeout_warns_only_while_deadman_held(): | Function definition | Binds test_watchdog_timeout_warns_only_while_deadman_held with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_watchdog_timeout_warns_only_while_deadman_held |
| 61 | assert "Stop required: WATCHDOG_TIMEOUT" in _alerts_for(deadman=True) | Assertion | Checks 'Stop required: WATCHDOG_TIMEOUT' in _alerts_for(deadman=True). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 62 | assert "Stop required: WATCHDOG_TIMEOUT" not in _alerts_for(deadman=False) | Assertion | Checks 'Stop required: WATCHDOG_TIMEOUT' not in _alerts_for(deadman=False). | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-1c36c1fe5abd21"></a>

#### 10.435 Booster_T2/dashboard/backend/tests/test_teleop_bridge.py

- Package and format — · python · test/development. 235 lines.
- Role Stage 14: teleop backend bridge..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/api/teleop.py](part_035.md#f-0d81e68e754ebd), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/models/api.py](part_036.md#f-6852b624744493), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/teleop_service.py](part_039.md#f-bc0c236ff9ecd0), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/test_common_api.py](part_045.md#f-1fb83a98629850), [Booster_T2/dashboard/backend/tests/test_runtime_manager.py](part_048.md#f-f899ae9bc4ab3b), [Booster_T2/dashboard/backend/tests/unitree_contract.py](#f-b0fbb1447a4450).
- Referenced by No incoming static filename match.
- Definitions url L43, test_explicit_booster_commands_reach_the_existing_booster_teleop_service L50, test_active_is_never_a_command_target L71, test_unknown_robot_is_a_common_404 L79, test_unitree_teleop_is_integration_pending_without_building_a_runtime L87, test_unsupported_teleop_capability_is_a_common_501 L102, test_connecting_refuses_motion_but_passes_stop L115, test_failed_runtime_refuses_every_teleop_command_including_stop L125, test_switching_refuses_teleop_commands L139, test_a_request_for_one_robot_never_executes_on_another L167, test_legacy_aliases_delegate_to_the_canonical_handlers L186, test_legacy_alias_module_has_no_command_logic_of_its_own L205, test_teleop_routes_know_no_robot_implementation L224, BrokenFeed L126, held_select L145, start L127.

**Original source with line numbers**

```python
    1  """Stage 14: teleop backend bridge.
    2  
    3  Every teleop command goes through ``/api/robots/{robot_id}/teleop/...``:
    4  explicit robot id -> RobotScope -> the robot's adapter -> its own teleop path
    5  (Booster: the existing TeleopService). The deprecated ``/api/teleop/*``
    6  aliases delegate to the same handlers. Guards (command target, Stage 10
    7  lifecycle) and command semantics are unchanged.
    8  """
    9  
   10  from __future__ import annotations
   11  
   12  import ast
   13  import threading
   14  from pathlib import Path
   15  
   16  import pytest
   17  from fastapi.testclient import TestClient
   18  
   19  from app.api import robot_scoped
   20  from app.config.settings import Settings
   21  from app.main import create_app
   22  from app.models.status import Link, LinkState
   23  from app.robots.booster_t2 import BoosterT2Adapter
   24  from app.robots.booster_t2.teleop_service import TeleopService
   25  from app.robots.registry import RobotRegistry
   26  from tests.conftest import LOCAL, FakeRosFeed
   27  from tests.test_common_api import _available_unitree, _client, _error, _no_unitree_runtime, _post
   28  from tests.test_runtime_manager import _robot_topics_live, unitree
   29  from tests.unitree_contract import RecordingLoader
   30  
   31  API_DIR = Path(__file__).resolve().parents[1] / "app" / "api"
   32  
   33  TELEOP = [
   34      ("cmd-vel", {"vx": 0.1}),
   35      ("deadman", {"held": True}),
   36      ("execute-request", {"requested": True}),
   37      ("stop", None),
   38  ]
   39  MOTION = [c for c in TELEOP if c[0] != "stop"]
   40  STOP_PUBLISHED = [("cmd_vel", 0.0, 0.0, 0.0), ("deadman", False), ("execute", False)]
   41  
   42  
   43  def url(robot_id: str, command: str) -> str:
   44      return f"/api/robots/{robot_id}/teleop/{command}"
   45  
   46  
   47  # ---- explicit robot id -------------------------------------------------------------------------
   48  
   49  
   50  def test_explicit_booster_commands_reach_the_existing_booster_teleop_service(live_ros_client, ros_feed, monkeypatch):
   51      services = live_ros_client.app.state.services
   52      path = services.robots.teleop("booster_t2")
   53      assert isinstance(path, TeleopService)  # the existing Booster path, not a second implementation
   54      assert path is services.registry.adapter("booster_t2").paths.teleop
   55      calls = []
   56      for name in ("cmd_vel", "deadman", "execute_request", "stop"):
   57          original = getattr(TeleopService, name)
   58          monkeypatch.setattr(TeleopService, name, lambda self, *a, _n=name, _o=original: calls.append(_n) or _o(self, *a))
   59  
   60      for command, body in TELEOP:
   61          result = _post(live_ros_client, url("booster_t2", command), {**(body or {}), "request_id": f"op-{command}"})
   62          assert result.status_code == 200, command
   63          data = result.json()
   64          assert data["robot_id"] == "booster_t2" and data["request_id"] == f"op-{command}"
   65          assert data["execution_mode"] == "DRY_RUN" and data["forwarded"] is True
   66      assert calls == ["cmd_vel", "deadman", "execute_request", "stop"]
   67      assert ros_feed.published == [("cmd_vel", 0.1, 0.0, 0.0), ("deadman", True), ("execute", True), *STOP_PUBLISHED]
   68  
   69  
   70  @pytest.mark.parametrize("command,body", TELEOP)
   71  def test_active_is_never_a_command_target(ros_client, ros_feed, command, body):
   72      detail = _error(_post(ros_client, url("active", command), body), "EXPLICIT_ROBOT_REQUIRED")
   73      assert detail["details"] == {"robot_id": "active"}
   74      assert ros_feed.published == []
   75      assert ros_client.get("/api/robots/active/teleop/status").json()["robot_id"] == "booster_t2"  # reads may
   76  
   77  
   78  @pytest.mark.parametrize("command,body", TELEOP)
   79  def test_unknown_robot_is_a_common_404(ros_client, ros_feed, command, body):
   80      _error(_post(ros_client, url("robot_x", command), body), "ROBOT_NOT_FOUND")
   81      assert ros_feed.published == []
   82  
   83  
   84  # ---- capability and integration ------------------------------------------------------------------
   85  
   86  
   87  def test_unitree_teleop_is_integration_pending_without_building_a_runtime():
   88      loader = RecordingLoader()  # fails the test if R1Robot is loaded
   89      adapter = unitree(loader)
   90      feed = FakeRosFeed()
   91      with _client(feed, RobotRegistry([BoosterT2Adapter(), adapter])) as client:
   92          for command, body in TELEOP:
   93              detail = _error(_post(client, url("unitree_r1", command), body), "ROBOT_INTEGRATION_PENDING")
   94              assert detail["robot_id"] == "unitree_r1"
   95              assert detail["details"] == {"capability": "teleop", "integration_state": "available"}  # capability pending
   96          _error(client.get("/api/robots/unitree_r1/teleop/status"), "ROBOT_INTEGRATION_PENDING")
   97          _no_unitree_runtime(client)
   98      assert loader.calls == [] and adapter.runtime_loaded is False
   99      assert feed.published == []  # never served by the Booster path
  100  
  101  
  102  def test_unsupported_teleop_capability_is_a_common_501():
  103      feed = FakeRosFeed()
  104      with _client(feed, _available_unitree(teleop=False)) as client:
  105          for command, body in TELEOP:
  106              detail = _error(_post(client, url("unitree_r1", command), body), "CAPABILITY_UNSUPPORTED")
  107              assert detail["details"] == {"capability": "teleop"}
  108      assert feed.published == []
  109  
  110  
  111  # ---- Stage 10 lifecycle guard (unchanged) --------------------------------------------------------
  112  
  113  
  114  @pytest.mark.parametrize("command,body", MOTION)
  115  def test_connecting_refuses_motion_but_passes_stop(ros_client, ros_feed, command, body):
  116      _robot_topics_live(ros_feed)  # robot hop live; the ROS graph is still being discovered
  117      ros_feed.link = Link(state=LinkState.UNKNOWN, detail="Discovering ROS graph")
  118      detail = _error(_post(ros_client, url("booster_t2", command), body), "RUNTIME_UNAVAILABLE")
  119      assert detail["details"] == {"reason": "connecting", "connection_state": "CONNECTING"}
  120      assert ros_feed.published == []
  121      assert ros_client.post(url("booster_t2", "stop")).status_code == 200
  122      assert ros_feed.published == STOP_PUBLISHED
  123  
  124  
  125  def test_failed_runtime_refuses_every_teleop_command_including_stop():
  126      class BrokenFeed(FakeRosFeed):
  127          async def start(self):
  128              raise OSError("socket exploded")
  129  
  130      feed = BrokenFeed()
  131      app = create_app(Settings(mock_mode=False), feed=feed, run_background=False)
  132      with TestClient(app, **LOCAL) as client:
  133          for command, body in TELEOP:
  134              detail = _error(_post(client, url("booster_t2", command), body), "RUNTIME_UNAVAILABLE")
  135              assert detail["details"] == {"reason": "runtime_failed", "runtime_state": "FAILED"}
  136      assert feed.published == []
  137  
  138  
  139  def test_switching_refuses_teleop_commands(two_robots, monkeypatch):
  140      client, feed = two_robots
  141      registry = client.app.state.services.registry
  142      entered, release = threading.Event(), threading.Event()
  143      original = registry.select
  144  
  145      def held_select(robot_id):
  146          entered.set()
  147          assert release.wait(5)
  148          return original(robot_id)
  149  
  150      monkeypatch.setattr(registry, "select", held_select)
  151      switcher = threading.Thread(target=client.post, args=("/api/robots/active/unitree_r1",))
  152      switcher.start()
  153      assert entered.wait(5)
  154      try:
  155          for command, body in TELEOP:
  156              detail = _error(_post(client, url("booster_t2", command), body), "RUNTIME_UNAVAILABLE")
  157              assert detail["details"]["reason"] == "switching", command
  158      finally:
  159          release.set()
  160          switcher.join()
  161      assert feed.published == []
  162  
  163  
  164  # ---- cross-robot isolation -----------------------------------------------------------------------
  165  
  166  
  167  def test_a_request_for_one_robot_never_executes_on_another(two_robots):
  168      client, feed = two_robots
  169      assert client.post("/api/robots/active/unitree_r1").status_code == 200
  170      for command, body in TELEOP:
  171          # Built for Booster before the switch: refused, never redirected to the new robot.
  172          detail = _error(_post(client, url("booster_t2", command), body), "ROBOT_COMMAND_TARGET_MISMATCH")
  173          assert detail["robot_id"] == "booster_t2" and detail["details"]["active_robot_id"] == "unitree_r1"
  174          # Addressed to the new robot: it has no teleop path; the Booster path never serves it.
  175          response = _post(client, url("unitree_r1", command), body)
  176          _error(response, "CAPABILITY_UNAVAILABLE")
  177          assert "booster_t2" not in response.text
  178      assert feed.published == []
  179      assert client.post("/api/robots/active/booster_t2").status_code == 200
  180      assert client.post(url("booster_t2", "stop")).json()["robot_id"] == "booster_t2"
  181  
  182  
  183  # ---- legacy aliases ------------------------------------------------------------------------------
  184  
  185  
  186  def test_legacy_aliases_delegate_to_the_canonical_handlers(live_ros_client, ros_feed, monkeypatch):
  187      calls = []
  188      for name in ("robot_cmd_vel", "robot_deadman", "robot_execute_request", "robot_stop", "robot_teleop_status"):
  189          original = getattr(robot_scoped, name)
  190          monkeypatch.setattr(robot_scoped, name, lambda robot_id, *a, _n=name, _o=original: calls.append((_n, robot_id)) or _o(robot_id, *a))
  191  
  192      for command, body in TELEOP:
  193          assert _post(live_ros_client, f"/api/teleop/{command}", body).json()["robot_id"] == "booster_t2"
  194      assert live_ros_client.get("/api/teleop/status").json()["robot_id"] == "booster_t2"
  195      assert calls == [
  196          ("robot_cmd_vel", "booster_t2"),
  197          ("robot_deadman", "booster_t2"),
  198          ("robot_execute_request", "booster_t2"),
  199          ("robot_stop", "booster_t2"),
  200          ("robot_teleop_status", "booster_t2"),
  201      ]
  202      assert ros_feed.published == [("cmd_vel", 0.1, 0.0, 0.0), ("deadman", True), ("execute", True), *STOP_PUBLISHED]
  203  
  204  
  205  def test_legacy_alias_module_has_no_command_logic_of_its_own():
  206      tree = ast.parse((API_DIR / "teleop.py").read_text(encoding="utf-8"))
  207      handlers = [n for n in tree.body if isinstance(n, ast.FunctionDef)]
  208      assert len(handlers) == 5
  209      for handler in handlers:
  210          assert len(handler.body) == 1 and isinstance(handler.body[0], ast.Return), handler.name
  211          call = handler.body[0].value
  212          assert isinstance(call, ast.Call) and isinstance(call.func, ast.Attribute), handler.name
  213          assert isinstance(call.func.value, ast.Name) and call.func.value.id == "robot_scoped", handler.name
  214      # No robot lookup or teleop path access outside the canonical handlers.
  215      assert not [n for n in ast.walk(tree) if isinstance(n, ast.Attribute) and n.attr == "robots"]
  216  
  217  
  218  # ---- architecture --------------------------------------------------------------------------------
  219  
  220  ROBOT_SPECIFIC = ("booster", "unitree", "rclpy", "cyclonedds", "TeleopService", "R1Robot", "RosManager")
  221  
  222  
  223  @pytest.mark.parametrize("module", ["robot_scoped.py", "teleop.py"])
  224  def test_teleop_routes_know_no_robot_implementation(module):
  225      tree = ast.parse((API_DIR / module).read_text(encoding="utf-8"))
  226      offenders = []
  227      for node in ast.walk(tree):
  228          if isinstance(node, (ast.Import, ast.ImportFrom)):
  229              names = ([node.module or ""] if isinstance(node, ast.ImportFrom) else []) + [a.name for a in node.names]
  230              offenders += [f"{node.lineno}: imports {n}" for n in names
  231                            if n.startswith("app.robots") or any(s.lower() in n.lower() for s in ROBOT_SPECIFIC)]
  232          if isinstance(node, (ast.Name, ast.Attribute)):
  233              ident = node.id if isinstance(node, ast.Name) else node.attr
  234              offenders += [f"{node.lineno}: uses {ident}" for s in ROBOT_SPECIFIC if s.lower() in ident.lower()]
  235      assert offenders == []
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 14: teleop backend bridge. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Every teleop command goes through ``/api/robots/{robot_id}/teleop/...``: | Statement / continuation | Contributes Every teleop command goes through ``/api/robots/{robot_id}/teleop/...``: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | explicit robot id -&gt; RobotScope -&gt; the robot's adapter -&gt; its own teleop path | Statement / continuation | Contributes explicit robot id -&gt; RobotScope -&gt; the robot's adapter -&gt; its own teleop path to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | (Booster: the existing TeleopService). The deprecated ``/api/teleop/*`` | Statement / continuation | Contributes (Booster: the existing TeleopService). The deprecated ``/api/teleop/*`` to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | aliases delegate to the same handlers. Guards (command target, Stage 10 | Statement / continuation | Contributes aliases delegate to the same handlers. Guards (command target, Stage 10 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | lifecycle) and command semantics are unchanged. | Statement / continuation | Contributes lifecycle) and command semantics are unchanged. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | from app.api import robot_scoped | Python import | from app.api import robot_scoped | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.models.status import Link, LinkState | Python import | from app.models.status import Link, LinkState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from app.robots.booster_t2.teleop_service import TeleopService | Python import | from app.robots.booster_t2.teleop_service import TeleopService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from tests.conftest import LOCAL, FakeRosFeed | Python import | from tests.conftest import LOCAL, FakeRosFeed | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from tests.test_common_api import _available_unitree, _client, _error, _no_unitree_runtime, _post | Python import | from tests.test_common_api import _available_unitree, _client, _error, _no_unitree_runtime, _post | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from tests.test_runtime_manager import _robot_topics_live, unitree | Python import | from tests.test_runtime_manager import _robot_topics_live, unitree | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from tests.unitree_contract import RecordingLoader | Python import | from tests.unitree_contract import RecordingLoader | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | API_DIR = Path(__file__).resolve().parents[1] / "app" / "api" | Assignment / annotation | Updates API_DIR from Path(__file__).resolve().parents[1] / 'app' / 'api'. | Evaluated in module / file scope; state changes may affect later calls. | API_DIR |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | TELEOP = [ | Assignment / annotation | Updates TELEOP from [('cmd-vel', {'vx': 0.1}), ('deadman', {'held': True}), ('execute-request', {'requested': True}), ('stop', None)]. | Evaluated in module / file scope; state changes may affect later calls. | TELEOP |
| 34 | ("cmd-vel", {"vx": 0.1}), | Statement / continuation | Contributes ("cmd-vel", {"vx": 0.1}), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | ("deadman", {"held": True}), | Statement / continuation | Contributes ("deadman", {"held": True}), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | ("execute-request", {"requested": True}), | Statement / continuation | Contributes ("execute-request", {"requested": True}), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | ("stop", None), | Statement / continuation | Contributes ("stop", None), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | MOTION = [c for c in TELEOP if c[0] != "stop"] | Assignment / annotation | Updates MOTION from [c for c in TELEOP if c[0] != 'stop']. | Evaluated in module / file scope; state changes may affect later calls. | MOTION |
| 40 | STOP_PUBLISHED = [("cmd_vel", 0.0, 0.0, 0.0), ("deadman", False), ("execute", False)] | Assignment / annotation | Updates STOP_PUBLISHED from [('cmd_vel', 0.0, 0.0, 0.0), ('deadman', False), ('execute', False)]. | Evaluated in module / file scope; state changes may affect later calls. | STOP_PUBLISHED |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | def url(robot_id: str, command: str) -&gt; str: | Function definition | Binds url with arguments robot_id: str, command: str . | Defines the callable during module or class initialization; body runs on invocation. | url |
| 44 | return f"/api/robots/{robot_id}/teleop/{command}" | Return | Exits with f'/api/robots/{robot_id}/teleop/{command}'. | Control and any result return to the caller. | Caller |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | # ---- explicit robot id ------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | def test_explicit_booster_commands_reach_the_existing_booster_teleop_service(live_ros_client, ros_feed, monkeypatch): | Function definition | Binds test_explicit_booster_commands_reach_the_existing_booster_teleop_service with arguments live_ros_client, ros_feed, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_explicit_booster_commands_reach_the_existing_booster_teleop_service |
| 51 | services = live_ros_client.app.state.services | Assignment / annotation | Updates services from live_ros_client.app.state.services. | Evaluated in test_explicit_booster_commands_reach_the_existing_booster_teleop_service; state changes may affect later calls. | services |
| 52 | path = services.robots.teleop("booster_t2") | Assignment / annotation | Updates path from services.robots.teleop('booster_t2'). | Evaluated in test_explicit_booster_commands_reach_the_existing_booster_teleop_service; state changes may affect later calls. | path |
| 53 | assert isinstance(path, TeleopService)  # the existing Booster path, not a second implementation | Assertion | Checks isinstance(path, TeleopService). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 54 | assert path is services.registry.adapter("booster_t2").paths.teleop | Assertion | Checks path is services.registry.adapter('booster_t2').paths.teleop. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 55 | calls = [] | Assignment / annotation | Updates calls from []. | Evaluated in test_explicit_booster_commands_reach_the_existing_booster_teleop_service; state changes may affect later calls. | calls |
| 56 | for name in ("cmd_vel", "deadman", "execute_request", "stop"): | Iteration | Binds name for members of ('cmd_vel', 'deadman', 'execute_request', 'stop'). | Repeats the enclosed operations in test_explicit_booster_commands_reach_the_existing_booster_teleop_service. | Loop body |
| 57 | original = getattr(TeleopService, name) | Assignment / annotation | Updates original from getattr(TeleopService, name). | Evaluated in test_explicit_booster_commands_reach_the_existing_booster_teleop_service; state changes may affect later calls. | original |
| 58 | monkeypatch.setattr(TeleopService, name, lambda self, *a, _n=name, _o=original: calls.append(_n) or _o(self, *a)) | Function or method call | Applies monkeypatch.setattr to TeleopService, name, lambda self, *a, _n=name, _o=original: calls.append(_n) or _o(self, *a). | Runs when test_explicit_booster_commands_reach_the_existing_booster_teleop_service reaches the expression. | monkeypatch.setattr |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | for command, body in TELEOP: | Iteration | Binds (command, body) for members of TELEOP. | Repeats the enclosed operations in test_explicit_booster_commands_reach_the_existing_booster_teleop_service. | Loop body |
| 61 | result = _post(live_ros_client, url("booster_t2", command), {**(body or {}), "request_id": f"op-{command}"}) | Assignment / annotation | Updates result from _post(live_ros_client, url('booster_t2', command), {**(body or {}), 'request_id': f'op-{command}'}). | Evaluated in test_explicit_booster_commands_reach_the_existing_booster_teleop_service; state changes may affect later calls. | result |
| 62 | assert result.status_code == 200, command | Assertion | Checks result.status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 63 | data = result.json() | Assignment / annotation | Updates data from result.json(). | Evaluated in test_explicit_booster_commands_reach_the_existing_booster_teleop_service; state changes may affect later calls. | data |
| 64 | assert data["robot_id"] == "booster_t2" and data["request_id"] == f"op-{command}" | Assertion | Checks data['robot_id'] == 'booster_t2' and data['request_id'] == f'op-{command}'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 65 | assert data["execution_mode"] == "DRY_RUN" and data["forwarded"] is True | Assertion | Checks data['execution_mode'] == 'DRY_RUN' and data['forwarded'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 66 | assert calls == ["cmd_vel", "deadman", "execute_request", "stop"] | Assertion | Checks calls == ['cmd_vel', 'deadman', 'execute_request', 'stop']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 67 | assert ros_feed.published == [("cmd_vel", 0.1, 0.0, 0.0), ("deadman", True), ("execute", True), *STOP_PUBLISHED] | Assertion | Checks ros_feed.published == [('cmd_vel', 0.1, 0.0, 0.0), ('deadman', True), ('execute', True), *STOP_PUBLISHED]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | @pytest.mark.parametrize("command,body", TELEOP) | Function or method call | Applies pytest.mark.parametrize to 'command,body', TELEOP. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 71 | def test_active_is_never_a_command_target(ros_client, ros_feed, command, body): | Function definition | Binds test_active_is_never_a_command_target with arguments ros_client, ros_feed, command, body . | Defines the callable during module or class initialization; body runs on invocation. | test_active_is_never_a_command_target |
| 72 | detail = _error(_post(ros_client, url("active", command), body), "EXPLICIT_ROBOT_REQUIRED") | Assignment / annotation | Updates detail from _error(_post(ros_client, url('active', command), body), 'EXPLICIT_ROBOT_REQUIRED'). | Evaluated in test_active_is_never_a_command_target; state changes may affect later calls. | detail |
| 73 | assert detail["details"] == {"robot_id": "active"} | Assertion | Checks detail['details'] == {'robot_id': 'active'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 74 | assert ros_feed.published == [] | Assertion | Checks ros_feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 75 | assert ros_client.get("/api/robots/active/teleop/status").json()["robot_id"] == "booster_t2"  # reads may | Assertion | Checks ros_client.get('/api/robots/active/teleop/status').json()['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | @pytest.mark.parametrize("command,body", TELEOP) | Function or method call | Applies pytest.mark.parametrize to 'command,body', TELEOP. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 79 | def test_unknown_robot_is_a_common_404(ros_client, ros_feed, command, body): | Function definition | Binds test_unknown_robot_is_a_common_404 with arguments ros_client, ros_feed, command, body . | Defines the callable during module or class initialization; body runs on invocation. | test_unknown_robot_is_a_common_404 |
| 80 | _error(_post(ros_client, url("robot_x", command), body), "ROBOT_NOT_FOUND") | Function or method call | Applies _error to _post(ros_client, url('robot_x', command), body), 'ROBOT_NOT_FOUND'. | Runs when test_unknown_robot_is_a_common_404 reaches the expression. | _error |
| 81 | assert ros_feed.published == [] | Assertion | Checks ros_feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | # ---- capability and integration ------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | def test_unitree_teleop_is_integration_pending_without_building_a_runtime(): | Function definition | Binds test_unitree_teleop_is_integration_pending_without_building_a_runtime with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_teleop_is_integration_pending_without_building_a_runtime |
| 88 | loader = RecordingLoader()  # fails the test if R1Robot is loaded | Assignment / annotation | Updates loader from RecordingLoader(). | Evaluated in test_unitree_teleop_is_integration_pending_without_building_a_runtime; state changes may affect later calls. | loader |
| 89 | adapter = unitree(loader) | Assignment / annotation | Updates adapter from unitree(loader). | Evaluated in test_unitree_teleop_is_integration_pending_without_building_a_runtime; state changes may affect later calls. | adapter |
| 90 | feed = FakeRosFeed() | Assignment / annotation | Updates feed from FakeRosFeed(). | Evaluated in test_unitree_teleop_is_integration_pending_without_building_a_runtime; state changes may affect later calls. | feed |
| 91 | with _client(feed, RobotRegistry([BoosterT2Adapter(), adapter])) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 92 | for command, body in TELEOP: | Iteration | Binds (command, body) for members of TELEOP. | Repeats the enclosed operations in test_unitree_teleop_is_integration_pending_without_building_a_runtime. | Loop body |
| 93 | detail = _error(_post(client, url("unitree_r1", command), body), "ROBOT_INTEGRATION_PENDING") | Assignment / annotation | Updates detail from _error(_post(client, url('unitree_r1', command), body), 'ROBOT_INTEGRATION_PENDING'). | Evaluated in test_unitree_teleop_is_integration_pending_without_building_a_runtime; state changes may affect later calls. | detail |
| 94 | assert detail["robot_id"] == "unitree_r1" | Assertion | Checks detail['robot_id'] == 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 95 | assert detail["details"] == {"capability": "teleop", "integration_state": "available"}  # capability pending | Assertion | Checks detail['details'] == {'capability': 'teleop', 'integration_state': 'available'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 96 | _error(client.get("/api/robots/unitree_r1/teleop/status"), "ROBOT_INTEGRATION_PENDING") | Function or method call | Applies _error to client.get('/api/robots/unitree_r1/teleop/status'), 'ROBOT_INTEGRATION_PENDING'. | Runs when test_unitree_teleop_is_integration_pending_without_building_a_runtime reaches the expression. | _error |
| 97 | _no_unitree_runtime(client) | Function or method call | Applies _no_unitree_runtime to client. | Runs when test_unitree_teleop_is_integration_pending_without_building_a_runtime reaches the expression. | _no_unitree_runtime |
| 98 | assert loader.calls == [] and adapter.runtime_loaded is False | Assertion | Checks loader.calls == [] and adapter.runtime_loaded is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 99 | assert feed.published == []  # never served by the Booster path | Assertion | Checks feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | def test_unsupported_teleop_capability_is_a_common_501(): | Function definition | Binds test_unsupported_teleop_capability_is_a_common_501 with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unsupported_teleop_capability_is_a_common_501 |
| 103 | feed = FakeRosFeed() | Assignment / annotation | Updates feed from FakeRosFeed(). | Evaluated in test_unsupported_teleop_capability_is_a_common_501; state changes may affect later calls. | feed |
| 104 | with _client(feed, _available_unitree(teleop=False)) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 105 | for command, body in TELEOP: | Iteration | Binds (command, body) for members of TELEOP. | Repeats the enclosed operations in test_unsupported_teleop_capability_is_a_common_501. | Loop body |
| 106 | detail = _error(_post(client, url("unitree_r1", command), body), "CAPABILITY_UNSUPPORTED") | Assignment / annotation | Updates detail from _error(_post(client, url('unitree_r1', command), body), 'CAPABILITY_UNSUPPORTED'). | Evaluated in test_unsupported_teleop_capability_is_a_common_501; state changes may affect later calls. | detail |
| 107 | assert detail["details"] == {"capability": "teleop"} | Assertion | Checks detail['details'] == {'capability': 'teleop'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 108 | assert feed.published == [] | Assertion | Checks feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | # ---- Stage 10 lifecycle guard (unchanged) -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | @pytest.mark.parametrize("command,body", MOTION) | Function or method call | Applies pytest.mark.parametrize to 'command,body', MOTION. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 115 | def test_connecting_refuses_motion_but_passes_stop(ros_client, ros_feed, command, body): | Function definition | Binds test_connecting_refuses_motion_but_passes_stop with arguments ros_client, ros_feed, command, body . | Defines the callable during module or class initialization; body runs on invocation. | test_connecting_refuses_motion_but_passes_stop |
| 116 | _robot_topics_live(ros_feed)  # robot hop live; the ROS graph is still being discovered | Function or method call | Applies _robot_topics_live to ros_feed. | Runs when test_connecting_refuses_motion_but_passes_stop reaches the expression. | _robot_topics_live |
| 117 | ros_feed.link = Link(state=LinkState.UNKNOWN, detail="Discovering ROS graph") | Assignment / annotation | Updates ros_feed.link from Link(state=LinkState.UNKNOWN, detail='Discovering ROS graph'). | Evaluated in test_connecting_refuses_motion_but_passes_stop; state changes may affect later calls. | ros_feed.link |
| 118 | detail = _error(_post(ros_client, url("booster_t2", command), body), "RUNTIME_UNAVAILABLE") | Assignment / annotation | Updates detail from _error(_post(ros_client, url('booster_t2', command), body), 'RUNTIME_UNAVAILABLE'). | Evaluated in test_connecting_refuses_motion_but_passes_stop; state changes may affect later calls. | detail |
| 119 | assert detail["details"] == {"reason": "connecting", "connection_state": "CONNECTING"} | Assertion | Checks detail['details'] == {'reason': 'connecting', 'connection_state': 'CONNECTING'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 120 | assert ros_feed.published == [] | Assertion | Checks ros_feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 121 | assert ros_client.post(url("booster_t2", "stop")).status_code == 200 | Assertion | Checks ros_client.post(url('booster_t2', 'stop')).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 122 | assert ros_feed.published == STOP_PUBLISHED | Assertion | Checks ros_feed.published == STOP_PUBLISHED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | def test_failed_runtime_refuses_every_teleop_command_including_stop(): | Function definition | Binds test_failed_runtime_refuses_every_teleop_command_including_stop with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_failed_runtime_refuses_every_teleop_command_including_stop |
| 126 | class BrokenFeed(FakeRosFeed): | Class definition | Binds BrokenFeed with bases FakeRosFeed. | Class body is evaluated when the definition is reached. | BrokenFeed |
| 127 | async def start(self): | Asynchronous function | Binds start with arguments self . | Body runs when called; await points may yield to the event loop. | start |
| 128 | raise OSError("socket exploded") | Exception | Raises OSError('socket exploded'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | feed = BrokenFeed() | Assignment / annotation | Updates feed from BrokenFeed(). | Evaluated in test_failed_runtime_refuses_every_teleop_command_including_stop; state changes may affect later calls. | feed |
| 131 | app = create_app(Settings(mock_mode=False), feed=feed, run_background=False) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=False), feed=feed, run_background=False). | Evaluated in test_failed_runtime_refuses_every_teleop_command_including_stop; state changes may affect later calls. | app |
| 132 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 133 | for command, body in TELEOP: | Iteration | Binds (command, body) for members of TELEOP. | Repeats the enclosed operations in test_failed_runtime_refuses_every_teleop_command_including_stop. | Loop body |
| 134 | detail = _error(_post(client, url("booster_t2", command), body), "RUNTIME_UNAVAILABLE") | Assignment / annotation | Updates detail from _error(_post(client, url('booster_t2', command), body), 'RUNTIME_UNAVAILABLE'). | Evaluated in test_failed_runtime_refuses_every_teleop_command_including_stop; state changes may affect later calls. | detail |
| 135 | assert detail["details"] == {"reason": "runtime_failed", "runtime_state": "FAILED"} | Assertion | Checks detail['details'] == {'reason': 'runtime_failed', 'runtime_state': 'FAILED'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 136 | assert feed.published == [] | Assertion | Checks feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | def test_switching_refuses_teleop_commands(two_robots, monkeypatch): | Function definition | Binds test_switching_refuses_teleop_commands with arguments two_robots, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_switching_refuses_teleop_commands |
| 140 | client, feed = two_robots | Assignment / annotation | Updates (client, feed) from two_robots. | Evaluated in test_switching_refuses_teleop_commands; state changes may affect later calls. | (client, feed) |
| 141 | registry = client.app.state.services.registry | Assignment / annotation | Updates registry from client.app.state.services.registry. | Evaluated in test_switching_refuses_teleop_commands; state changes may affect later calls. | registry |
| 142 | entered, release = threading.Event(), threading.Event() | Assignment / annotation | Updates (entered, release) from (threading.Event(), threading.Event()). | Evaluated in test_switching_refuses_teleop_commands; state changes may affect later calls. | (entered, release) |
| 143 | original = registry.select | Assignment / annotation | Updates original from registry.select. | Evaluated in test_switching_refuses_teleop_commands; state changes may affect later calls. | original |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | def held_select(robot_id): | Function definition | Binds held_select with arguments robot_id . | Defines the callable during module or class initialization; body runs on invocation. | held_select |
| 146 | entered.set() | Function or method call | Applies entered.set to the configured arguments. | Runs when test_switching_refuses_teleop_commands.held_select reaches the expression. | entered.set |
| 147 | assert release.wait(5) | Assertion | Checks release.wait(5). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 148 | return original(robot_id) | Return | Exits with original(robot_id). | Control and any result return to the caller. | Caller |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | monkeypatch.setattr(registry, "select", held_select) | Function or method call | Applies monkeypatch.setattr to registry, 'select', held_select. | Runs when test_switching_refuses_teleop_commands reaches the expression. | monkeypatch.setattr |
| 151 | switcher = threading.Thread(target=client.post, args=("/api/robots/active/unitree_r1",)) | Assignment / annotation | Updates switcher from threading.Thread(target=client.post, args=('/api/robots/active/unitree_r1',)). | Evaluated in test_switching_refuses_teleop_commands; state changes may affect later calls. | switcher |
| 152 | switcher.start() | Function or method call | Applies switcher.start to the configured arguments. | Runs when test_switching_refuses_teleop_commands reaches the expression. | switcher.start |
| 153 | assert entered.wait(5) | Assertion | Checks entered.wait(5). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 154 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in test_switching_refuses_teleop_commands; effects depend on adjacent lines. | Enclosing construct |
| 155 | for command, body in TELEOP: | Iteration | Binds (command, body) for members of TELEOP. | Repeats the enclosed operations in test_switching_refuses_teleop_commands. | Loop body |
| 156 | detail = _error(_post(client, url("booster_t2", command), body), "RUNTIME_UNAVAILABLE") | Assignment / annotation | Updates detail from _error(_post(client, url('booster_t2', command), body), 'RUNTIME_UNAVAILABLE'). | Evaluated in test_switching_refuses_teleop_commands; state changes may affect later calls. | detail |
| 157 | assert detail["details"]["reason"] == "switching", command | Assertion | Checks detail['details']['reason'] == 'switching'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 158 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in test_switching_refuses_teleop_commands; effects depend on adjacent lines. | Enclosing construct |
| 159 | release.set() | Function or method call | Applies release.set to the configured arguments. | Runs when test_switching_refuses_teleop_commands reaches the expression. | release.set |
| 160 | switcher.join() | Function or method call | Applies switcher.join to the configured arguments. | Runs when test_switching_refuses_teleop_commands reaches the expression. | switcher.join |
| 161 | assert feed.published == [] | Assertion | Checks feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | # ---- cross-robot isolation ----------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | def test_a_request_for_one_robot_never_executes_on_another(two_robots): | Function definition | Binds test_a_request_for_one_robot_never_executes_on_another with arguments two_robots . | Defines the callable during module or class initialization; body runs on invocation. | test_a_request_for_one_robot_never_executes_on_another |
| 168 | client, feed = two_robots | Assignment / annotation | Updates (client, feed) from two_robots. | Evaluated in test_a_request_for_one_robot_never_executes_on_another; state changes may affect later calls. | (client, feed) |
| 169 | assert client.post("/api/robots/active/unitree_r1").status_code == 200 | Assertion | Checks client.post('/api/robots/active/unitree_r1').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 170 | for command, body in TELEOP: | Iteration | Binds (command, body) for members of TELEOP. | Repeats the enclosed operations in test_a_request_for_one_robot_never_executes_on_another. | Loop body |
| 171 | # Built for Booster before the switch: refused, never redirected to the new robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 172 | detail = _error(_post(client, url("booster_t2", command), body), "ROBOT_COMMAND_TARGET_MISMATCH") | Assignment / annotation | Updates detail from _error(_post(client, url('booster_t2', command), body), 'ROBOT_COMMAND_TARGET_MISMATCH'). | Evaluated in test_a_request_for_one_robot_never_executes_on_another; state changes may affect later calls. | detail |
| 173 | assert detail["robot_id"] == "booster_t2" and detail["details"]["active_robot_id"] == "unitree_r1" | Assertion | Checks detail['robot_id'] == 'booster_t2' and detail['details']['active_robot_id'] == 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 174 | # Addressed to the new robot: it has no teleop path; the Booster path never serves it. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 175 | response = _post(client, url("unitree_r1", command), body) | Assignment / annotation | Updates response from _post(client, url('unitree_r1', command), body). | Evaluated in test_a_request_for_one_robot_never_executes_on_another; state changes may affect later calls. | response |
| 176 | _error(response, "CAPABILITY_UNAVAILABLE") | Function or method call | Applies _error to response, 'CAPABILITY_UNAVAILABLE'. | Runs when test_a_request_for_one_robot_never_executes_on_another reaches the expression. | _error |
| 177 | assert "booster_t2" not in response.text | Assertion | Checks 'booster_t2' not in response.text. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 178 | assert feed.published == [] | Assertion | Checks feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 179 | assert client.post("/api/robots/active/booster_t2").status_code == 200 | Assertion | Checks client.post('/api/robots/active/booster_t2').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 180 | assert client.post(url("booster_t2", "stop")).json()["robot_id"] == "booster_t2" | Assertion | Checks client.post(url('booster_t2', 'stop')).json()['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 | # ---- legacy aliases ------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | def test_legacy_aliases_delegate_to_the_canonical_handlers(live_ros_client, ros_feed, monkeypatch): | Function definition | Binds test_legacy_aliases_delegate_to_the_canonical_handlers with arguments live_ros_client, ros_feed, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_legacy_aliases_delegate_to_the_canonical_handlers |
| 187 | calls = [] | Assignment / annotation | Updates calls from []. | Evaluated in test_legacy_aliases_delegate_to_the_canonical_handlers; state changes may affect later calls. | calls |
| 188 | for name in ("robot_cmd_vel", "robot_deadman", "robot_execute_request", "robot_stop", "robot_teleop_status"): | Iteration | Binds name for members of ('robot_cmd_vel', 'robot_deadman', 'robot_execute_request', 'robot_stop', 'robot_teleop_status'). | Repeats the enclosed operations in test_legacy_aliases_delegate_to_the_canonical_handlers. | Loop body |
| 189 | original = getattr(robot_scoped, name) | Assignment / annotation | Updates original from getattr(robot_scoped, name). | Evaluated in test_legacy_aliases_delegate_to_the_canonical_handlers; state changes may affect later calls. | original |
| 190 | monkeypatch.setattr(robot_scoped, name, lambda robot_id, *a, _n=name, _o=original: calls.append((_n, robot_id)) or _o(robot_id, *a)) | Function or method call | Applies monkeypatch.setattr to robot_scoped, name, lambda robot_id, *a, _n=name, _o=original: calls.append((_n, robot_id)) or _o(robot_id, *a). | Runs when test_legacy_aliases_delegate_to_the_canonical_handlers reaches the expression. | monkeypatch.setattr |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | for command, body in TELEOP: | Iteration | Binds (command, body) for members of TELEOP. | Repeats the enclosed operations in test_legacy_aliases_delegate_to_the_canonical_handlers. | Loop body |
| 193 | assert _post(live_ros_client, f"/api/teleop/{command}", body).json()["robot_id"] == "booster_t2" | Assertion | Checks _post(live_ros_client, f'/api/teleop/{command}', body).json()['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 194 | assert live_ros_client.get("/api/teleop/status").json()["robot_id"] == "booster_t2" | Assertion | Checks live_ros_client.get('/api/teleop/status').json()['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 195 | assert calls == [ | Assertion | Checks calls == [('robot_cmd_vel', 'booster_t2'), ('robot_deadman', 'booster_t2'), ('robot_execute_request', 'booster_t2'), ('robot_stop', 'booster_t2'), ('…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 196 | ("robot_cmd_vel", "booster_t2"), | Statement / continuation | Contributes ("robot_cmd_vel", "booster_t2"), to the surrounding expression, declaration or configuration. | Interpreted in test_legacy_aliases_delegate_to_the_canonical_handlers; effects depend on adjacent lines. | Enclosing construct |
| 197 | ("robot_deadman", "booster_t2"), | Statement / continuation | Contributes ("robot_deadman", "booster_t2"), to the surrounding expression, declaration or configuration. | Interpreted in test_legacy_aliases_delegate_to_the_canonical_handlers; effects depend on adjacent lines. | Enclosing construct |
| 198 | ("robot_execute_request", "booster_t2"), | Statement / continuation | Contributes ("robot_execute_request", "booster_t2"), to the surrounding expression, declaration or configuration. | Interpreted in test_legacy_aliases_delegate_to_the_canonical_handlers; effects depend on adjacent lines. | Enclosing construct |
| 199 | ("robot_stop", "booster_t2"), | Statement / continuation | Contributes ("robot_stop", "booster_t2"), to the surrounding expression, declaration or configuration. | Interpreted in test_legacy_aliases_delegate_to_the_canonical_handlers; effects depend on adjacent lines. | Enclosing construct |
| 200 | ("robot_teleop_status", "booster_t2"), | Statement / continuation | Contributes ("robot_teleop_status", "booster_t2"), to the surrounding expression, declaration or configuration. | Interpreted in test_legacy_aliases_delegate_to_the_canonical_handlers; effects depend on adjacent lines. | Enclosing construct |
| 201 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 202 | assert ros_feed.published == [("cmd_vel", 0.1, 0.0, 0.0), ("deadman", True), ("execute", True), *STOP_PUBLISHED] | Assertion | Checks ros_feed.published == [('cmd_vel', 0.1, 0.0, 0.0), ('deadman', True), ('execute', True), *STOP_PUBLISHED]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | def test_legacy_alias_module_has_no_command_logic_of_its_own(): | Function definition | Binds test_legacy_alias_module_has_no_command_logic_of_its_own with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_legacy_alias_module_has_no_command_logic_of_its_own |
| 206 | tree = ast.parse((API_DIR / "teleop.py").read_text(encoding="utf-8")) | API call | Invokes (API_DIR / 'teleop.py').read_text with the resolved arguments. | encoding='utf-8'. Runs in test_legacy_alias_module_has_no_command_logic_of_its_own. | (API_DIR / 'teleop.py').read_text |
| 207 | handlers = [n for n in tree.body if isinstance(n, ast.FunctionDef)] | Assignment / annotation | Updates handlers from [n for n in tree.body if isinstance(n, ast.FunctionDef)]. | Evaluated in test_legacy_alias_module_has_no_command_logic_of_its_own; state changes may affect later calls. | handlers |
| 208 | assert len(handlers) == 5 | Assertion | Checks len(handlers) == 5. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 209 | for handler in handlers: | Iteration | Binds handler for members of handlers. | Repeats the enclosed operations in test_legacy_alias_module_has_no_command_logic_of_its_own. | Loop body |
| 210 | assert len(handler.body) == 1 and isinstance(handler.body[0], ast.Return), handler.name | Assertion | Checks len(handler.body) == 1 and isinstance(handler.body[0], ast.Return). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 211 | call = handler.body[0].value | Assignment / annotation | Updates call from handler.body[0].value. | Evaluated in test_legacy_alias_module_has_no_command_logic_of_its_own; state changes may affect later calls. | call |
| 212 | assert isinstance(call, ast.Call) and isinstance(call.func, ast.Attribute), handler.name | Assertion | Checks isinstance(call, ast.Call) and isinstance(call.func, ast.Attribute). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 213 | assert isinstance(call.func.value, ast.Name) and call.func.value.id == "robot_scoped", handler.name | Assertion | Checks isinstance(call.func.value, ast.Name) and call.func.value.id == 'robot_scoped'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 214 | # No robot lookup or teleop path access outside the canonical handlers. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 215 | assert not [n for n in ast.walk(tree) if isinstance(n, ast.Attribute) and n.attr == "robots"] | Assertion | Checks not [n for n in ast.walk(tree) if isinstance(n, ast.Attribute) and n.attr == 'robots']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 | # ---- architecture -------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | ROBOT_SPECIFIC = ("booster", "unitree", "rclpy", "cyclonedds", "TeleopService", "R1Robot", "RosManager") | Assignment / annotation | Updates ROBOT_SPECIFIC from ('booster', 'unitree', 'rclpy', 'cyclonedds', 'TeleopService', 'R1Robot', 'RosManager'). | Evaluated in module / file scope; state changes may affect later calls. | ROBOT_SPECIFIC |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 | @pytest.mark.parametrize("module", ["robot_scoped.py", "teleop.py"]) | Function or method call | Applies pytest.mark.parametrize to 'module', ['robot_scoped.py', 'teleop.py']. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 224 | def test_teleop_routes_know_no_robot_implementation(module): | Function definition | Binds test_teleop_routes_know_no_robot_implementation with arguments module . | Defines the callable during module or class initialization; body runs on invocation. | test_teleop_routes_know_no_robot_implementation |
| 225 | tree = ast.parse((API_DIR / module).read_text(encoding="utf-8")) | API call | Invokes (API_DIR / module).read_text with the resolved arguments. | encoding='utf-8'. Runs in test_teleop_routes_know_no_robot_implementation. | (API_DIR / module).read_text |
| 226 | offenders = [] | Assignment / annotation | Updates offenders from []. | Evaluated in test_teleop_routes_know_no_robot_implementation; state changes may affect later calls. | offenders |
| 227 | for node in ast.walk(tree): | Iteration | Binds node for members of ast.walk(tree). | Repeats the enclosed operations in test_teleop_routes_know_no_robot_implementation. | Loop body |
| 228 | if isinstance(node, (ast.Import, ast.ImportFrom)): | Conditional | Checks isinstance(node, (ast.Import, ast.ImportFrom)). | Only the matching branch executes in test_teleop_routes_know_no_robot_implementation. | Branch body |
| 229 | names = ([node.module or ""] if isinstance(node, ast.ImportFrom) else []) + [a.name for a in node.names] | Assignment / annotation | Updates names from ([node.module or ''] if isinstance(node, ast.ImportFrom) else []) + [a.name for a in node.names]. | Evaluated in test_teleop_routes_know_no_robot_implementation; state changes may affect later calls. | names |
| 230 | offenders += [f"{node.lineno}: imports {n}" for n in names | Assignment / annotation | Updates offenders from [f'{node.lineno}: imports {n}' for n in names if n.startswith('app.robots') or any((s.lower() in n.lower() for s in ROBOT_SPECIFIC))]. | Evaluated in test_teleop_routes_know_no_robot_implementation; state changes may affect later calls. | offenders |
| 231 | if n.startswith("app.robots") or any(s.lower() in n.lower() for s in ROBOT_SPECIFIC)] | Function or method call | Applies n.startswith to 'app.robots'. | Runs when test_teleop_routes_know_no_robot_implementation reaches the expression. | n.startswith |
| 232 | if isinstance(node, (ast.Name, ast.Attribute)): | Conditional | Checks isinstance(node, (ast.Name, ast.Attribute)). | Only the matching branch executes in test_teleop_routes_know_no_robot_implementation. | Branch body |
| 233 | ident = node.id if isinstance(node, ast.Name) else node.attr | Assignment / annotation | Updates ident from node.id if isinstance(node, ast.Name) else node.attr. | Evaluated in test_teleop_routes_know_no_robot_implementation; state changes may affect later calls. | ident |
| 234 | offenders += [f"{node.lineno}: uses {ident}" for s in ROBOT_SPECIFIC if s.lower() in ident.lower()] | Assignment / annotation | Updates offenders from [f'{node.lineno}: uses {ident}' for s in ROBOT_SPECIFIC if s.lower() in ident.lower()]. | Evaluated in test_teleop_routes_know_no_robot_implementation; state changes may affect later calls. | offenders |
| 235 | assert offenders == [] | Assertion | Checks offenders == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-668bb12cd965f8"></a>

#### 10.436 Booster_T2/dashboard/backend/tests/test_translator.py

- Package and format — · python · test/development. 119 lines.
- Role test translator — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/topic_cache.py](part_039.md#f-b98826b593a825), [Booster_T2/dashboard/backend/app/robots/booster_t2/translator.py](part_039.md#f-d55417454dfab9).
- Referenced by [Booster_T2/dashboard/backend/tests/test_health_status.py](part_046.md#f-90f1d07026abeb).
- Definitions msg L29, teleop L33, test_real_bridge_status_translates L39, test_never_received_is_stale_and_empty L48, test_stale_detection_uses_threshold L56, test_malformed_json_is_error_not_exception L63, test_unknown_application_state_maps_to_unknown L69, test_wrong_types_are_not_coerced L74, test_teleop_states L81, test_teleop_missing_required_fields_is_error L93, test_capabilities_mapping L98, test_locomotion_is_dry_run_when_teleop_node_live L108, test_capabilities_stale_and_missing L114.

**Original source with line numbers**

```python
    1  import json
    2  
    3  from app.models.status import ApplicationState, CapabilityState, TeleopState
    4  from app.robots.booster_t2.ros.topic_cache import CachedMessage
    5  from app.robots.booster_t2.translator import (
    6      translate_bridge_status,
    7      translate_capabilities,
    8      translate_teleop_status,
    9  )
   10  
   11  NOW = 1000.0
   12  
   13  # Exact output of test_ros_teleop_core (Section 35).
   14  REAL_TELEOP = (
   15      '{"valid":false,"deadman":true,"execute_requested":true,"watchdog_ok":false,'
   16      '"limits_ok":true,"finite":true,"stop_required":true,"dry_run_only":true,'
   17      '"command":{"vx":0,"vy":0,"vyaw":0},"reason":"WATCHDOG_TIMEOUT"}'
   18  )
   19  REAL_BRIDGE = (
   20      '{"initialized":true,"execution_enabled":false,"application_state":"ACTIVE",'
   21      '"backend_name":"ros2-bridge","operation_count":3}'
   22  )
   23  REAL_CAPS = (
   24      '{"read_only_state":true,"posture":false,"locomotion":false,"builtin_action":false,'
   25      '"head":false,"gripper":false,"dexterous_hand":false}'
   26  )
   27  
   28  
   29  def msg(raw: str, age_s: float = 0.0) -> CachedMessage:
   30      return CachedMessage(raw=raw, received_mono=NOW - age_s, received_wall_ms=1.0, count=1, rate_hz=None)
   31  
   32  
   33  def teleop(**overrides) -> CachedMessage:
   34      data = json.loads(REAL_TELEOP)
   35      data.update(overrides)
   36      return msg(json.dumps(data))
   37  
   38  
   39  def test_real_bridge_status_translates():
   40      status = translate_bridge_status(msg(REAL_BRIDGE), 2000, NOW)
   41      assert status.application_state == ApplicationState.ACTIVE
   42      assert status.execution_enabled is False
   43      assert status.operation_count == 3
   44      assert status.error is None
   45      assert status.freshness.stale is False
   46  
   47  
   48  def test_never_received_is_stale_and_empty():
   49      status = translate_bridge_status(None, 2000, NOW)
   50      assert status.freshness.received is False
   51      assert status.freshness.stale is True
   52      assert status.execution_enabled is None
   53      assert translate_teleop_status(None, 1000, NOW).state == TeleopState.UNAVAILABLE
   54  
   55  
   56  def test_stale_detection_uses_threshold():
   57      assert translate_bridge_status(msg(REAL_BRIDGE, 1.9), 2000, NOW).freshness.stale is False
   58      status = translate_bridge_status(msg(REAL_BRIDGE, 2.1), 2000, NOW)
   59      assert status.freshness.stale is True
   60      assert status.freshness.age_ms == 2100
   61  
   62  
   63  def test_malformed_json_is_error_not_exception():
   64      status = translate_bridge_status(msg("{not json"), 2000, NOW)
   65      assert status.error and "invalid JSON" in status.error
   66      assert translate_teleop_status(msg("[1,2]"), 1000, NOW).state == TeleopState.ERROR
   67  
   68  
   69  def test_unknown_application_state_maps_to_unknown():
   70      raw = REAL_BRIDGE.replace("ACTIVE", "WEIRD")
   71      assert translate_bridge_status(msg(raw), 2000, NOW).application_state == ApplicationState.UNKNOWN
   72  
   73  
   74  def test_wrong_types_are_not_coerced():
   75      raw = '{"initialized":"yes","execution_enabled":1,"application_state":"IDLE"}'
   76      status = translate_bridge_status(msg(raw), 2000, NOW)
   77      assert status.initialized is None
   78      assert status.execution_enabled is None
   79  
   80  
   81  def test_teleop_states():
   82      assert translate_teleop_status(teleop(), 1000, NOW).state == TeleopState.STOP_REQUIRED
   83      assert translate_teleop_status(teleop(reason="NO_COMMAND"), 1000, NOW).state == TeleopState.IDLE
   84      valid = teleop(valid=True, stop_required=False, reason="VALID_DRY_RUN",
   85                     command={"vx": 0.08, "vy": 0.0, "vyaw": 0.1})
   86      status = translate_teleop_status(valid, 1000, NOW)
   87      assert status.state == TeleopState.DRY_RUN
   88      assert status.command is not None and status.command.vx == 0.08
   89      stale = CachedMessage(raw=valid.raw, received_mono=NOW - 5, received_wall_ms=1, count=1, rate_hz=None)
   90      assert translate_teleop_status(stale, 1000, NOW).state == TeleopState.STALE
   91  
   92  
   93  def test_teleop_missing_required_fields_is_error():
   94      status = translate_teleop_status(msg('{"valid":true}'), 1000, NOW)
   95      assert status.state == TeleopState.ERROR
   96  
   97  
   98  def test_capabilities_mapping():
   99      tele = translate_teleop_status(None, 1000, NOW)
  100      caps = {c.key: c for c in translate_capabilities(msg(REAL_CAPS), tele, 2000, NOW)}
  101      assert caps["locomotion"].state == CapabilityState.UNAVAILABLE
  102      assert caps["head"].state == CapabilityState.UNAVAILABLE
  103      assert caps["arms"].state == CapabilityState.NOT_CONFIGURED
  104      assert caps["ai"].state == CapabilityState.NOT_CONFIGURED
  105      assert len(caps) == 11
  106  
  107  
  108  def test_locomotion_is_dry_run_when_teleop_node_live():
  109      tele = translate_teleop_status(teleop(), 1000, NOW)
  110      caps = {c.key: c for c in translate_capabilities(msg(REAL_CAPS), tele, 2000, NOW)}
  111      assert caps["locomotion"].state == CapabilityState.DRY_RUN
  112  
  113  
  114  def test_capabilities_stale_and_missing():
  115      tele = translate_teleop_status(None, 1000, NOW)
  116      stale = {c.key: c for c in translate_capabilities(msg(REAL_CAPS, 10), tele, 2000, NOW)}
  117      assert stale["head"].state == CapabilityState.STALE
  118      none = {c.key: c for c in translate_capabilities(None, tele, 2000, NOW)}
  119      assert none["head"].state == CapabilityState.UNAVAILABLE
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from app.models.status import ApplicationState, CapabilityState, TeleopState | Python import | from app.models.status import ApplicationState, CapabilityState, TeleopState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from app.robots.booster_t2.ros.topic_cache import CachedMessage | Python import | from app.robots.booster_t2.ros.topic_cache import CachedMessage | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from app.robots.booster_t2.translator import ( | Python import | from app.robots.booster_t2.translator import translate_bridge_status, translate_capabilities, translate_teleop_status | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | translate_bridge_status, | Statement / continuation | Contributes translate_bridge_status, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | translate_capabilities, | Statement / continuation | Contributes translate_capabilities, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | translate_teleop_status, | Statement / continuation | Contributes translate_teleop_status, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | NOW = 1000.0 | Assignment / annotation | Updates NOW from 1000.0. | Evaluated in module / file scope; state changes may affect later calls. | NOW |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | # Exact output of test_ros_teleop_core (Section 35). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | REAL_TELEOP = ( | Assignment / annotation | Updates REAL_TELEOP from '{"valid":false,"deadman":true,"execute_requested":true,"watchdog_ok":false,"limits_ok":true,"finite":true,"stop_required":true,"dry_run_only":true,"command":{…. | Evaluated in module / file scope; state changes may affect later calls. | REAL_TELEOP |
| 15 | '{"valid":false,"deadman":true,"execute_requested":true,"watchdog_ok":false,' | Statement / continuation | Contributes '{"valid":false,"deadman":true,"execute_requested":true,"watchdog_ok":false,' to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | '"limits_ok":true,"finite":true,"stop_required":true,"dry_run_only":true,' | Statement / continuation | Contributes '"limits_ok":true,"finite":true,"stop_required":true,"dry_run_only":true,' to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | '"command":{"vx":0,"vy":0,"vyaw":0},"reason":"WATCHDOG_TIMEOUT"}' | Statement / continuation | Contributes '"command":{"vx":0,"vy":0,"vyaw":0},"reason":"WATCHDOG_TIMEOUT"}' to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | REAL_BRIDGE = ( | Assignment / annotation | Updates REAL_BRIDGE from '{"initialized":true,"execution_enabled":false,"application_state":"ACTIVE","backend_name":"ros2-bridge","operation_count":3}'. | Evaluated in module / file scope; state changes may affect later calls. | REAL_BRIDGE |
| 20 | '{"initialized":true,"execution_enabled":false,"application_state":"ACTIVE",' | Statement / continuation | Contributes '{"initialized":true,"execution_enabled":false,"application_state":"ACTIVE",' to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | '"backend_name":"ros2-bridge","operation_count":3}' | Statement / continuation | Contributes '"backend_name":"ros2-bridge","operation_count":3}' to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | REAL_CAPS = ( | Assignment / annotation | Updates REAL_CAPS from '{"read_only_state":true,"posture":false,"locomotion":false,"builtin_action":false,"head":false,"gripper":false,"dexterous_hand":false}'. | Evaluated in module / file scope; state changes may affect later calls. | REAL_CAPS |
| 24 | '{"read_only_state":true,"posture":false,"locomotion":false,"builtin_action":false,' | Statement / continuation | Contributes '{"read_only_state":true,"posture":false,"locomotion":false,"builtin_action":false,' to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | '"head":false,"gripper":false,"dexterous_hand":false}' | Statement / continuation | Contributes '"head":false,"gripper":false,"dexterous_hand":false}' to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | def msg(raw: str, age_s: float = 0.0) -&gt; CachedMessage: | Function definition | Binds msg with arguments raw: str, age_s: float=0.0 . | Defines the callable during module or class initialization; body runs on invocation. | msg |
| 30 | return CachedMessage(raw=raw, received_mono=NOW - age_s, received_wall_ms=1.0, count=1, rate_hz=None) | Return | Exits with CachedMessage(raw=raw, received_mono=NOW - age_s, received_wall_ms=1.0, count=1, rate_hz=None). | Control and any result return to the caller. | Caller |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | def teleop(**overrides) -&gt; CachedMessage: | Function definition | Binds teleop with arguments **overrides . | Defines the callable during module or class initialization; body runs on invocation. | teleop |
| 34 | data = json.loads(REAL_TELEOP) | Assignment / annotation | Updates data from json.loads(REAL_TELEOP). | Evaluated in teleop; state changes may affect later calls. | data |
| 35 | data.update(overrides) | Function or method call | Applies data.update to overrides. | Runs when teleop reaches the expression. | data.update |
| 36 | return msg(json.dumps(data)) | Return | Exits with msg(json.dumps(data)). | Control and any result return to the caller. | Caller |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | def test_real_bridge_status_translates(): | Function definition | Binds test_real_bridge_status_translates with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_real_bridge_status_translates |
| 40 | status = translate_bridge_status(msg(REAL_BRIDGE), 2000, NOW) | Assignment / annotation | Updates status from translate_bridge_status(msg(REAL_BRIDGE), 2000, NOW). | Evaluated in test_real_bridge_status_translates; state changes may affect later calls. | status |
| 41 | assert status.application_state == ApplicationState.ACTIVE | Assertion | Checks status.application_state == ApplicationState.ACTIVE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 42 | assert status.execution_enabled is False | Assertion | Checks status.execution_enabled is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 43 | assert status.operation_count == 3 | Assertion | Checks status.operation_count == 3. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 44 | assert status.error is None | Assertion | Checks status.error is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 45 | assert status.freshness.stale is False | Assertion | Checks status.freshness.stale is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | def test_never_received_is_stale_and_empty(): | Function definition | Binds test_never_received_is_stale_and_empty with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_never_received_is_stale_and_empty |
| 49 | status = translate_bridge_status(None, 2000, NOW) | Assignment / annotation | Updates status from translate_bridge_status(None, 2000, NOW). | Evaluated in test_never_received_is_stale_and_empty; state changes may affect later calls. | status |
| 50 | assert status.freshness.received is False | Assertion | Checks status.freshness.received is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 51 | assert status.freshness.stale is True | Assertion | Checks status.freshness.stale is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 52 | assert status.execution_enabled is None | Assertion | Checks status.execution_enabled is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 53 | assert translate_teleop_status(None, 1000, NOW).state == TeleopState.UNAVAILABLE | Assertion | Checks translate_teleop_status(None, 1000, NOW).state == TeleopState.UNAVAILABLE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | def test_stale_detection_uses_threshold(): | Function definition | Binds test_stale_detection_uses_threshold with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_stale_detection_uses_threshold |
| 57 | assert translate_bridge_status(msg(REAL_BRIDGE, 1.9), 2000, NOW).freshness.stale is False | Assertion | Checks translate_bridge_status(msg(REAL_BRIDGE, 1.9), 2000, NOW).freshness.stale is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 58 | status = translate_bridge_status(msg(REAL_BRIDGE, 2.1), 2000, NOW) | Assignment / annotation | Updates status from translate_bridge_status(msg(REAL_BRIDGE, 2.1), 2000, NOW). | Evaluated in test_stale_detection_uses_threshold; state changes may affect later calls. | status |
| 59 | assert status.freshness.stale is True | Assertion | Checks status.freshness.stale is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 60 | assert status.freshness.age_ms == 2100 | Assertion | Checks status.freshness.age_ms == 2100. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | def test_malformed_json_is_error_not_exception(): | Function definition | Binds test_malformed_json_is_error_not_exception with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_malformed_json_is_error_not_exception |
| 64 | status = translate_bridge_status(msg("{not json"), 2000, NOW) | Assignment / annotation | Updates status from translate_bridge_status(msg('{not json'), 2000, NOW). | Evaluated in test_malformed_json_is_error_not_exception; state changes may affect later calls. | status |
| 65 | assert status.error and "invalid JSON" in status.error | Assertion | Checks status.error and 'invalid JSON' in status.error. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 66 | assert translate_teleop_status(msg("[1,2]"), 1000, NOW).state == TeleopState.ERROR | Assertion | Checks translate_teleop_status(msg('[1,2]'), 1000, NOW).state == TeleopState.ERROR. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | def test_unknown_application_state_maps_to_unknown(): | Function definition | Binds test_unknown_application_state_maps_to_unknown with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unknown_application_state_maps_to_unknown |
| 70 | raw = REAL_BRIDGE.replace("ACTIVE", "WEIRD") | Assignment / annotation | Updates raw from REAL_BRIDGE.replace('ACTIVE', 'WEIRD'). | Evaluated in test_unknown_application_state_maps_to_unknown; state changes may affect later calls. | raw |
| 71 | assert translate_bridge_status(msg(raw), 2000, NOW).application_state == ApplicationState.UNKNOWN | Assertion | Checks translate_bridge_status(msg(raw), 2000, NOW).application_state == ApplicationState.UNKNOWN. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | def test_wrong_types_are_not_coerced(): | Function definition | Binds test_wrong_types_are_not_coerced with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_wrong_types_are_not_coerced |
| 75 | raw = '{"initialized":"yes","execution_enabled":1,"application_state":"IDLE"}' | Assignment / annotation | Updates raw from '{"initialized":"yes","execution_enabled":1,"application_state":"IDLE"}'. | Evaluated in test_wrong_types_are_not_coerced; state changes may affect later calls. | raw |
| 76 | status = translate_bridge_status(msg(raw), 2000, NOW) | Assignment / annotation | Updates status from translate_bridge_status(msg(raw), 2000, NOW). | Evaluated in test_wrong_types_are_not_coerced; state changes may affect later calls. | status |
| 77 | assert status.initialized is None | Assertion | Checks status.initialized is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 78 | assert status.execution_enabled is None | Assertion | Checks status.execution_enabled is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | def test_teleop_states(): | Function definition | Binds test_teleop_states with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_teleop_states |
| 82 | assert translate_teleop_status(teleop(), 1000, NOW).state == TeleopState.STOP_REQUIRED | Assertion | Checks translate_teleop_status(teleop(), 1000, NOW).state == TeleopState.STOP_REQUIRED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 83 | assert translate_teleop_status(teleop(reason="NO_COMMAND"), 1000, NOW).state == TeleopState.IDLE | Assertion | Checks translate_teleop_status(teleop(reason='NO_COMMAND'), 1000, NOW).state == TeleopState.IDLE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 84 | valid = teleop(valid=True, stop_required=False, reason="VALID_DRY_RUN", | Assignment / annotation | Updates valid from teleop(valid=True, stop_required=False, reason='VALID_DRY_RUN', command={'vx': 0.08, 'vy': 0.0, 'vyaw': 0.1}). | Evaluated in test_teleop_states; state changes may affect later calls. | valid |
| 85 | command={"vx": 0.08, "vy": 0.0, "vyaw": 0.1}) | Statement / continuation | Contributes command={"vx": 0.08, "vy": 0.0, "vyaw": 0.1}) to the surrounding expression, declaration or configuration. | Interpreted in test_teleop_states; effects depend on adjacent lines. | Enclosing construct |
| 86 | status = translate_teleop_status(valid, 1000, NOW) | Assignment / annotation | Updates status from translate_teleop_status(valid, 1000, NOW). | Evaluated in test_teleop_states; state changes may affect later calls. | status |
| 87 | assert status.state == TeleopState.DRY_RUN | Assertion | Checks status.state == TeleopState.DRY_RUN. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 88 | assert status.command is not None and status.command.vx == 0.08 | Assertion | Checks status.command is not None and status.command.vx == 0.08. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 89 | stale = CachedMessage(raw=valid.raw, received_mono=NOW - 5, received_wall_ms=1, count=1, rate_hz=None) | Assignment / annotation | Updates stale from CachedMessage(raw=valid.raw, received_mono=NOW - 5, received_wall_ms=1, count=1, rate_hz=None). | Evaluated in test_teleop_states; state changes may affect later calls. | stale |
| 90 | assert translate_teleop_status(stale, 1000, NOW).state == TeleopState.STALE | Assertion | Checks translate_teleop_status(stale, 1000, NOW).state == TeleopState.STALE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | def test_teleop_missing_required_fields_is_error(): | Function definition | Binds test_teleop_missing_required_fields_is_error with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_teleop_missing_required_fields_is_error |
| 94 | status = translate_teleop_status(msg('{"valid":true}'), 1000, NOW) | Assignment / annotation | Updates status from translate_teleop_status(msg('{"valid":true}'), 1000, NOW). | Evaluated in test_teleop_missing_required_fields_is_error; state changes may affect later calls. | status |
| 95 | assert status.state == TeleopState.ERROR | Assertion | Checks status.state == TeleopState.ERROR. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | def test_capabilities_mapping(): | Function definition | Binds test_capabilities_mapping with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_capabilities_mapping |
| 99 | tele = translate_teleop_status(None, 1000, NOW) | Assignment / annotation | Updates tele from translate_teleop_status(None, 1000, NOW). | Evaluated in test_capabilities_mapping; state changes may affect later calls. | tele |
| 100 | caps = {c.key: c for c in translate_capabilities(msg(REAL_CAPS), tele, 2000, NOW)} | Assignment / annotation | Updates caps from {c.key: c for c in translate_capabilities(msg(REAL_CAPS), tele, 2000, NOW)}. | Evaluated in test_capabilities_mapping; state changes may affect later calls. | caps |
| 101 | assert caps["locomotion"].state == CapabilityState.UNAVAILABLE | Assertion | Checks caps['locomotion'].state == CapabilityState.UNAVAILABLE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 102 | assert caps["head"].state == CapabilityState.UNAVAILABLE | Assertion | Checks caps['head'].state == CapabilityState.UNAVAILABLE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 103 | assert caps["arms"].state == CapabilityState.NOT_CONFIGURED | Assertion | Checks caps['arms'].state == CapabilityState.NOT_CONFIGURED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 104 | assert caps["ai"].state == CapabilityState.NOT_CONFIGURED | Assertion | Checks caps['ai'].state == CapabilityState.NOT_CONFIGURED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 105 | assert len(caps) == 11 | Assertion | Checks len(caps) == 11. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | def test_locomotion_is_dry_run_when_teleop_node_live(): | Function definition | Binds test_locomotion_is_dry_run_when_teleop_node_live with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_locomotion_is_dry_run_when_teleop_node_live |
| 109 | tele = translate_teleop_status(teleop(), 1000, NOW) | Assignment / annotation | Updates tele from translate_teleop_status(teleop(), 1000, NOW). | Evaluated in test_locomotion_is_dry_run_when_teleop_node_live; state changes may affect later calls. | tele |
| 110 | caps = {c.key: c for c in translate_capabilities(msg(REAL_CAPS), tele, 2000, NOW)} | Assignment / annotation | Updates caps from {c.key: c for c in translate_capabilities(msg(REAL_CAPS), tele, 2000, NOW)}. | Evaluated in test_locomotion_is_dry_run_when_teleop_node_live; state changes may affect later calls. | caps |
| 111 | assert caps["locomotion"].state == CapabilityState.DRY_RUN | Assertion | Checks caps['locomotion'].state == CapabilityState.DRY_RUN. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | def test_capabilities_stale_and_missing(): | Function definition | Binds test_capabilities_stale_and_missing with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_capabilities_stale_and_missing |
| 115 | tele = translate_teleop_status(None, 1000, NOW) | Assignment / annotation | Updates tele from translate_teleop_status(None, 1000, NOW). | Evaluated in test_capabilities_stale_and_missing; state changes may affect later calls. | tele |
| 116 | stale = {c.key: c for c in translate_capabilities(msg(REAL_CAPS, 10), tele, 2000, NOW)} | Assignment / annotation | Updates stale from {c.key: c for c in translate_capabilities(msg(REAL_CAPS, 10), tele, 2000, NOW)}. | Evaluated in test_capabilities_stale_and_missing; state changes may affect later calls. | stale |
| 117 | assert stale["head"].state == CapabilityState.STALE | Assertion | Checks stale['head'].state == CapabilityState.STALE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 118 | none = {c.key: c for c in translate_capabilities(None, tele, 2000, NOW)} | Assignment / annotation | Updates none from {c.key: c for c in translate_capabilities(None, tele, 2000, NOW)}. | Evaluated in test_capabilities_stale_and_missing; state changes may affect later calls. | none |
| 119 | assert none["head"].state == CapabilityState.UNAVAILABLE | Assertion | Checks none['head'].state == CapabilityState.UNAVAILABLE. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-1fb4642e4e0ae4"></a>

#### 10.437 Booster_T2/dashboard/backend/tests/test_unitree_motion_path.py

- Package and format — · python · test/development. 258 lines.
- Role Stage 19: Unitree R1 high-level motions through R1CommandManager..
- Entry Python import / console entry point if registered.
- References [Booster_T2/assets/booster_assets/src/booster_assets/motions.py](part_035.md#f-d4ef62dd9e85c9), [Booster_T2/dashboard/backend/app/api/errors.py](part_035.md#f-73a6e8251fb8f0), [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/models/motions.py](part_036.md#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/dashboard/backend/app/services/motion_requests.py](part_042.md#f-09e0493dae1dcc), [Booster_T2/dashboard/backend/app/services/robot_scope.py](part_042.md#f-d3f2db56d45a43), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/test_common_api.py](part_045.md#f-1fb83a98629850), [Booster_T2/dashboard/backend/tests/unitree_sim_driver.py](#f-a59a030a5af76c), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](part_002.md#f-a4a34ea45a117d).
- Referenced by No incoming static filename match.
- Definitions drive L46, states L53, _execute_dispatch L60, test_every_action_is_a_real_r1_command_with_real_arguments L74, test_fsm_and_task_ids_match_the_unitree_catalogs L85, test_outcome_mapping_relies_on_the_real_messages L95, test_r1robot_start_is_a_robot_command_and_never_a_lifecycle_call L100, test_dashboard_unitree_code_imports_no_sdk_and_simulation_writes_no_audit L111, test_protected_and_ordinary_actions L124, test_catalog_status_and_dry_runs_load_nothing_from_the_unitree_project L137, test_simulation_runs_the_real_command_manager_with_a_simulated_rpc_only L159, test_session_prerequisites_are_the_real_execution_gate L176, test_the_real_posture_policy_decides_transitions L184, test_rpc_failures_are_never_shown_as_success L191, test_protected_and_physical_requests_never_reach_the_chain L197, test_common_service_dry_run_and_identity_for_unitree L207, test_default_process_validates_unitree_but_refuses_its_movement L223, test_unitree_catalog_is_unknown_to_booster_and_vice_versa L245, test_only_catalog_ids_are_accepted_never_vendor_or_alias_names L250.

**Original source with line numbers**

```python
    1  """Stage 19: Unitree R1 high-level motions through R1CommandManager.
    2  
    3  * Contract: the dashboard catalog against the REAL Unitree source (AST and
    4    config files, no import): command names, keyword arguments, FSM / task ids,
    5    gate and RPC-error messages, R1Robot.start() being a robot command.
    6  * Simulation: the REAL R1CommandManager -> R1LocoClient chain with a
    7    simulated RPC, run in a fresh interpreter with DDS initialization and
    8    R1Robot construction forbidden (tests/unitree_sim_driver.py).
    9  * Laziness, guards, isolation in-process (nothing from the Unitree project
   10    is imported here).
   11  """
   12  
   13  from __future__ import annotations
   14  
   15  import ast
   16  import json
   17  import subprocess
   18  import sys
   19  from pathlib import Path
   20  
   21  import pytest
   22  from fastapi.testclient import TestClient
   23  
   24  from app.config.settings import Settings
   25  from app.main import create_app
   26  from app.models.motions import MotionMode, MotionRequestBody
   27  from app.robots.booster_t2 import BoosterT2Adapter
   28  from app.robots.booster_t2.actions import load_action_package
   29  from app.robots.paths import AdapterContext
   30  from app.robots.registry import RobotRegistry
   31  from app.robots.unitree_r1 import UnitreeR1Adapter, UnitreeR1RuntimeConfig
   32  from app.robots.unitree_r1.motions import BY_ID, CATALOG
   33  from app.services.log_service import LogService
   34  from app.services.motion_requests import MotionRequests
   35  from app.services.errors import ApiProblem
   36  from app.services.robot_scope import RobotScope
   37  from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry
   38  from tests.test_common_api import _error, _no_unitree_runtime
   39  
   40  BACKEND = Path(__file__).resolve().parents[1]
   41  APP = BACKEND / "app"
   42  UNITREE_SRC = UnitreeR1RuntimeConfig().source_dir / "unitree_r1"
   43  UNITREE_CONFIG = UnitreeR1RuntimeConfig().workspace / "config"
   44  
   45  
   46  def drive(**spec) -> dict:
   47      out = subprocess.run([sys.executable, "-m", "tests.unitree_sim_driver", json.dumps(spec)],
   48                           capture_output=True, text=True, cwd=BACKEND, timeout=120)
   49      assert out.returncode == 0, out.stderr[-2000:]
   50      return json.loads(out.stdout)
   51  
   52  
   53  def states(result: dict) -> list:
   54      return [r.get("state") or r.get("error") for r in result["results"]]
   55  
   56  
   57  # ---- contract against the real Unitree source -----------------------------------------------------
   58  
   59  
   60  def _execute_dispatch() -> dict[str, set[str]]:
   61      """command name -> keyword names the real R1CommandManager.execute() reads."""
   62      tree = ast.parse((UNITREE_SRC / "command_manager.py").read_text())
   63      execute = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "execute")
   64      table: dict[str, set[str]] = {}
   65      for node in ast.walk(execute):
   66          if isinstance(node, ast.If) and isinstance(node.test, ast.Compare) and isinstance(node.test.comparators[0], ast.Constant):
   67              name = node.test.comparators[0].value
   68              keys = {c.value for n in ast.walk(node) for c in ast.walk(n) if isinstance(n, (ast.Subscript, ast.Call))
   69                      and isinstance(c, ast.Constant) and isinstance(c.value, str) and c.value != name}
   70              table[name] = keys
   71      return table
   72  
   73  
   74  def test_every_action_is_a_real_r1_command_with_real_arguments():
   75      table = _execute_dispatch()
   76      assert {"damp", "stance", "start", "lie_to_stand", "stand_to_lie", "zero_torque", "move", "set_velocity",
   77              "stop_motion", "wave_hand", "shake_hand"} == set(table)
   78      for action in CATALOG:
   79          assert action.command in table, action.id
   80          assert set(action.kwargs) <= table[action.command], action.id
   81      # Locomotion belongs to teleop: not a motion here.
   82      assert not {"move", "set_velocity", "stop_motion"} & {a.command for a in CATALOG}
   83  
   84  
   85  def test_fsm_and_task_ids_match_the_unitree_catalogs():
   86      fsm = json.loads((UNITREE_CONFIG / "r1_fsm_catalog.json").read_text())
   87      tasks = json.loads((UNITREE_CONFIG / "r1_task_catalog.json").read_text())
   88      for action in CATALOG:
   89          if "fsm_id" in action.vendor:
   90              assert fsm[str(action.vendor["fsm_id"])]["name"] == action.vendor["fsm_name"], action.id
   91          else:
   92              assert tasks[str(action.vendor["task_id"])]["name"] == action.vendor["task_name"], action.id
   93  
   94  
   95  def test_outcome_mapping_relies_on_the_real_messages():
   96      assert 'Robot command blocked: "' in (UNITREE_SRC / "arming_policy.py").read_text().replace("\n", "").replace("  ", "")
   97      assert "failed with Unitree RPC code" in (UNITREE_SRC / "loco_client.py").read_text()
   98  
   99  
  100  def test_r1robot_start_is_a_robot_command_and_never_a_lifecycle_call():
  101      tree = ast.parse((UNITREE_SRC / "robot.py").read_text())
  102      start = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "start")
  103      assert ast.unparse(start.body[-1]) == "return self.command.start()"
  104      for path in sorted((APP / "robots" / "unitree_r1").glob("*.py")):
  105          for node in ast.walk(ast.parse(path.read_text())):
  106              if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "start":
  107                  owner = ast.unparse(node.func.value)
  108                  assert owner not in ("runtime", "self._runtime", "robot", "self.runtime"), (path.name, owner)
  109  
  110  
  111  def test_dashboard_unitree_code_imports_no_sdk_and_simulation_writes_no_audit():
  112      for path in sorted((APP / "robots" / "unitree_r1").glob("*.py")):
  113          imports = "".join(ast.unparse(n) for n in ast.walk(ast.parse(path.read_text())) if isinstance(n, (ast.Import, ast.ImportFrom)))
  114          assert "unitree_sdk2py" not in imports, path
  115      # The simulation builds the plain R1LocoClient: no audit session file in the Unitree project.
  116      for name in ("simulation.py", "motions.py"):
  117          code = (APP / "robots" / "unitree_r1" / name).read_text()
  118          assert "R1AuditedLocoClient" not in code and "audited_loco_client" not in code and "R1Robot(" not in code, name
  119  
  120  
  121  # ---- catalog and laziness ----------------------------------------------------------------------------
  122  
  123  
  124  def test_protected_and_ordinary_actions():
  125      assert {a.id for a in CATALOG if a.protected} == {"zero_torque", "damp", "stand_to_lie"}
  126      adapter = UnitreeR1Adapter()
  127      adapter.bind(AdapterContext(settings=Settings(), logs=LogService(10), active=FixedActiveRegistry("unitree_r1")))
  128      catalog = adapter.paths.motions.catalog()
  129      modes = {a.id: a.modes for a in catalog.actions}
  130      assert all(modes[a] == ["dry_run"] for a in ("zero_torque", "damp", "stand_to_lie"))
  131      assert all(modes[a] == ["dry_run", "simulate"] for a in ("stance", "start", "wave_hand_continuous", "shake_hand_stage_2"))
  132      assert catalog.execution.physical_execution is False and catalog.execution.cancel is False
  133      assert catalog.robot_id == "unitree_r1" and {c.key for c in catalog.categories} == {"posture", "gesture"}
  134      assert catalog.actions[0].extensions == {"command": "zero_torque", "fsm_id": 0, "fsm_name": "ZeroTorque"}
  135  
  136  
  137  def test_catalog_status_and_dry_runs_load_nothing_from_the_unitree_project():
  138      code = (
  139          "import sys; sys.path.insert(0, %r)\n"
  140          "from app.config.settings import Settings\n"
  141          "from app.models.motions import MotionMode\n"
  142          "from app.robots.paths import AdapterContext\n"
  143          "from app.robots.unitree_r1 import UnitreeR1Adapter\n"
  144          "from app.services.log_service import LogService\n"
  145          "from tests.unitree_sim_driver import UnitreeActive\n"
  146          "a = UnitreeR1Adapter(); a.bind(AdapterContext(settings=Settings(), logs=LogService(10), active=UnitreeActive()))\n"
  147          "m = a.paths.motions; m.catalog(); m.prerequisites(); m.log()\n"
  148          "r = m.request('stance', MotionMode.DRY_RUN, request_id='d1')\n"
  149          "print(r.state.value, sorted({x.split('.')[0] for x in sys.modules} & {'unitree_r1', 'unitree_sdk2py', 'cyclonedds'}))"
  150          % str(BACKEND)
  151      )
  152      out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, cwd=BACKEND, check=True).stdout
  153      assert out.strip() == "VALIDATED []"
  154  
  155  
  156  # ---- the real R1 chain in simulation (fresh interpreters) ---------------------------------------------
  157  
  158  
  159  def test_simulation_runs_the_real_command_manager_with_a_simulated_rpc_only():
  160      result = drive(session="armed", posture="DAMP", requests=[["stance", "simulate"], ["start", "simulate"],
  161                                                                ["wave_hand_continuous", "simulate"], ["shake_hand_stage_2", "simulate"]])
  162      assert result["loaded_before"] == []  # nothing loaded until the first simulated request
  163      assert result["manager_class"] == "unitree_r1.command_manager.R1CommandManager"
  164      assert result["client_class"] == "R1LocoClient"  # the real client (not audited: no log file)
  165      assert states(result) == ["ACKNOWLEDGED"] * 4
  166      assert result["rpc_calls"] == [["SetFsmId", [4]], ["SetFsmId", [811]], ["SetTaskId", [1]], ["SetTaskId", [2]]]
  167      assert result["status"]["accepted_posture"] == "STARTED" and result["status"]["last_command"] == "shake_hand"
  168      assert all(r["physical"] is False and r["backend"] == "simulation" for r in result["results"])
  169  
  170  
  171  @pytest.mark.parametrize("session,message", [
  172      ("disabled", "enable_commands=False"),
  173      ("enabled", "DISARMED"),
  174      ("initialized", "DISARMED"),
  175  ])
  176  def test_session_prerequisites_are_the_real_execution_gate(session, message):
  177      result = drive(session=session, posture="DAMP", requests=[["stance", "simulate"]])
  178      assert states(result) == ["REJECTED"] and message in result["results"][0]["message"]
  179      assert result["rpc_calls"] == []  # the gate refused before any RPC
  180      prereq = dict((n, ok) for n, ok in result["prerequisites"])
  181      assert prereq["Armed"] is False
  182  
  183  
  184  def test_the_real_posture_policy_decides_transitions():
  185      result = drive(session="armed", posture="UNKNOWN", requests=[["stance", "simulate"], ["lie_to_stand", "simulate"]])
  186      assert states(result) == ["REJECTED", "REJECTED"]  # from UNKNOWN only damp / zero_torque are allowed
  187      assert "refused by the R1 policy" in result["results"][0]["message"] and result["rpc_calls"] == []
  188  
  189  
  190  @pytest.mark.parametrize("scenario,state", [("rpc_error", "FAILED"), ("timeout", "UNCONFIRMED"), ("exception", "UNCONFIRMED")])
  191  def test_rpc_failures_are_never_shown_as_success(scenario, state):
  192      result = drive(session="armed", posture="DAMP", scenario=scenario, requests=[["stance", "simulate"]])
  193      assert states(result) == [state]
  194      assert result["status"]["accepted_posture"] == "DAMP"  # the real client commits nothing on failure
  195  
  196  
  197  def test_protected_and_physical_requests_never_reach_the_chain():
  198      result = drive(session="armed", posture="STANCE", requests=[["damp", "simulate"], ["zero_torque", "simulate"],
  199                                                                  ["stand_to_lie", "simulate"], ["stance", "physical"]])
  200      assert [r["details"]["reason"] for r in result["results"]] == ["protected"] * 3 + ["physical_execution_disabled"]
  201      assert result["rpc_calls"] == [] and result["manager_class"] is None
  202  
  203  
  204  # ---- through the common service and HTTP -----------------------------------------------------------------
  205  
  206  
  207  def test_common_service_dry_run_and_identity_for_unitree():
  208      registry = FixedActiveRegistry("unitree_r1", adapters=[BoosterT2Adapter(), UnitreeR1Adapter()])
  209      for adapter in registry.adapters():
  210          adapter.bind(AdapterContext(settings=Settings(), logs=LogService(10), active=registry))
  211      service = MotionRequests(RobotScope(registry))
  212      body = MotionRequestBody(mode=MotionMode.DRY_RUN, request_id="u-1")
  213      first = service.request("unitree_r1", "stance", body)
  214      assert first.state.value == "VALIDATED" and first.robot_id == "unitree_r1"
  215      assert service.request("unitree_r1", "stance", body).seq == first.seq  # same id: same request
  216      with pytest.raises(ApiProblem) as conflict:
  217          service.request("unitree_r1", "start", body)  # same id, other action
  218      assert conflict.value.code.value == "REQUEST_ID_CONFLICT"
  219      assert service.status("unitree_r1").last.request_id == "u-1"
  220      assert [r.request_id for r in service.log("unitree_r1")] == ["u-1"]
  221  
  222  
  223  def test_default_process_validates_unitree_but_refuses_its_movement():
  224      """Booster owns this process's runtime: a selected Unitree has no running runtime. Software modes need none
  225      (Stage 21); physical (movement) is refused. Simulation is tested in a fresh interpreter (it loads the R1 chain)."""
  226      sim_backend = load_action_package().MockActionBackend()
  227      booster = BoosterT2Adapter(action_port_factory=lambda: load_action_package().create_port(simulation=sim_backend))
  228      app = create_app(Settings(mock_mode=False), feed=FakeRosFeed(), run_background=False,
  229                       registry=RobotRegistry([booster, UnitreeR1Adapter()]))
  230      with TestClient(app, **LOCAL) as client:
  231          assert client.post("/api/robots/active/unitree_r1").status_code == 200
  232          catalog = client.get("/api/robots/unitree_r1/motions/catalog").json()
  233          assert catalog["robot_id"] == "unitree_r1" and len(catalog["actions"]) == len(CATALOG)
  234          assert client.post("/api/robots/unitree_r1/motions/stance/request", json={"mode": "dry_run"}).json()["state"] == "VALIDATED"
  235          detail = _error(client.post("/api/robots/unitree_r1/motions/stance/request", json={"mode": "physical"}), "RUNTIME_UNAVAILABLE")
  236          assert detail["details"]["reason"] == "runtime_unavailable"
  237          # Booster's requests are refused while Unitree is selected, and never reach Unitree.
  238          _error(client.post("/api/robots/booster_t2/motions/wave_hand/request", json={"mode": "simulate"}), "ROBOT_COMMAND_TARGET_MISMATCH")
  239          health = client.get("/api/robots/unitree_r1/health").json()
  240          assert next(c for c in health["capabilities"] if c["key"] == "motions")["support"] == "test_later"
  241          _no_unitree_runtime(client)
  242      assert sim_backend.starts == []
  243  
  244  
  245  def test_unitree_catalog_is_unknown_to_booster_and_vice_versa():
  246      assert not set(BY_ID) & set(load_action_package().APPROVED)
  247      assert "stance" not in load_action_package().APPROVED
  248  
  249  
  250  def test_only_catalog_ids_are_accepted_never_vendor_or_alias_names():
  251      from tests.unitree_sim_driver import UnitreeActive
  252  
  253      adapter = UnitreeR1Adapter()
  254      adapter.bind(AdapterContext(settings=Settings(), logs=LogService(10), active=UnitreeActive()))
  255      for name in ("SetFsmId", "Damp", "zero-torque", "stop", "move", "set_velocity", "initialize", "arm", "LowCmd", ""):
  256          with pytest.raises(ApiProblem) as refused:
  257              adapter.paths.motions.request(name, MotionMode.DRY_RUN, request_id="x")
  258          assert refused.value.code.value == "NOT_FOUND", name
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 19: Unitree R1 high-level motions through R1CommandManager. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | * Contract: the dashboard catalog against the REAL Unitree source (AST and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | config files, no import): command names, keyword arguments, FSM / task ids, | Statement / continuation | Contributes config files, no import): command names, keyword arguments, FSM / task ids, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | gate and RPC-error messages, R1Robot.start() being a robot command. | Statement / continuation | Contributes gate and RPC-error messages, R1Robot.start() being a robot command. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | * Simulation: the REAL R1CommandManager -&gt; R1LocoClient chain with a | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | simulated RPC, run in a fresh interpreter with DDS initialization and | Statement / continuation | Contributes simulated RPC, run in a fresh interpreter with DDS initialization and to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | R1Robot construction forbidden (tests/unitree_sim_driver.py). | Statement / continuation | Contributes R1Robot construction forbidden (tests/unitree_sim_driver.py). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | * Laziness, guards, isolation in-process (nothing from the Unitree project | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | is imported here). | Statement / continuation | Contributes is imported here). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | import subprocess | Python import | import subprocess | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.models.motions import MotionMode, MotionRequestBody | Python import | from app.models.motions import MotionMode, MotionRequestBody | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.robots.booster_t2.actions import load_action_package | Python import | from app.robots.booster_t2.actions import load_action_package | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from app.robots.paths import AdapterContext | Python import | from app.robots.paths import AdapterContext | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from app.robots.unitree_r1 import UnitreeR1Adapter, UnitreeR1RuntimeConfig | Python import | from app.robots.unitree_r1 import UnitreeR1Adapter, UnitreeR1RuntimeConfig | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from app.robots.unitree_r1.motions import BY_ID, CATALOG | Python import | from app.robots.unitree_r1.motions import BY_ID, CATALOG | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 | from app.services.motion_requests import MotionRequests | Python import | from app.services.motion_requests import MotionRequests | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 36 | from app.services.robot_scope import RobotScope | Python import | from app.services.robot_scope import RobotScope | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 37 | from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry | Python import | from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 38 | from tests.test_common_api import _error, _no_unitree_runtime | Python import | from tests.test_common_api import _error, _no_unitree_runtime | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | BACKEND = Path(__file__).resolve().parents[1] | Assignment / annotation | Updates BACKEND from Path(__file__).resolve().parents[1]. | Evaluated in module / file scope; state changes may affect later calls. | BACKEND |
| 41 | APP = BACKEND / "app" | Assignment / annotation | Updates APP from BACKEND / 'app'. | Evaluated in module / file scope; state changes may affect later calls. | APP |
| 42 | UNITREE_SRC = UnitreeR1RuntimeConfig().source_dir / "unitree_r1" | Assignment / annotation | Updates UNITREE_SRC from UnitreeR1RuntimeConfig().source_dir / 'unitree_r1'. | Evaluated in module / file scope; state changes may affect later calls. | UNITREE_SRC |
| 43 | UNITREE_CONFIG = UnitreeR1RuntimeConfig().workspace / "config" | Assignment / annotation | Updates UNITREE_CONFIG from UnitreeR1RuntimeConfig().workspace / 'config'. | Evaluated in module / file scope; state changes may affect later calls. | UNITREE_CONFIG |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | def drive(**spec) -&gt; dict: | Function definition | Binds drive with arguments **spec . | Defines the callable during module or class initialization; body runs on invocation. | drive |
| 47 | out = subprocess.run([sys.executable, "-m", "tests.unitree_sim_driver", json.dumps(spec)], | API call | Invokes subprocess.run with the resolved arguments. | [sys.executable, '-m', 'tests.unitree_sim_driver', json.dumps(spec)], capture_output=True, text=True, cwd=BACKEND, timeout=120. Runs in drive. | subprocess.run |
| 48 | capture_output=True, text=True, cwd=BACKEND, timeout=120) | Statement / continuation | Contributes capture_output=True, text=True, cwd=BACKEND, timeout=120) to the surrounding expression, declaration or configuration. | Interpreted in drive; effects depend on adjacent lines. | Enclosing construct |
| 49 | assert out.returncode == 0, out.stderr[-2000:] | Assertion | Checks out.returncode == 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 50 | return json.loads(out.stdout) | Return | Exits with json.loads(out.stdout). | Control and any result return to the caller. | Caller |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | def states(result: dict) -&gt; list: | Function definition | Binds states with arguments result: dict . | Defines the callable during module or class initialization; body runs on invocation. | states |
| 54 | return [r.get("state") or r.get("error") for r in result["results"]] | Return | Exits with [r.get('state') or r.get('error') for r in result['results']]. | Control and any result return to the caller. | Caller |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | # ---- contract against the real Unitree source ----------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | def _execute_dispatch() -&gt; dict[str, set[str]]: | Function definition | Binds _execute_dispatch with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | _execute_dispatch |
| 61 | """command name -&gt; keyword names the real R1CommandManager.execute() reads.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 62 | tree = ast.parse((UNITREE_SRC / "command_manager.py").read_text()) | API call | Invokes (UNITREE_SRC / 'command_manager.py').read_text with the resolved arguments. | (UNITREE_SRC / 'command_manager.py').read_text. Runs in _execute_dispatch. | (UNITREE_SRC / 'command_manager.py').read_text |
| 63 | execute = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "execute") | Assignment / annotation | Updates execute from next((n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == 'execute')). | Evaluated in _execute_dispatch; state changes may affect later calls. | execute |
| 64 | table: dict[str, set[str]] = {} | Assignment / annotation | Updates table from {}. | Evaluated in _execute_dispatch; state changes may affect later calls. | table |
| 65 | for node in ast.walk(execute): | Iteration | Binds node for members of ast.walk(execute). | Repeats the enclosed operations in _execute_dispatch. | Loop body |
| 66 | if isinstance(node, ast.If) and isinstance(node.test, ast.Compare) and isinstance(node.test.comparators[0], ast.Constant): | Conditional | Checks isinstance(node, ast.If) and isinstance(node.test, ast.Compare) and isinstance(node.test.comparators[0], ast.Constant). | Only the matching branch executes in _execute_dispatch. | Branch body |
| 67 | name = node.test.comparators[0].value | Assignment / annotation | Updates name from node.test.comparators[0].value. | Evaluated in _execute_dispatch; state changes may affect later calls. | name |
| 68 | keys = {c.value for n in ast.walk(node) for c in ast.walk(n) if isinstance(n, (ast.Subscript, ast.Call)) | Assignment / annotation | Updates keys from {c.value for n in ast.walk(node) for c in ast.walk(n) if isinstance(n, (ast.Subscript, ast.Call)) and isinstance(c, ast.Constant) and isinstance(c.value, str) …. | Evaluated in _execute_dispatch; state changes may affect later calls. | keys |
| 69 | and isinstance(c, ast.Constant) and isinstance(c.value, str) and c.value != name} | Function or method call | Applies isinstance to c, ast.Constant. | Runs when _execute_dispatch reaches the expression. | isinstance |
| 70 | table[name] = keys | Assignment / annotation | Updates table[name] from keys. | Evaluated in _execute_dispatch; state changes may affect later calls. | table[name] |
| 71 | return table | Return | Exits with table. | Control and any result return to the caller. | Caller |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | def test_every_action_is_a_real_r1_command_with_real_arguments(): | Function definition | Binds test_every_action_is_a_real_r1_command_with_real_arguments with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_every_action_is_a_real_r1_command_with_real_arguments |
| 75 | table = _execute_dispatch() | Assignment / annotation | Updates table from _execute_dispatch(). | Evaluated in test_every_action_is_a_real_r1_command_with_real_arguments; state changes may affect later calls. | table |
| 76 | assert {"damp", "stance", "start", "lie_to_stand", "stand_to_lie", "zero_torque", "move", "set_velocity", | Assertion | Checks {'damp', 'stance', 'start', 'lie_to_stand', 'stand_to_lie', 'zero_torque', 'move', 'set_velocity', 'stop_motion', 'wave_hand', 'shake_hand'} == set(t…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 77 | "stop_motion", "wave_hand", "shake_hand"} == set(table) | Function or method call | Applies set to table. | Runs when test_every_action_is_a_real_r1_command_with_real_arguments reaches the expression. | set |
| 78 | for action in CATALOG: | Iteration | Binds action for members of CATALOG. | Repeats the enclosed operations in test_every_action_is_a_real_r1_command_with_real_arguments. | Loop body |
| 79 | assert action.command in table, action.id | Assertion | Checks action.command in table. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 80 | assert set(action.kwargs) &lt;= table[action.command], action.id | Assertion | Checks set(action.kwargs) &lt;= table[action.command]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 81 | # Locomotion belongs to teleop: not a motion here. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 | assert not {"move", "set_velocity", "stop_motion"} & {a.command for a in CATALOG} | Assertion | Checks not {'move', 'set_velocity', 'stop_motion'} & {a.command for a in CATALOG}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | def test_fsm_and_task_ids_match_the_unitree_catalogs(): | Function definition | Binds test_fsm_and_task_ids_match_the_unitree_catalogs with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_fsm_and_task_ids_match_the_unitree_catalogs |
| 86 | fsm = json.loads((UNITREE_CONFIG / "r1_fsm_catalog.json").read_text()) | API call | Invokes (UNITREE_CONFIG / 'r1_fsm_catalog.json').read_text with the resolved arguments. | (UNITREE_CONFIG / 'r1_fsm_catalog.json').read_text. Runs in test_fsm_and_task_ids_match_the_unitree_catalogs. | (UNITREE_CONFIG / 'r1_fsm_catalog.json').read_text |
| 87 | tasks = json.loads((UNITREE_CONFIG / "r1_task_catalog.json").read_text()) | API call | Invokes (UNITREE_CONFIG / 'r1_task_catalog.json').read_text with the resolved arguments. | (UNITREE_CONFIG / 'r1_task_catalog.json').read_text. Runs in test_fsm_and_task_ids_match_the_unitree_catalogs. | (UNITREE_CONFIG / 'r1_task_catalog.json').read_text |
| 88 | for action in CATALOG: | Iteration | Binds action for members of CATALOG. | Repeats the enclosed operations in test_fsm_and_task_ids_match_the_unitree_catalogs. | Loop body |
| 89 | if "fsm_id" in action.vendor: | Conditional | Checks 'fsm_id' in action.vendor. | Only the matching branch executes in test_fsm_and_task_ids_match_the_unitree_catalogs. | Branch body |
| 90 | assert fsm[str(action.vendor["fsm_id"])]["name"] == action.vendor["fsm_name"], action.id | Assertion | Checks fsm[str(action.vendor['fsm_id'])]['name'] == action.vendor['fsm_name']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 91 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in test_fsm_and_task_ids_match_the_unitree_catalogs; effects depend on adjacent lines. | Enclosing construct |
| 92 | assert tasks[str(action.vendor["task_id"])]["name"] == action.vendor["task_name"], action.id | Assertion | Checks tasks[str(action.vendor['task_id'])]['name'] == action.vendor['task_name']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | def test_outcome_mapping_relies_on_the_real_messages(): | Function definition | Binds test_outcome_mapping_relies_on_the_real_messages with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_outcome_mapping_relies_on_the_real_messages |
| 96 | assert 'Robot command blocked: "' in (UNITREE_SRC / "arming_policy.py").read_text().replace("\\n", "").replace("  ", "") | API call | Invokes (UNITREE_SRC / 'arming_policy.py').read_text with the resolved arguments. | (UNITREE_SRC / 'arming_policy.py').read_text. Runs in test_outcome_mapping_relies_on_the_real_messages. | (UNITREE_SRC / 'arming_policy.py').read_text |
| 97 | assert "failed with Unitree RPC code" in (UNITREE_SRC / "loco_client.py").read_text() | API call | Invokes (UNITREE_SRC / 'loco_client.py').read_text with the resolved arguments. | (UNITREE_SRC / 'loco_client.py').read_text. Runs in test_outcome_mapping_relies_on_the_real_messages. | (UNITREE_SRC / 'loco_client.py').read_text |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | def test_r1robot_start_is_a_robot_command_and_never_a_lifecycle_call(): | Function definition | Binds test_r1robot_start_is_a_robot_command_and_never_a_lifecycle_call with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_r1robot_start_is_a_robot_command_and_never_a_lifecycle_call |
| 101 | tree = ast.parse((UNITREE_SRC / "robot.py").read_text()) | API call | Invokes (UNITREE_SRC / 'robot.py').read_text with the resolved arguments. | (UNITREE_SRC / 'robot.py').read_text. Runs in test_r1robot_start_is_a_robot_command_and_never_a_lifecycle_call. | (UNITREE_SRC / 'robot.py').read_text |
| 102 | start = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "start") | Assignment / annotation | Updates start from next((n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == 'start')). | Evaluated in test_r1robot_start_is_a_robot_command_and_never_a_lifecycle_call; state changes may affect later calls. | start |
| 103 | assert ast.unparse(start.body[-1]) == "return self.command.start()" | Assertion | Checks ast.unparse(start.body[-1]) == 'return self.command.start()'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 104 | for path in sorted((APP / "robots" / "unitree_r1").glob("*.py")): | Iteration | Binds path for members of sorted((APP / 'robots' / 'unitree_r1').glob('*.py')). | Repeats the enclosed operations in test_r1robot_start_is_a_robot_command_and_never_a_lifecycle_call. | Loop body |
| 105 | for node in ast.walk(ast.parse(path.read_text())): | API call | Invokes path.read_text with the resolved arguments. | path.read_text. Runs in test_r1robot_start_is_a_robot_command_and_never_a_lifecycle_call. | path.read_text |
| 106 | if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "start": | Conditional | Checks isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and (node.func.attr == 'start'). | Only the matching branch executes in test_r1robot_start_is_a_robot_command_and_never_a_lifecycle_call. | Branch body |
| 107 | owner = ast.unparse(node.func.value) | Assignment / annotation | Updates owner from ast.unparse(node.func.value). | Evaluated in test_r1robot_start_is_a_robot_command_and_never_a_lifecycle_call; state changes may affect later calls. | owner |
| 108 | assert owner not in ("runtime", "self._runtime", "robot", "self.runtime"), (path.name, owner) | Assertion | Checks owner not in ('runtime', 'self._runtime', 'robot', 'self.runtime'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | def test_dashboard_unitree_code_imports_no_sdk_and_simulation_writes_no_audit(): | Function definition | Binds test_dashboard_unitree_code_imports_no_sdk_and_simulation_writes_no_audit with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_dashboard_unitree_code_imports_no_sdk_and_simulation_writes_no_audit |
| 112 | for path in sorted((APP / "robots" / "unitree_r1").glob("*.py")): | Iteration | Binds path for members of sorted((APP / 'robots' / 'unitree_r1').glob('*.py')). | Repeats the enclosed operations in test_dashboard_unitree_code_imports_no_sdk_and_simulation_writes_no_audit. | Loop body |
| 113 | imports = "".join(ast.unparse(n) for n in ast.walk(ast.parse(path.read_text())) if isinstance(n, (ast.Import, ast.ImportFrom))) | API call | Invokes path.read_text with the resolved arguments. | path.read_text. Runs in test_dashboard_unitree_code_imports_no_sdk_and_simulation_writes_no_audit. | path.read_text |
| 114 | assert "unitree_sdk2py" not in imports, path | Assertion | Checks 'unitree_sdk2py' not in imports. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 115 | # The simulation builds the plain R1LocoClient: no audit session file in the Unitree project. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 116 | for name in ("simulation.py", "motions.py"): | Iteration | Binds name for members of ('simulation.py', 'motions.py'). | Repeats the enclosed operations in test_dashboard_unitree_code_imports_no_sdk_and_simulation_writes_no_audit. | Loop body |
| 117 | code = (APP / "robots" / "unitree_r1" / name).read_text() | API call | Invokes (APP / 'robots' / 'unitree_r1' / name).read_text with the resolved arguments. | (APP / 'robots' / 'unitree_r1' / name).read_text. Runs in test_dashboard_unitree_code_imports_no_sdk_and_simulation_writes_no_audit. | (APP / 'robots' / 'unitree_r1' / name).read_text |
| 118 | assert "R1AuditedLocoClient" not in code and "audited_loco_client" not in code and "R1Robot(" not in code, name | Assertion | Checks 'R1AuditedLocoClient' not in code and 'audited_loco_client' not in code and ('R1Robot(' not in code). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | # ---- catalog and laziness ---------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | def test_protected_and_ordinary_actions(): | Function definition | Binds test_protected_and_ordinary_actions with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_protected_and_ordinary_actions |
| 125 | assert {a.id for a in CATALOG if a.protected} == {"zero_torque", "damp", "stand_to_lie"} | Assertion | Checks {a.id for a in CATALOG if a.protected} == {'zero_torque', 'damp', 'stand_to_lie'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 126 | adapter = UnitreeR1Adapter() | Assignment / annotation | Updates adapter from UnitreeR1Adapter(). | Evaluated in test_protected_and_ordinary_actions; state changes may affect later calls. | adapter |
| 127 | adapter.bind(AdapterContext(settings=Settings(), logs=LogService(10), active=FixedActiveRegistry("unitree_r1"))) | Function or method call | Applies adapter.bind to AdapterContext(settings=Settings(), logs=LogService(10), active=FixedActiveRegistry('unitree_r1')). | Runs when test_protected_and_ordinary_actions reaches the expression. | adapter.bind |
| 128 | catalog = adapter.paths.motions.catalog() | Assignment / annotation | Updates catalog from adapter.paths.motions.catalog(). | Evaluated in test_protected_and_ordinary_actions; state changes may affect later calls. | catalog |
| 129 | modes = {a.id: a.modes for a in catalog.actions} | Assignment / annotation | Updates modes from {a.id: a.modes for a in catalog.actions}. | Evaluated in test_protected_and_ordinary_actions; state changes may affect later calls. | modes |
| 130 | assert all(modes[a] == ["dry_run"] for a in ("zero_torque", "damp", "stand_to_lie")) | Assertion | Checks all((modes[a] == ['dry_run'] for a in ('zero_torque', 'damp', 'stand_to_lie'))). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 131 | assert all(modes[a] == ["dry_run", "simulate"] for a in ("stance", "start", "wave_hand_continuous", "shake_hand_stage_2")) | Assertion | Checks all((modes[a] == ['dry_run', 'simulate'] for a in ('stance', 'start', 'wave_hand_continuous', 'shake_hand_stage_2'))). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 132 | assert catalog.execution.physical_execution is False and catalog.execution.cancel is False | Assertion | Checks catalog.execution.physical_execution is False and catalog.execution.cancel is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 133 | assert catalog.robot_id == "unitree_r1" and {c.key for c in catalog.categories} == {"posture", "gesture"} | Assertion | Checks catalog.robot_id == 'unitree_r1' and {c.key for c in catalog.categories} == {'posture', 'gesture'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 134 | assert catalog.actions[0].extensions == {"command": "zero_torque", "fsm_id": 0, "fsm_name": "ZeroTorque"} | Assertion | Checks catalog.actions[0].extensions == {'command': 'zero_torque', 'fsm_id': 0, 'fsm_name': 'ZeroTorque'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | def test_catalog_status_and_dry_runs_load_nothing_from_the_unitree_project(): | Function definition | Binds test_catalog_status_and_dry_runs_load_nothing_from_the_unitree_project with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_catalog_status_and_dry_runs_load_nothing_from_the_unitree_project |
| 138 | code = ( | Assignment / annotation | Updates code from "import sys; sys.path.insert(0, %r)\\nfrom app.config.settings import Settings\\nfrom app.models.motions import MotionMode\\nfrom app.robots.paths import AdapterC…. | Evaluated in test_catalog_status_and_dry_runs_load_nothing_from_the_unitree_project; state changes may affect later calls. | code |
| 139 | "import sys; sys.path.insert(0, %r)\\n" | Statement / continuation | Contributes "import sys; sys.path.insert(0, %r)\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_catalog_status_and_dry_runs_load_nothing_from_the_unitree_project; effects depend on adjacent lines. | Enclosing construct |
| 140 | "from app.config.settings import Settings\\n" | Statement / continuation | Contributes "from app.config.settings import Settings\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_catalog_status_and_dry_runs_load_nothing_from_the_unitree_project; effects depend on adjacent lines. | Enclosing construct |
| 141 | "from app.models.motions import MotionMode\\n" | Statement / continuation | Contributes "from app.models.motions import MotionMode\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_catalog_status_and_dry_runs_load_nothing_from_the_unitree_project; effects depend on adjacent lines. | Enclosing construct |
| 142 | "from app.robots.paths import AdapterContext\\n" | Statement / continuation | Contributes "from app.robots.paths import AdapterContext\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_catalog_status_and_dry_runs_load_nothing_from_the_unitree_project; effects depend on adjacent lines. | Enclosing construct |
| 143 | "from app.robots.unitree_r1 import UnitreeR1Adapter\\n" | Statement / continuation | Contributes "from app.robots.unitree_r1 import UnitreeR1Adapter\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_catalog_status_and_dry_runs_load_nothing_from_the_unitree_project; effects depend on adjacent lines. | Enclosing construct |
| 144 | "from app.services.log_service import LogService\\n" | Statement / continuation | Contributes "from app.services.log_service import LogService\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_catalog_status_and_dry_runs_load_nothing_from_the_unitree_project; effects depend on adjacent lines. | Enclosing construct |
| 145 | "from tests.unitree_sim_driver import UnitreeActive\\n" | Statement / continuation | Contributes "from tests.unitree_sim_driver import UnitreeActive\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_catalog_status_and_dry_runs_load_nothing_from_the_unitree_project; effects depend on adjacent lines. | Enclosing construct |
| 146 | "a = UnitreeR1Adapter(); a.bind(AdapterContext(settings=Settings(), logs=LogService(10), active=UnitreeActive()))\\n" | Statement / continuation | Contributes "a = UnitreeR1Adapter(); a.bind(AdapterContext(settings=Settings(), logs=LogService(10), active=UnitreeActive()))\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_catalog_status_and_dry_runs_load_nothing_from_the_unitree_project; effects depend on adjacent lines. | Enclosing construct |
| 147 | "m = a.paths.motions; m.catalog(); m.prerequisites(); m.log()\\n" | Statement / continuation | Contributes "m = a.paths.motions; m.catalog(); m.prerequisites(); m.log()\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_catalog_status_and_dry_runs_load_nothing_from_the_unitree_project; effects depend on adjacent lines. | Enclosing construct |
| 148 | "r = m.request('stance', MotionMode.DRY_RUN, request_id='d1')\\n" | Statement / continuation | Contributes "r = m.request('stance', MotionMode.DRY_RUN, request_id='d1')\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_catalog_status_and_dry_runs_load_nothing_from_the_unitree_project; effects depend on adjacent lines. | Enclosing construct |
| 149 | "print(r.state.value, sorted({x.split('.')[0] for x in sys.modules} & {'unitree_r1', 'unitree_sdk2py', 'cyclonedds'}))" | Statement / continuation | Contributes "print(r.state.value, sorted({x.split('.')[0] for x in sys.modules} & {'unitree_r1', 'unitree_sdk2py', 'cyclonedds'}))" to the surrounding expression, declaration or configuration. | Interpreted in test_catalog_status_and_dry_runs_load_nothing_from_the_unitree_project; effects depend on adjacent lines. | Enclosing construct |
| 150 | % str(BACKEND) | Function or method call | Applies str to BACKEND. | Runs when test_catalog_status_and_dry_runs_load_nothing_from_the_unitree_project reaches the expression. | str |
| 151 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 | out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, cwd=BACKEND, check=True).stdout | API call | Invokes subprocess.run with the resolved arguments. | [sys.executable, '-c', code], capture_output=True, text=True, cwd=BACKEND, check=True. Runs in test_catalog_status_and_dry_runs_load_nothing_from_the_unitree_project. | subprocess.run |
| 153 | assert out.strip() == "VALIDATED []" | Assertion | Checks out.strip() == 'VALIDATED []'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | # ---- the real R1 chain in simulation (fresh interpreters) --------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | def test_simulation_runs_the_real_command_manager_with_a_simulated_rpc_only(): | Function definition | Binds test_simulation_runs_the_real_command_manager_with_a_simulated_rpc_only with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_simulation_runs_the_real_command_manager_with_a_simulated_rpc_only |
| 160 | result = drive(session="armed", posture="DAMP", requests=[["stance", "simulate"], ["start", "simulate"], | Assignment / annotation | Updates result from drive(session='armed', posture='DAMP', requests=[['stance', 'simulate'], ['start', 'simulate'], ['wave_hand_continuous', 'simulate'], ['shake_hand_stage_2', 's…. | Evaluated in test_simulation_runs_the_real_command_manager_with_a_simulated_rpc_only; state changes may affect later calls. | result |
| 161 | ["wave_hand_continuous", "simulate"], ["shake_hand_stage_2", "simulate"]]) | Statement / continuation | Contributes ["wave_hand_continuous", "simulate"], ["shake_hand_stage_2", "simulate"]]) to the surrounding expression, declaration or configuration. | Interpreted in test_simulation_runs_the_real_command_manager_with_a_simulated_rpc_only; effects depend on adjacent lines. | Enclosing construct |
| 162 | assert result["loaded_before"] == []  # nothing loaded until the first simulated request | Assertion | Checks result['loaded_before'] == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 163 | assert result["manager_class"] == "unitree_r1.command_manager.R1CommandManager" | Assertion | Checks result['manager_class'] == 'unitree_r1.command_manager.R1CommandManager'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 164 | assert result["client_class"] == "R1LocoClient"  # the real client (not audited: no log file) | Assertion | Checks result['client_class'] == 'R1LocoClient'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 165 | assert states(result) == ["ACKNOWLEDGED"] * 4 | Assertion | Checks states(result) == ['ACKNOWLEDGED'] * 4. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 166 | assert result["rpc_calls"] == [["SetFsmId", [4]], ["SetFsmId", [811]], ["SetTaskId", [1]], ["SetTaskId", [2]]] | Assertion | Checks result['rpc_calls'] == [['SetFsmId', [4]], ['SetFsmId', [811]], ['SetTaskId', [1]], ['SetTaskId', [2]]]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 167 | assert result["status"]["accepted_posture"] == "STARTED" and result["status"]["last_command"] == "shake_hand" | Assertion | Checks result['status']['accepted_posture'] == 'STARTED' and result['status']['last_command'] == 'shake_hand'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 168 | assert all(r["physical"] is False and r["backend"] == "simulation" for r in result["results"]) | Assertion | Checks all((r['physical'] is False and r['backend'] == 'simulation' for r in result['results'])). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | @pytest.mark.parametrize("session,message", [ | Function or method call | Applies pytest.mark.parametrize to 'session,message', [('disabled', 'enable_commands=False'), ('enabled', 'DISARMED'), ('initialized', 'DISARMED')]. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 172 | ("disabled", "enable_commands=False"), | Statement / continuation | Contributes ("disabled", "enable_commands=False"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | ("enabled", "DISARMED"), | Statement / continuation | Contributes ("enabled", "DISARMED"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | ("initialized", "DISARMED"), | Statement / continuation | Contributes ("initialized", "DISARMED"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | def test_session_prerequisites_are_the_real_execution_gate(session, message): | Function definition | Binds test_session_prerequisites_are_the_real_execution_gate with arguments session, message . | Defines the callable during module or class initialization; body runs on invocation. | test_session_prerequisites_are_the_real_execution_gate |
| 177 | result = drive(session=session, posture="DAMP", requests=[["stance", "simulate"]]) | Assignment / annotation | Updates result from drive(session=session, posture='DAMP', requests=[['stance', 'simulate']]). | Evaluated in test_session_prerequisites_are_the_real_execution_gate; state changes may affect later calls. | result |
| 178 | assert states(result) == ["REJECTED"] and message in result["results"][0]["message"] | Assertion | Checks states(result) == ['REJECTED'] and message in result['results'][0]['message']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 179 | assert result["rpc_calls"] == []  # the gate refused before any RPC | Assertion | Checks result['rpc_calls'] == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 180 | prereq = dict((n, ok) for n, ok in result["prerequisites"]) | Assignment / annotation | Updates prereq from dict(((n, ok) for n, ok in result['prerequisites'])). | Evaluated in test_session_prerequisites_are_the_real_execution_gate; state changes may affect later calls. | prereq |
| 181 | assert prereq["Armed"] is False | Assertion | Checks prereq['Armed'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | def test_the_real_posture_policy_decides_transitions(): | Function definition | Binds test_the_real_posture_policy_decides_transitions with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_real_posture_policy_decides_transitions |
| 185 | result = drive(session="armed", posture="UNKNOWN", requests=[["stance", "simulate"], ["lie_to_stand", "simulate"]]) | Assignment / annotation | Updates result from drive(session='armed', posture='UNKNOWN', requests=[['stance', 'simulate'], ['lie_to_stand', 'simulate']]). | Evaluated in test_the_real_posture_policy_decides_transitions; state changes may affect later calls. | result |
| 186 | assert states(result) == ["REJECTED", "REJECTED"]  # from UNKNOWN only damp / zero_torque are allowed | Assertion | Checks states(result) == ['REJECTED', 'REJECTED']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 187 | assert "refused by the R1 policy" in result["results"][0]["message"] and result["rpc_calls"] == [] | Assertion | Checks 'refused by the R1 policy' in result['results'][0]['message'] and result['rpc_calls'] == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | @pytest.mark.parametrize("scenario,state", [("rpc_error", "FAILED"), ("timeout", "UNCONFIRMED"), ("exception", "UNCONFIRMED")]) | Function or method call | Applies pytest.mark.parametrize to 'scenario,state', [('rpc_error', 'FAILED'), ('timeout', 'UNCONFIRMED'), ('exception', 'UNCONFIRMED')]. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 191 | def test_rpc_failures_are_never_shown_as_success(scenario, state): | Function definition | Binds test_rpc_failures_are_never_shown_as_success with arguments scenario, state . | Defines the callable during module or class initialization; body runs on invocation. | test_rpc_failures_are_never_shown_as_success |
| 192 | result = drive(session="armed", posture="DAMP", scenario=scenario, requests=[["stance", "simulate"]]) | Assignment / annotation | Updates result from drive(session='armed', posture='DAMP', scenario=scenario, requests=[['stance', 'simulate']]). | Evaluated in test_rpc_failures_are_never_shown_as_success; state changes may affect later calls. | result |
| 193 | assert states(result) == [state] | Assertion | Checks states(result) == [state]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 194 | assert result["status"]["accepted_posture"] == "DAMP"  # the real client commits nothing on failure | Assertion | Checks result['status']['accepted_posture'] == 'DAMP'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | def test_protected_and_physical_requests_never_reach_the_chain(): | Function definition | Binds test_protected_and_physical_requests_never_reach_the_chain with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_protected_and_physical_requests_never_reach_the_chain |
| 198 | result = drive(session="armed", posture="STANCE", requests=[["damp", "simulate"], ["zero_torque", "simulate"], | Assignment / annotation | Updates result from drive(session='armed', posture='STANCE', requests=[['damp', 'simulate'], ['zero_torque', 'simulate'], ['stand_to_lie', 'simulate'], ['stance', 'physical']]). | Evaluated in test_protected_and_physical_requests_never_reach_the_chain; state changes may affect later calls. | result |
| 199 | ["stand_to_lie", "simulate"], ["stance", "physical"]]) | Statement / continuation | Contributes ["stand_to_lie", "simulate"], ["stance", "physical"]]) to the surrounding expression, declaration or configuration. | Interpreted in test_protected_and_physical_requests_never_reach_the_chain; effects depend on adjacent lines. | Enclosing construct |
| 200 | assert [r["details"]["reason"] for r in result["results"]] == ["protected"] * 3 + ["physical_execution_disabled"] | Assertion | Checks [r['details']['reason'] for r in result['results']] == ['protected'] * 3 + ['physical_execution_disabled']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 201 | assert result["rpc_calls"] == [] and result["manager_class"] is None | Assertion | Checks result['rpc_calls'] == [] and result['manager_class'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | # ---- through the common service and HTTP ----------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 | def test_common_service_dry_run_and_identity_for_unitree(): | Function definition | Binds test_common_service_dry_run_and_identity_for_unitree with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_common_service_dry_run_and_identity_for_unitree |
| 208 | registry = FixedActiveRegistry("unitree_r1", adapters=[BoosterT2Adapter(), UnitreeR1Adapter()]) | Assignment / annotation | Updates registry from FixedActiveRegistry('unitree_r1', adapters=[BoosterT2Adapter(), UnitreeR1Adapter()]). | Evaluated in test_common_service_dry_run_and_identity_for_unitree; state changes may affect later calls. | registry |
| 209 | for adapter in registry.adapters(): | Iteration | Binds adapter for members of registry.adapters(). | Repeats the enclosed operations in test_common_service_dry_run_and_identity_for_unitree. | Loop body |
| 210 | adapter.bind(AdapterContext(settings=Settings(), logs=LogService(10), active=registry)) | Function or method call | Applies adapter.bind to AdapterContext(settings=Settings(), logs=LogService(10), active=registry). | Runs when test_common_service_dry_run_and_identity_for_unitree reaches the expression. | adapter.bind |
| 211 | service = MotionRequests(RobotScope(registry)) | Assignment / annotation | Updates service from MotionRequests(RobotScope(registry)). | Evaluated in test_common_service_dry_run_and_identity_for_unitree; state changes may affect later calls. | service |
| 212 | body = MotionRequestBody(mode=MotionMode.DRY_RUN, request_id="u-1") | Assignment / annotation | Updates body from MotionRequestBody(mode=MotionMode.DRY_RUN, request_id='u-1'). | Evaluated in test_common_service_dry_run_and_identity_for_unitree; state changes may affect later calls. | body |
| 213 | first = service.request("unitree_r1", "stance", body) | Assignment / annotation | Updates first from service.request('unitree_r1', 'stance', body). | Evaluated in test_common_service_dry_run_and_identity_for_unitree; state changes may affect later calls. | first |
| 214 | assert first.state.value == "VALIDATED" and first.robot_id == "unitree_r1" | Assertion | Checks first.state.value == 'VALIDATED' and first.robot_id == 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 215 | assert service.request("unitree_r1", "stance", body).seq == first.seq  # same id: same request | Assertion | Checks service.request('unitree_r1', 'stance', body).seq == first.seq. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 216 | with pytest.raises(ApiProblem) as conflict: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 217 | service.request("unitree_r1", "start", body)  # same id, other action | Function or method call | Applies service.request to 'unitree_r1', 'start', body. | Runs when test_common_service_dry_run_and_identity_for_unitree reaches the expression. | service.request |
| 218 | assert conflict.value.code.value == "REQUEST_ID_CONFLICT" | Assertion | Checks conflict.value.code.value == 'REQUEST_ID_CONFLICT'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 219 | assert service.status("unitree_r1").last.request_id == "u-1" | Assertion | Checks service.status('unitree_r1').last.request_id == 'u-1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 220 | assert [r.request_id for r in service.log("unitree_r1")] == ["u-1"] | Assertion | Checks [r.request_id for r in service.log('unitree_r1')] == ['u-1']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 | def test_default_process_validates_unitree_but_refuses_its_movement(): | Function definition | Binds test_default_process_validates_unitree_but_refuses_its_movement with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_default_process_validates_unitree_but_refuses_its_movement |
| 224 | """Booster owns this process's runtime: a selected Unitree has no running runtime. Software modes need none | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 225 | (Stage 21); physical (movement) is refused. Simulation is tested in a fresh interpreter (it loads the R1 chain).""" | Statement / continuation | Contributes (Stage 21); physical (movement) is refused. Simulation is tested in a fresh interpreter (it loads the R1 chain).""" to the surrounding expression, declaration or configuration. | Interpreted in test_default_process_validates_unitree_but_refuses_its_movement; effects depend on adjacent lines. | Enclosing construct |
| 226 | sim_backend = load_action_package().MockActionBackend() | Assignment / annotation | Updates sim_backend from load_action_package().MockActionBackend(). | Evaluated in test_default_process_validates_unitree_but_refuses_its_movement; state changes may affect later calls. | sim_backend |
| 227 | booster = BoosterT2Adapter(action_port_factory=lambda: load_action_package().create_port(simulation=sim_backend)) | Assignment / annotation | Updates booster from BoosterT2Adapter(action_port_factory=lambda: load_action_package().create_port(simulation=sim_backend)). | Evaluated in test_default_process_validates_unitree_but_refuses_its_movement; state changes may affect later calls. | booster |
| 228 | app = create_app(Settings(mock_mode=False), feed=FakeRosFeed(), run_background=False, | Assignment / annotation | Updates app from create_app(Settings(mock_mode=False), feed=FakeRosFeed(), run_background=False, registry=RobotRegistry([booster, UnitreeR1Adapter()])). | Evaluated in test_default_process_validates_unitree_but_refuses_its_movement; state changes may affect later calls. | app |
| 229 | registry=RobotRegistry([booster, UnitreeR1Adapter()])) | Function or method call | Applies RobotRegistry to [booster, UnitreeR1Adapter()]. | Runs when test_default_process_validates_unitree_but_refuses_its_movement reaches the expression. | RobotRegistry |
| 230 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 231 | assert client.post("/api/robots/active/unitree_r1").status_code == 200 | Assertion | Checks client.post('/api/robots/active/unitree_r1').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 232 | catalog = client.get("/api/robots/unitree_r1/motions/catalog").json() | Assignment / annotation | Updates catalog from client.get('/api/robots/unitree_r1/motions/catalog').json(). | Evaluated in test_default_process_validates_unitree_but_refuses_its_movement; state changes may affect later calls. | catalog |
| 233 | assert catalog["robot_id"] == "unitree_r1" and len(catalog["actions"]) == len(CATALOG) | Assertion | Checks catalog['robot_id'] == 'unitree_r1' and len(catalog['actions']) == len(CATALOG). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 234 | assert client.post("/api/robots/unitree_r1/motions/stance/request", json={"mode": "dry_run"}).json()["state"] == "VALIDATED" | Assertion | Checks client.post('/api/robots/unitree_r1/motions/stance/request', json={'mode': 'dry_run'}).json()['state'] == 'VALIDATED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 235 | detail = _error(client.post("/api/robots/unitree_r1/motions/stance/request", json={"mode": "physical"}), "RUNTIME_UNAVAILABLE") | Assignment / annotation | Updates detail from _error(client.post('/api/robots/unitree_r1/motions/stance/request', json={'mode': 'physical'}), 'RUNTIME_UNAVAILABLE'). | Evaluated in test_default_process_validates_unitree_but_refuses_its_movement; state changes may affect later calls. | detail |
| 236 | assert detail["details"]["reason"] == "runtime_unavailable" | Assertion | Checks detail['details']['reason'] == 'runtime_unavailable'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 237 | # Booster's requests are refused while Unitree is selected, and never reach Unitree. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 238 | _error(client.post("/api/robots/booster_t2/motions/wave_hand/request", json={"mode": "simulate"}), "ROBOT_COMMAND_TARGET_MISMATCH") | Function or method call | Applies _error to client.post('/api/robots/booster_t2/motions/wave_hand/request', json={'mode': 'simulate'}), 'ROBOT_COMMAND_TARGET_MISMATCH'. | Runs when test_default_process_validates_unitree_but_refuses_its_movement reaches the expression. | _error |
| 239 | health = client.get("/api/robots/unitree_r1/health").json() | Assignment / annotation | Updates health from client.get('/api/robots/unitree_r1/health').json(). | Evaluated in test_default_process_validates_unitree_but_refuses_its_movement; state changes may affect later calls. | health |
| 240 | assert next(c for c in health["capabilities"] if c["key"] == "motions")["support"] == "test_later" | Assertion | Checks next((c for c in health['capabilities'] if c['key'] == 'motions'))['support'] == 'test_later'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 241 | _no_unitree_runtime(client) | Function or method call | Applies _no_unitree_runtime to client. | Runs when test_default_process_validates_unitree_but_refuses_its_movement reaches the expression. | _no_unitree_runtime |
| 242 | assert sim_backend.starts == [] | Assertion | Checks sim_backend.starts == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 243 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 | def test_unitree_catalog_is_unknown_to_booster_and_vice_versa(): | Function definition | Binds test_unitree_catalog_is_unknown_to_booster_and_vice_versa with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_catalog_is_unknown_to_booster_and_vice_versa |
| 246 | assert not set(BY_ID) & set(load_action_package().APPROVED) | Assertion | Checks not set(BY_ID) & set(load_action_package().APPROVED). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 247 | assert "stance" not in load_action_package().APPROVED | Assertion | Checks 'stance' not in load_action_package().APPROVED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 | def test_only_catalog_ids_are_accepted_never_vendor_or_alias_names(): | Function definition | Binds test_only_catalog_ids_are_accepted_never_vendor_or_alias_names with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_only_catalog_ids_are_accepted_never_vendor_or_alias_names |
| 251 | from tests.unitree_sim_driver import UnitreeActive | Python import | from tests.unitree_sim_driver import UnitreeActive | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 | adapter = UnitreeR1Adapter() | Assignment / annotation | Updates adapter from UnitreeR1Adapter(). | Evaluated in test_only_catalog_ids_are_accepted_never_vendor_or_alias_names; state changes may affect later calls. | adapter |
| 254 | adapter.bind(AdapterContext(settings=Settings(), logs=LogService(10), active=UnitreeActive())) | Function or method call | Applies adapter.bind to AdapterContext(settings=Settings(), logs=LogService(10), active=UnitreeActive()). | Runs when test_only_catalog_ids_are_accepted_never_vendor_or_alias_names reaches the expression. | adapter.bind |
| 255 | for name in ("SetFsmId", "Damp", "zero-torque", "stop", "move", "set_velocity", "initialize", "arm", "LowCmd", ""): | Iteration | Binds name for members of ('SetFsmId', 'Damp', 'zero-torque', 'stop', 'move', 'set_velocity', 'initialize', 'arm', 'LowCmd', ''). | Repeats the enclosed operations in test_only_catalog_ids_are_accepted_never_vendor_or_alias_names. | Loop body |
| 256 | with pytest.raises(ApiProblem) as refused: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 257 | adapter.paths.motions.request(name, MotionMode.DRY_RUN, request_id="x") | Function or method call | Applies adapter.paths.motions.request to name, MotionMode.DRY_RUN. | Runs when test_only_catalog_ids_are_accepted_never_vendor_or_alias_names reaches the expression. | adapter.paths.motions.request |
| 258 | assert refused.value.code.value == "NOT_FOUND", name | Assertion | Checks refused.value.code.value == 'NOT_FOUND'. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-51439be2348cd7"></a>

#### 10.438 Booster_T2/dashboard/backend/tests/test_unitree_r1_adapter.py

- Package and format — · python · test/development. 347 lines.
- Role Unitree R1 adapter and runtime boundary (Section 36B, rewritten in Stage 09)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/runtime.py](part_037.md#f-4448b6ac67adf6), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](part_040.md#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](part_040.md#f-283b9e3d572616), [Booster_T2/dashboard/backend/tests/unitree_contract.py](#f-b0fbb1447a4450), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](part_002.md#f-a4a34ea45a117d).
- Referenced by No incoming static filename match.
- Definitions _factory L45, test_real_r1robot_constructor_contract L53, _assigned_calls L63, test_real_r1robot_owns_one_command_manager_at_command L73, test_real_r1robot_start_is_a_robot_command_and_there_is_no_shutdown L87, test_real_command_chain L96, test_imported_r1robot_matches_the_parsed_contract L108, test_config_comes_from_explicit_environment_variables L135, test_no_interface_name_or_workspace_path_is_hard_coded L146, test_factory_builds_r1robot_with_the_real_signature L159, test_factory_without_interface_is_unavailable_and_builds_nothing L172, test_the_old_g1_call_would_fail_against_the_real_contract L179, test_descriptor_is_selectable_for_motions L188, test_descriptor_reports_implemented_runtime_capabilities L202, test_metadata_capability_and_status_queries_build_no_runtime_even_when_configured L211, test_missing_interface_is_a_clean_unavailable_state L224, test_commands_disabled_by_default_without_runtime_creation L236, test_attach_refuses_and_never_builds_the_runtime L244, test_enabled_adapter_routes_through_the_real_command_manager L257, test_runtime_is_built_once_even_under_concurrent_requests L270, test_loaded_runtime_status_uses_existing_facade L284, test_physical_execution_remains_test_later L296, test_dashboard_copies_no_unitree_runtime_class_and_adds_no_dispatcher L311, test_adapter_never_calls_runtime_lifecycle_or_motion_methods_itself L329, test_importing_the_package_imports_no_unitree_runtime L337.

**Original source with line numbers**

```python
    1  """Unitree R1 adapter and runtime boundary (Section 36B, rewritten in Stage 09).
    2  
    3  The runtime contract comes from the real ``~/robot_project/unitree_r1``
    4  source (``tests/unitree_contract.py``), never from a fake constructor:
    5  that is how gap G1 went unnoticed before Stage 09.
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  import ast
   11  import json
   12  import os
   13  import re
   14  import subprocess
   15  import sys
   16  import threading
   17  from pathlib import Path
   18  
   19  import pytest
   20  
   21  from app.robots.unitree_r1 import (
   22      UnitreeR1Adapter,
   23      UnitreeR1RuntimeConfig,
   24      UnitreeR1RuntimeFactory,
   25      UnitreeRuntimeUnavailable,
   26  )
   27  from app.robots.unitree_r1.runtime import DEFAULT_WORKSPACE, INITIALIZE_DDS_ENV, INTERFACE_ENV, WORKSPACE_ENV
   28  from tests.unitree_contract import (
   29      UNITREE_PACKAGE,
   30      RecordingLoader,
   31      contract_robot_class,
   32      find_class,
   33      find_method,
   34      parse,
   35      real_r1robot_signature,
   36  )
   37  
   38  APP_DIR = Path(__file__).resolve().parents[1] / "app"
   39  UNITREE_DASHBOARD = APP_DIR / "robots" / "unitree_r1"
   40  TEST_INTERFACE = "r1test0"  # test value only; never a default in app code
   41  # Typical Linux interface names (eth0, enp3s0, eno1, wlp2s0, lo, ...).
   42  INTERFACE_NAME = re.compile(r"(eth|en[opsx]|wl[ap]|wlan)\w*\d\w*|lo")
   43  
   44  
   45  def _factory(loader, interface=TEST_INTERFACE, initialize_dds=False):
   46      config = UnitreeR1RuntimeConfig(network_interface=interface, initialize_dds=initialize_dds)
   47      return UnitreeR1RuntimeFactory(config=config, robot_class_loader=loader)
   48  
   49  
   50  # ---- the real runtime contract (source of truth) ------------------------------------------------
   51  
   52  
   53  def test_real_r1robot_constructor_contract():
   54      signature = real_r1robot_signature()
   55      assert list(signature.parameters) == ["network_interface", "enable_commands", "initialize_dds", "audit_enabled"]
   56      params = signature.parameters
   57      assert params["network_interface"].default is params["network_interface"].empty  # required
   58      assert (params["enable_commands"].default, params["initialize_dds"].default, params["audit_enabled"].default) == (
   59          False, True, True,
   60      )
   61  
   62  
   63  def _assigned_calls(init: ast.FunctionDef) -> dict[str, ast.Call]:
   64      found = {}
   65      for node in ast.walk(init):
   66          if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call):
   67              target = node.targets[0]
   68              if isinstance(target, ast.Attribute):
   69                  found[target.attr] = node.value
   70      return found
   71  
   72  
   73  def test_real_r1robot_owns_one_command_manager_at_command():
   74      robot = find_class(parse("robot"), "R1Robot")
   75      calls = _assigned_calls(find_method(robot, "__init__"))
   76      assert calls["command"].func.id == "R1CommandManager"
   77      assert [k.arg for k in calls["command"].keywords] == ["command_client"]
   78      assert calls["command_client"].func.id == "R1AuditedLocoClient"
   79      assert calls["state"].func.id == "R1StateReader"
   80      # The command client never initializes DDS itself; the state reader does when asked.
   81      client_dds = next(k for k in calls["command_client"].keywords if k.arg == "initialize_dds")
   82      assert isinstance(client_dds.value, ast.Constant) and client_dds.value.value is False
   83      state_dds = next(k for k in calls["state"].keywords if k.arg == "initialize_dds")
   84      assert isinstance(state_dds.value, ast.Name) and state_dds.value.id == "initialize_dds"
   85  
   86  
   87  def test_real_r1robot_start_is_a_robot_command_and_there_is_no_shutdown():
   88      robot = find_class(parse("robot"), "R1Robot")
   89      start = find_method(robot, "start")
   90      call = next(n for n in ast.walk(start) if isinstance(n, ast.Call))
   91      assert ast.unparse(call.func) == "self.command.start"
   92      methods = {n.name for n in robot.body if isinstance(n, ast.FunctionDef)}
   93      assert not methods & {"stop", "close", "shutdown"}
   94  
   95  
   96  def test_real_command_chain():
   97      manager = find_class(parse("command_manager"), "R1CommandManager")
   98      assert {"execute", "stop_motion", "initialize", "arm", "disarm", "get_status"} <= {
   99          n.name for n in manager.body if isinstance(n, ast.FunctionDef)
  100      }
  101      audited = find_class(parse("audited_loco_client"), "R1AuditedLocoClient")
  102      assert [ast.unparse(b) for b in audited.bases] == ["R1LocoClient"]
  103      loco = parse("loco_client")
  104      sdk_imports = {n.module for n in ast.walk(loco) if isinstance(n, ast.ImportFrom) and n.module}
  105      assert "unitree_sdk2py.r1.loco.r1_loco_client" in sdk_imports
  106  
  107  
  108  def test_imported_r1robot_matches_the_parsed_contract():
  109      """Import the real class in a fresh interpreter (SDK import only; nothing constructed, no DDS)."""
  110      if not (UNITREE_PACKAGE / "robot.py").is_file():
  111          pytest.skip("Unitree R1 project not present")
  112      script = (
  113          "import inspect, json, sys\n"
  114          f"sys.path.insert(0, {str(UNITREE_PACKAGE.parent)!r})\n"
  115          "from unitree_r1.robot import R1Robot\n"
  116          "from unitree_r1.command_manager import R1CommandManager\n"
  117          "sig = inspect.signature(R1Robot)\n"
  118          "print(json.dumps({'robot': [[p.name, None if p.default is p.empty else p.default] for p in sig.parameters.values()],"
  119          " 'manager': list(inspect.signature(R1CommandManager).parameters)}))\n"
  120      )
  121      # No bytecode files may be written into the Unitree project.
  122      env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
  123      result = subprocess.run([sys.executable, "-B", "-c", script], capture_output=True, text=True, timeout=120, env=env)
  124      if result.returncode != 0:
  125          pytest.skip(f"Unitree runtime not importable here: {result.stderr.strip().splitlines()[-1:]}")
  126      imported = json.loads(result.stdout.strip().splitlines()[-1])
  127      parsed = real_r1robot_signature()
  128      assert imported["robot"] == [[n, None if p.default is p.empty else p.default] for n, p in parsed.parameters.items()]
  129      assert imported["manager"] == ["command_client"]
  130  
  131  
  132  # ---- configuration: explicit and traceable ------------------------------------------------------
  133  
  134  
  135  def test_config_comes_from_explicit_environment_variables():
  136      assert UnitreeR1RuntimeConfig.from_env({}) == UnitreeR1RuntimeConfig()
  137      empty = UnitreeR1RuntimeConfig.from_env({INTERFACE_ENV: "  "})
  138      assert empty.network_interface is None and empty.unavailable_reason() == f"no network interface configured ({INTERFACE_ENV})"
  139      config = UnitreeR1RuntimeConfig.from_env({INTERFACE_ENV: "r1test0", INITIALIZE_DDS_ENV: "true", WORKSPACE_ENV: "/tmp/r1ws"})
  140      assert (config.network_interface, config.initialize_dds, config.workspace) == ("r1test0", True, Path("/tmp/r1ws"))
  141      assert config.unavailable_reason() is None
  142      assert UnitreeR1RuntimeConfig().workspace == DEFAULT_WORKSPACE == Path.home() / "robot_project" / "unitree_r1"
  143      assert UnitreeR1RuntimeConfig().initialize_dds is False  # DDS ownership is opt-in, as in the Unitree CLI
  144  
  145  
  146  def test_no_interface_name_or_workspace_path_is_hard_coded():
  147      for path in sorted(UNITREE_DASHBOARD.glob("*.py")):
  148          for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
  149              if isinstance(node, ast.Constant) and isinstance(node.value, str):
  150                  value = node.value
  151                  assert not INTERFACE_NAME.fullmatch(value), (path.name, value)
  152                  assert "/home/" not in value, (path.name, value)
  153  
  154  
  155  # ---- runtime factory --------------------------------------------------------------------------
  156  
  157  
  158  @pytest.mark.parametrize("initialize_dds", [False, True])
  159  def test_factory_builds_r1robot_with_the_real_signature(initialize_dds):
  160      robot_class = contract_robot_class()
  161      loader = RecordingLoader(robot_class)
  162      runtime = _factory(loader, initialize_dds=initialize_dds)(enable_commands=False)
  163      assert len(loader.calls) == 1
  164      assert runtime.arguments == {
  165          "network_interface": TEST_INTERFACE,
  166          "enable_commands": False,
  167          "initialize_dds": initialize_dds,
  168          "audit_enabled": True,
  169      }
  170  
  171  
  172  def test_factory_without_interface_is_unavailable_and_builds_nothing():
  173      loader = RecordingLoader()
  174      with pytest.raises(UnitreeRuntimeUnavailable, match=INTERFACE_ENV):
  175          _factory(loader, interface=None)(enable_commands=False)
  176      assert loader.calls == []
  177  
  178  
  179  def test_the_old_g1_call_would_fail_against_the_real_contract():
  180      """The pre-Stage 09 call R1Robot(enable_commands=...) misses network_interface."""
  181      with pytest.raises(TypeError):
  182          contract_robot_class()(enable_commands=False)
  183  
  184  
  185  # ---- adapter: metadata and status never build the runtime --------------------------------------
  186  
  187  
  188  def test_descriptor_is_selectable_for_motions():
  189      """Stage 19: available (motions path); Stage 23: sensors test later; telemetry and teleop pending."""
  190      adapter = UnitreeR1Adapter(runtime_factory=_factory(RecordingLoader()))
  191      descriptor = adapter.descriptor
  192      assert descriptor.id == "unitree_r1"
  193      assert descriptor.adapter == "UnitreeR1Adapter"
  194      assert descriptor.integration_state == "available"
  195      assert descriptor.selectable is True
  196      assert {k: adapter.capability_support(k) for k in ("telemetry", "teleop", "motions", "sensors")} == {
  197          # Stage 23: sensors mapped from a loaded runtime's state reader; hardware test later.
  198          "telemetry": "integration_pending", "teleop": "integration_pending", "motions": "test_later", "sensors": "test_later",
  199      }
  200  
  201  
  202  def test_descriptor_reports_implemented_runtime_capabilities():
  203      capabilities = UnitreeR1Adapter().descriptor.capabilities
  204      assert (capabilities.telemetry, capabilities.teleop, capabilities.motions, capabilities.sensors) == (True,) * 4
  205      assert (capabilities.perception, capabilities.navigation) == (False,) * 2
  206      # Stage 27: arm action service in the R1 project, integration pending (registered, no dashboard path).
  207      assert capabilities.manipulation is True and UnitreeR1Adapter().capability_support("manipulation") == "integration_pending"
  208      assert (capabilities.audio, capabilities.ai) == (False, False)
  209  
  210  
  211  def test_metadata_capability_and_status_queries_build_no_runtime_even_when_configured():
  212      loader = RecordingLoader()
  213      adapter = UnitreeR1Adapter(runtime_factory=_factory(loader))
  214      adapter.descriptor, adapter.capabilities(), adapter.runtime_status(), adapter.get_runtime_status()
  215      for key in ("telemetry", "teleop"):
  216          assert adapter.availability(key).error_code == "ROBOT_INTEGRATION_PENDING"
  217      assert adapter.availability("motions").error_code == "CAPABILITY_UNAVAILABLE"  # unbound: no guard yet
  218      assert loader.calls == [] and adapter.runtime_loaded is False
  219      status = adapter.runtime_status()
  220      assert status.loaded is False and status.attached is False and status.physical_commands_enabled is False
  221      assert status.detail == f"R1Robot runtime not loaded (lazy; interface {TEST_INTERFACE}, DDS not initialized by this process)"
  222  
  223  
  224  def test_missing_interface_is_a_clean_unavailable_state():
  225      loader = RecordingLoader()
  226      adapter = UnitreeR1Adapter(runtime_factory=_factory(loader, interface=None), command_execution_enabled=True)
  227      assert INTERFACE_ENV in adapter.runtime_status().detail
  228      with pytest.raises(UnitreeRuntimeUnavailable):
  229          adapter.get_runtime()
  230      with pytest.raises(UnitreeRuntimeUnavailable):
  231          adapter.execute_command("stop")
  232      assert adapter.runtime_loaded is False and loader.calls == []
  233      assert adapter.get_runtime_status()["network_interface"] is None
  234  
  235  
  236  def test_commands_disabled_by_default_without_runtime_creation():
  237      loader = RecordingLoader()
  238      adapter = UnitreeR1Adapter(runtime_factory=_factory(loader))
  239      with pytest.raises(PermissionError, match="command execution is disabled"):
  240          adapter.execute_command("start")
  241      assert loader.calls == [] and adapter.runtime_loaded is False
  242  
  243  
  244  def test_attach_refuses_and_never_builds_the_runtime():
  245      from app.robots.paths import AdapterAttachError
  246  
  247      loader = RecordingLoader()
  248      adapter = UnitreeR1Adapter(runtime_factory=_factory(loader))
  249      with pytest.raises(AdapterAttachError, match="G35"):
  250          adapter.attach(None)  # type: ignore[arg-type]
  251      assert loader.calls == [] and adapter.paths.runtime is None
  252  
  253  
  254  # ---- adapter: commands route through the real R1CommandManager -------------------------------
  255  
  256  
  257  def test_enabled_adapter_routes_through_the_real_command_manager():
  258      """Test-only enabled adapter: the real R1CommandManager receives the command."""
  259      robot_class = contract_robot_class()
  260      adapter = UnitreeR1Adapter(runtime_factory=_factory(RecordingLoader(robot_class)), command_execution_enabled=True)
  261      result = adapter.execute_command("stop")
  262      runtime = adapter.get_runtime()
  263      assert type(runtime.command).__name__ == "R1CommandManager"
  264      assert runtime.command.last_command == "stop"
  265      assert runtime.command_client.calls == [("stop_motion", "primary")]
  266      assert result == {"called": "stop_motion"}
  267      assert runtime.arguments["enable_commands"] is True
  268  
  269  
  270  def test_runtime_is_built_once_even_under_concurrent_requests():
  271      robot_class = contract_robot_class()
  272      loader = RecordingLoader(robot_class)
  273      adapter = UnitreeR1Adapter(runtime_factory=_factory(loader), command_execution_enabled=True)
  274      threads = [threading.Thread(target=adapter.get_runtime) for _ in range(8)]
  275      for t in threads:
  276          t.start()
  277      for t in threads:
  278          t.join()
  279      adapter.execute_command("wave_hand", continuous=False)
  280      assert len(loader.calls) == 1 and len(robot_class.instances) == 1
  281      assert robot_class.instances[0].command_client.calls == [("wave_hand", False)]
  282  
  283  
  284  def test_loaded_runtime_status_uses_existing_facade():
  285      adapter = UnitreeR1Adapter(runtime_factory=_factory(RecordingLoader(contract_robot_class())), command_execution_enabled=True)
  286      adapter.get_runtime()
  287      status = adapter.get_runtime_status()
  288      assert status["runtime_loaded"] is True and status["runtime_status"] == "loaded"
  289      assert status["command_execution_enabled"] is True
  290      assert status["system"]["network_interface"] == TEST_INTERFACE
  291      assert status["system"]["command"]["enable_commands"] is True
  292      typed = adapter.runtime_status()
  293      assert typed.loaded is True and typed.attached is False and typed.physical_commands_enabled is True
  294  
  295  
  296  def test_physical_execution_remains_test_later():
  297      status = UnitreeR1Adapter().get_runtime_status()
  298      assert status["hardware_tested"] is False
  299      assert status["physical_execution"] == "test_later"
  300  
  301  
  302  # ---- dashboard package boundary -----------------------------------------------------------------
  303  
  304  
  305  RUNTIME_CLASSES = {"R1Robot", "R1CommandManager", "R1AuditedLocoClient", "R1LocoClient", "R1StateReader"}
  306  # Command names of R1CommandManager.execute() (and aliases).
  307  R1_COMMANDS = {"damp", "stance", "start", "lie_to_stand", "stand_to_lie", "zero_torque", "move", "set_velocity",
  308                 "stop_motion", "wave_hand", "shake_hand", "stop", "velocity", "wave", "shake"}
  309  
  310  
  311  def test_dashboard_copies_no_unitree_runtime_class_and_adds_no_dispatcher():
  312      for path in sorted(APP_DIR.rglob("*.py")):
  313          tree = ast.parse(path.read_text(encoding="utf-8"))
  314          for node in ast.walk(tree):
  315              if isinstance(node, ast.ClassDef):
  316                  assert node.name not in RUNTIME_CLASSES, path
  317                  assert not ("Unitree" in node.name and "Command" in node.name), (path, node.name)
  318      # No dispatch table: no R1 command name appears as a dict key or comparison in the package.
  319      for path in sorted(UNITREE_DASHBOARD.glob("*.py")):
  320          for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
  321              if isinstance(node, ast.Dict):
  322                  keys = {k.value for k in node.keys if isinstance(k, ast.Constant)}
  323                  assert not keys & R1_COMMANDS, (path.name, keys & R1_COMMANDS)
  324              if isinstance(node, ast.Compare):
  325                  consts = {c.value for c in [node.left, *node.comparators] if isinstance(c, ast.Constant)}
  326                  assert not consts & R1_COMMANDS, (path.name, consts & R1_COMMANDS)
  327  
  328  
  329  def test_adapter_never_calls_runtime_lifecycle_or_motion_methods_itself():
  330      """The adapter only builds the runtime and forwards to runtime.command.execute()."""
  331      tree = ast.parse((UNITREE_DASHBOARD / "adapter.py").read_text(encoding="utf-8"))
  332      called = {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
  333      assert not called & {"start", "start_state_reader", "stop_move", "stop_motion", "damp", "move", "arm",
  334                           "initialize_commands", "zero_torque"}
  335  
  336  
  337  def test_importing_the_package_imports_no_unitree_runtime():
  338      script = (
  339          "import json, sys\n"
  340          "import app.robots.unitree_r1 as pkg\n"
  341          "a = pkg.UnitreeR1Adapter(); a.descriptor; a.capabilities(); a.runtime_status(); a.get_runtime_status()\n"
  342          "print(json.dumps(sorted(m for m in sys.modules if m.split('.')[0] in ('unitree_r1', 'unitree_sdk2py', 'cyclonedds'))))\n"
  343      )
  344      env = {**os.environ, "PYTHONPATH": str(APP_DIR.parent), INTERFACE_ENV: "r1test0", INITIALIZE_DDS_ENV: "true"}
  345      result = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True, timeout=60, env=env, cwd=APP_DIR.parent)
  346      assert result.returncode == 0, result.stderr
  347      assert json.loads(result.stdout.strip().splitlines()[-1]) == []
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Unitree R1 adapter and runtime boundary (Section 36B, rewritten in Stage 09). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The runtime contract comes from the real ``~/robot_project/unitree_r1`` | Statement / continuation | Contributes The runtime contract comes from the real ``~/robot_project/unitree_r1`` to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | source (``tests/unitree_contract.py``), never from a fake constructor: | Statement / continuation | Contributes source (``tests/unitree_contract.py``), never from a fake constructor: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | that is how gap G1 went unnoticed before Stage 09. | Statement / continuation | Contributes that is how gap G1 went unnoticed before Stage 09. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | import re | Python import | import re | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | import subprocess | Python import | import subprocess | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | from app.robots.unitree_r1 import ( | Python import | from app.robots.unitree_r1 import UnitreeR1Adapter, UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory, UnitreeRuntimeUnavailable | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | UnitreeR1Adapter, | Statement / continuation | Contributes UnitreeR1Adapter, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | UnitreeR1RuntimeConfig, | Statement / continuation | Contributes UnitreeR1RuntimeConfig, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | UnitreeR1RuntimeFactory, | Statement / continuation | Contributes UnitreeR1RuntimeFactory, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | UnitreeRuntimeUnavailable, | Statement / continuation | Contributes UnitreeRuntimeUnavailable, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | from app.robots.unitree_r1.runtime import DEFAULT_WORKSPACE, INITIALIZE_DDS_ENV, INTERFACE_ENV, WORKSPACE_ENV | Python import | from app.robots.unitree_r1.runtime import DEFAULT_WORKSPACE, INITIALIZE_DDS_ENV, INTERFACE_ENV, WORKSPACE_ENV | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from tests.unitree_contract import ( | Python import | from tests.unitree_contract import UNITREE_PACKAGE, RecordingLoader, contract_robot_class, find_class, find_method, parse, real_r1robot_signature | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | UNITREE_PACKAGE, | Statement / continuation | Contributes UNITREE_PACKAGE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | RecordingLoader, | Statement / continuation | Contributes RecordingLoader, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | contract_robot_class, | Statement / continuation | Contributes contract_robot_class, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | find_class, | Statement / continuation | Contributes find_class, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | find_method, | Statement / continuation | Contributes find_method, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | parse, | Statement / continuation | Contributes parse, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | real_r1robot_signature, | Statement / continuation | Contributes real_r1robot_signature, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | APP_DIR = Path(__file__).resolve().parents[1] / "app" | Assignment / annotation | Updates APP_DIR from Path(__file__).resolve().parents[1] / 'app'. | Evaluated in module / file scope; state changes may affect later calls. | APP_DIR |
| 39 | UNITREE_DASHBOARD = APP_DIR / "robots" / "unitree_r1" | Assignment / annotation | Updates UNITREE_DASHBOARD from APP_DIR / 'robots' / 'unitree_r1'. | Evaluated in module / file scope; state changes may affect later calls. | UNITREE_DASHBOARD |
| 40 | TEST_INTERFACE = "r1test0"  # test value only; never a default in app code | Assignment / annotation | Updates TEST_INTERFACE from 'r1test0'. | Evaluated in module / file scope; state changes may affect later calls. | TEST_INTERFACE |
| 41 | # Typical Linux interface names (eth0, enp3s0, eno1, wlp2s0, lo, ...). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 42 | INTERFACE_NAME = re.compile(r"(eth\|en[opsx]\|wl[ap]\|wlan)\\w*\\d\\w*\|lo") | Assignment / annotation | Updates INTERFACE_NAME from re.compile('(eth\|en[opsx]\|wl[ap]\|wlan)\\\\w*\\\\d\\\\w*\|lo'). | Evaluated in module / file scope; state changes may affect later calls. | INTERFACE_NAME |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | def _factory(loader, interface=TEST_INTERFACE, initialize_dds=False): | Function definition | Binds _factory with arguments loader, interface=TEST_INTERFACE, initialize_dds=False . | Defines the callable during module or class initialization; body runs on invocation. | _factory |
| 46 | config = UnitreeR1RuntimeConfig(network_interface=interface, initialize_dds=initialize_dds) | Assignment / annotation | Updates config from UnitreeR1RuntimeConfig(network_interface=interface, initialize_dds=initialize_dds). | Evaluated in _factory; state changes may affect later calls. | config |
| 47 | return UnitreeR1RuntimeFactory(config=config, robot_class_loader=loader) | Return | Exits with UnitreeR1RuntimeFactory(config=config, robot_class_loader=loader). | Control and any result return to the caller. | Caller |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | # ---- the real runtime contract (source of truth) ------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | def test_real_r1robot_constructor_contract(): | Function definition | Binds test_real_r1robot_constructor_contract with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_real_r1robot_constructor_contract |
| 54 | signature = real_r1robot_signature() | Assignment / annotation | Updates signature from real_r1robot_signature(). | Evaluated in test_real_r1robot_constructor_contract; state changes may affect later calls. | signature |
| 55 | assert list(signature.parameters) == ["network_interface", "enable_commands", "initialize_dds", "audit_enabled"] | Assertion | Checks list(signature.parameters) == ['network_interface', 'enable_commands', 'initialize_dds', 'audit_enabled']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 56 | params = signature.parameters | Assignment / annotation | Updates params from signature.parameters. | Evaluated in test_real_r1robot_constructor_contract; state changes may affect later calls. | params |
| 57 | assert params["network_interface"].default is params["network_interface"].empty  # required | Assertion | Checks params['network_interface'].default is params['network_interface'].empty. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 58 | assert (params["enable_commands"].default, params["initialize_dds"].default, params["audit_enabled"].default) == ( | Assertion | Checks (params['enable_commands'].default, params['initialize_dds'].default, params['audit_enabled'].default) == (False, True, True). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 59 | False, True, True, | Statement / continuation | Contributes False, True, True, to the surrounding expression, declaration or configuration. | Interpreted in test_real_r1robot_constructor_contract; effects depend on adjacent lines. | Enclosing construct |
| 60 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | def _assigned_calls(init: ast.FunctionDef) -&gt; dict[str, ast.Call]: | Function definition | Binds _assigned_calls with arguments init: ast.FunctionDef . | Defines the callable during module or class initialization; body runs on invocation. | _assigned_calls |
| 64 | found = {} | Assignment / annotation | Updates found from {}. | Evaluated in _assigned_calls; state changes may affect later calls. | found |
| 65 | for node in ast.walk(init): | Iteration | Binds node for members of ast.walk(init). | Repeats the enclosed operations in _assigned_calls. | Loop body |
| 66 | if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call): | Conditional | Checks isinstance(node, ast.Assign) and isinstance(node.value, ast.Call). | Only the matching branch executes in _assigned_calls. | Branch body |
| 67 | target = node.targets[0] | Assignment / annotation | Updates target from node.targets[0]. | Evaluated in _assigned_calls; state changes may affect later calls. | target |
| 68 | if isinstance(target, ast.Attribute): | Conditional | Checks isinstance(target, ast.Attribute). | Only the matching branch executes in _assigned_calls. | Branch body |
| 69 | found[target.attr] = node.value | Assignment / annotation | Updates found[target.attr] from node.value. | Evaluated in _assigned_calls; state changes may affect later calls. | found[target.attr] |
| 70 | return found | Return | Exits with found. | Control and any result return to the caller. | Caller |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | def test_real_r1robot_owns_one_command_manager_at_command(): | Function definition | Binds test_real_r1robot_owns_one_command_manager_at_command with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_real_r1robot_owns_one_command_manager_at_command |
| 74 | robot = find_class(parse("robot"), "R1Robot") | Assignment / annotation | Updates robot from find_class(parse('robot'), 'R1Robot'). | Evaluated in test_real_r1robot_owns_one_command_manager_at_command; state changes may affect later calls. | robot |
| 75 | calls = _assigned_calls(find_method(robot, "__init__")) | Assignment / annotation | Updates calls from _assigned_calls(find_method(robot, '__init__')). | Evaluated in test_real_r1robot_owns_one_command_manager_at_command; state changes may affect later calls. | calls |
| 76 | assert calls["command"].func.id == "R1CommandManager" | Assertion | Checks calls['command'].func.id == 'R1CommandManager'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 77 | assert [k.arg for k in calls["command"].keywords] == ["command_client"] | Assertion | Checks [k.arg for k in calls['command'].keywords] == ['command_client']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 78 | assert calls["command_client"].func.id == "R1AuditedLocoClient" | Assertion | Checks calls['command_client'].func.id == 'R1AuditedLocoClient'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 79 | assert calls["state"].func.id == "R1StateReader" | Assertion | Checks calls['state'].func.id == 'R1StateReader'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 80 | # The command client never initializes DDS itself; the state reader does when asked. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 81 | client_dds = next(k for k in calls["command_client"].keywords if k.arg == "initialize_dds") | Assignment / annotation | Updates client_dds from next((k for k in calls['command_client'].keywords if k.arg == 'initialize_dds')). | Evaluated in test_real_r1robot_owns_one_command_manager_at_command; state changes may affect later calls. | client_dds |
| 82 | assert isinstance(client_dds.value, ast.Constant) and client_dds.value.value is False | Assertion | Checks isinstance(client_dds.value, ast.Constant) and client_dds.value.value is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 83 | state_dds = next(k for k in calls["state"].keywords if k.arg == "initialize_dds") | Assignment / annotation | Updates state_dds from next((k for k in calls['state'].keywords if k.arg == 'initialize_dds')). | Evaluated in test_real_r1robot_owns_one_command_manager_at_command; state changes may affect later calls. | state_dds |
| 84 | assert isinstance(state_dds.value, ast.Name) and state_dds.value.id == "initialize_dds" | Assertion | Checks isinstance(state_dds.value, ast.Name) and state_dds.value.id == 'initialize_dds'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | def test_real_r1robot_start_is_a_robot_command_and_there_is_no_shutdown(): | Function definition | Binds test_real_r1robot_start_is_a_robot_command_and_there_is_no_shutdown with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_real_r1robot_start_is_a_robot_command_and_there_is_no_shutdown |
| 88 | robot = find_class(parse("robot"), "R1Robot") | Assignment / annotation | Updates robot from find_class(parse('robot'), 'R1Robot'). | Evaluated in test_real_r1robot_start_is_a_robot_command_and_there_is_no_shutdown; state changes may affect later calls. | robot |
| 89 | start = find_method(robot, "start") | Assignment / annotation | Updates start from find_method(robot, 'start'). | Evaluated in test_real_r1robot_start_is_a_robot_command_and_there_is_no_shutdown; state changes may affect later calls. | start |
| 90 | call = next(n for n in ast.walk(start) if isinstance(n, ast.Call)) | Assignment / annotation | Updates call from next((n for n in ast.walk(start) if isinstance(n, ast.Call))). | Evaluated in test_real_r1robot_start_is_a_robot_command_and_there_is_no_shutdown; state changes may affect later calls. | call |
| 91 | assert ast.unparse(call.func) == "self.command.start" | Assertion | Checks ast.unparse(call.func) == 'self.command.start'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 92 | methods = {n.name for n in robot.body if isinstance(n, ast.FunctionDef)} | Assignment / annotation | Updates methods from {n.name for n in robot.body if isinstance(n, ast.FunctionDef)}. | Evaluated in test_real_r1robot_start_is_a_robot_command_and_there_is_no_shutdown; state changes may affect later calls. | methods |
| 93 | assert not methods & {"stop", "close", "shutdown"} | Assertion | Checks not methods & {'stop', 'close', 'shutdown'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | def test_real_command_chain(): | Function definition | Binds test_real_command_chain with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_real_command_chain |
| 97 | manager = find_class(parse("command_manager"), "R1CommandManager") | Assignment / annotation | Updates manager from find_class(parse('command_manager'), 'R1CommandManager'). | Evaluated in test_real_command_chain; state changes may affect later calls. | manager |
| 98 | assert {"execute", "stop_motion", "initialize", "arm", "disarm", "get_status"} &lt;= { | Assertion | Checks {'execute', 'stop_motion', 'initialize', 'arm', 'disarm', 'get_status'} &lt;= {n.name for n in manager.body if isinstance(n, ast.FunctionDef)}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 99 | n.name for n in manager.body if isinstance(n, ast.FunctionDef) | Function or method call | Applies isinstance to n, ast.FunctionDef. | Runs when test_real_command_chain reaches the expression. | isinstance |
| 100 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 | audited = find_class(parse("audited_loco_client"), "R1AuditedLocoClient") | Assignment / annotation | Updates audited from find_class(parse('audited_loco_client'), 'R1AuditedLocoClient'). | Evaluated in test_real_command_chain; state changes may affect later calls. | audited |
| 102 | assert [ast.unparse(b) for b in audited.bases] == ["R1LocoClient"] | Assertion | Checks [ast.unparse(b) for b in audited.bases] == ['R1LocoClient']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 103 | loco = parse("loco_client") | Assignment / annotation | Updates loco from parse('loco_client'). | Evaluated in test_real_command_chain; state changes may affect later calls. | loco |
| 104 | sdk_imports = {n.module for n in ast.walk(loco) if isinstance(n, ast.ImportFrom) and n.module} | Assignment / annotation | Updates sdk_imports from {n.module for n in ast.walk(loco) if isinstance(n, ast.ImportFrom) and n.module}. | Evaluated in test_real_command_chain; state changes may affect later calls. | sdk_imports |
| 105 | assert "unitree_sdk2py.r1.loco.r1_loco_client" in sdk_imports | Assertion | Checks 'unitree_sdk2py.r1.loco.r1_loco_client' in sdk_imports. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | def test_imported_r1robot_matches_the_parsed_contract(): | Function definition | Binds test_imported_r1robot_matches_the_parsed_contract with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_imported_r1robot_matches_the_parsed_contract |
| 109 | """Import the real class in a fresh interpreter (SDK import only; nothing constructed, no DDS).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 110 | if not (UNITREE_PACKAGE / "robot.py").is_file(): | Conditional | Checks not (UNITREE_PACKAGE / 'robot.py').is_file(). | Only the matching branch executes in test_imported_r1robot_matches_the_parsed_contract. | Branch body |
| 111 | pytest.skip("Unitree R1 project not present") | Function or method call | Applies pytest.skip to 'Unitree R1 project not present'. | Runs when test_imported_r1robot_matches_the_parsed_contract reaches the expression. | pytest.skip |
| 112 | script = ( | Assignment / annotation | Updates script from f"import inspect, json, sys\\nsys.path.insert(0, {str(UNITREE_PACKAGE.parent)!r})\\nfrom unitree_r1.robot import R1Robot\\nfrom unitree_r1.command_manager import …. | Evaluated in test_imported_r1robot_matches_the_parsed_contract; state changes may affect later calls. | script |
| 113 | "import inspect, json, sys\\n" | Statement / continuation | Contributes "import inspect, json, sys\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_imported_r1robot_matches_the_parsed_contract; effects depend on adjacent lines. | Enclosing construct |
| 114 | f"sys.path.insert(0, {str(UNITREE_PACKAGE.parent)!r})\\n" | Function or method call | Applies str to UNITREE_PACKAGE.parent. | Runs when test_imported_r1robot_matches_the_parsed_contract reaches the expression. | str |
| 115 | "from unitree_r1.robot import R1Robot\\n" | Statement / continuation | Contributes "from unitree_r1.robot import R1Robot\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_imported_r1robot_matches_the_parsed_contract; effects depend on adjacent lines. | Enclosing construct |
| 116 | "from unitree_r1.command_manager import R1CommandManager\\n" | Statement / continuation | Contributes "from unitree_r1.command_manager import R1CommandManager\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_imported_r1robot_matches_the_parsed_contract; effects depend on adjacent lines. | Enclosing construct |
| 117 | "sig = inspect.signature(R1Robot)\\n" | Statement / continuation | Contributes "sig = inspect.signature(R1Robot)\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_imported_r1robot_matches_the_parsed_contract; effects depend on adjacent lines. | Enclosing construct |
| 118 | "print(json.dumps({'robot': [[p.name, None if p.default is p.empty else p.default] for p in sig.parameters.values()]," | Statement / continuation | Contributes "print(json.dumps({'robot': [[p.name, None if p.default is p.empty else p.default] for p in sig.parameters.values()]," to the surrounding expression, declaration or configuration. | Interpreted in test_imported_r1robot_matches_the_parsed_contract; effects depend on adjacent lines. | Enclosing construct |
| 119 | " 'manager': list(inspect.signature(R1CommandManager).parameters)}))\\n" | Statement / continuation | Contributes " 'manager': list(inspect.signature(R1CommandManager).parameters)}))\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_imported_r1robot_matches_the_parsed_contract; effects depend on adjacent lines. | Enclosing construct |
| 120 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | # No bytecode files may be written into the Unitree project. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 122 | env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"} | Assignment / annotation | Updates env from {**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'}. | Evaluated in test_imported_r1robot_matches_the_parsed_contract; state changes may affect later calls. | env |
| 123 | result = subprocess.run([sys.executable, "-B", "-c", script], capture_output=True, text=True, timeout=120, env=env) | API call | Invokes subprocess.run with the resolved arguments. | [sys.executable, '-B', '-c', script], capture_output=True, text=True, timeout=120, env=env. Runs in test_imported_r1robot_matches_the_parsed_contract. | subprocess.run |
| 124 | if result.returncode != 0: | Conditional | Checks result.returncode != 0. | Only the matching branch executes in test_imported_r1robot_matches_the_parsed_contract. | Branch body |
| 125 | pytest.skip(f"Unitree runtime not importable here: {result.stderr.strip().splitlines()[-1:]}") | Function or method call | Applies pytest.skip to f'Unitree runtime not importable here: {result.stderr.strip().splitlines()[-1:]}'. | Runs when test_imported_r1robot_matches_the_parsed_contract reaches the expression. | pytest.skip |
| 126 | imported = json.loads(result.stdout.strip().splitlines()[-1]) | Assignment / annotation | Updates imported from json.loads(result.stdout.strip().splitlines()[-1]). | Evaluated in test_imported_r1robot_matches_the_parsed_contract; state changes may affect later calls. | imported |
| 127 | parsed = real_r1robot_signature() | Assignment / annotation | Updates parsed from real_r1robot_signature(). | Evaluated in test_imported_r1robot_matches_the_parsed_contract; state changes may affect later calls. | parsed |
| 128 | assert imported["robot"] == [[n, None if p.default is p.empty else p.default] for n, p in parsed.parameters.items()] | Assertion | Checks imported['robot'] == [[n, None if p.default is p.empty else p.default] for n, p in parsed.parameters.items()]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 129 | assert imported["manager"] == ["command_client"] | Assertion | Checks imported['manager'] == ['command_client']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | # ---- configuration: explicit and traceable ------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | def test_config_comes_from_explicit_environment_variables(): | Function definition | Binds test_config_comes_from_explicit_environment_variables with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_config_comes_from_explicit_environment_variables |
| 136 | assert UnitreeR1RuntimeConfig.from_env({}) == UnitreeR1RuntimeConfig() | Assertion | Checks UnitreeR1RuntimeConfig.from_env({}) == UnitreeR1RuntimeConfig(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 137 | empty = UnitreeR1RuntimeConfig.from_env({INTERFACE_ENV: "  "}) | Assignment / annotation | Updates empty from UnitreeR1RuntimeConfig.from_env({INTERFACE_ENV: ' '}). | Evaluated in test_config_comes_from_explicit_environment_variables; state changes may affect later calls. | empty |
| 138 | assert empty.network_interface is None and empty.unavailable_reason() == f"no network interface configured ({INTERFACE_ENV})" | Assertion | Checks empty.network_interface is None and empty.unavailable_reason() == f'no network interface configured ({INTERFACE_ENV})'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 139 | config = UnitreeR1RuntimeConfig.from_env({INTERFACE_ENV: "r1test0", INITIALIZE_DDS_ENV: "true", WORKSPACE_ENV: "/tmp/r1ws"}) | Assignment / annotation | Updates config from UnitreeR1RuntimeConfig.from_env({INTERFACE_ENV: 'r1test0', INITIALIZE_DDS_ENV: 'true', WORKSPACE_ENV: '/tmp/r1ws'}). | Evaluated in test_config_comes_from_explicit_environment_variables; state changes may affect later calls. | config |
| 140 | assert (config.network_interface, config.initialize_dds, config.workspace) == ("r1test0", True, Path("/tmp/r1ws")) | Assertion | Checks (config.network_interface, config.initialize_dds, config.workspace) == ('r1test0', True, Path('/tmp/r1ws')). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 141 | assert config.unavailable_reason() is None | Assertion | Checks config.unavailable_reason() is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 142 | assert UnitreeR1RuntimeConfig().workspace == DEFAULT_WORKSPACE == Path.home() / "robot_project" / "unitree_r1" | Assertion | Checks UnitreeR1RuntimeConfig().workspace == DEFAULT_WORKSPACE == Path.home() / 'robot_project' / 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 143 | assert UnitreeR1RuntimeConfig().initialize_dds is False  # DDS ownership is opt-in, as in the Unitree CLI | Assertion | Checks UnitreeR1RuntimeConfig().initialize_dds is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | def test_no_interface_name_or_workspace_path_is_hard_coded(): | Function definition | Binds test_no_interface_name_or_workspace_path_is_hard_coded with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_no_interface_name_or_workspace_path_is_hard_coded |
| 147 | for path in sorted(UNITREE_DASHBOARD.glob("*.py")): | Iteration | Binds path for members of sorted(UNITREE_DASHBOARD.glob('*.py')). | Repeats the enclosed operations in test_no_interface_name_or_workspace_path_is_hard_coded. | Loop body |
| 148 | for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))): | API call | Invokes path.read_text with the resolved arguments. | encoding='utf-8'. Runs in test_no_interface_name_or_workspace_path_is_hard_coded. | path.read_text |
| 149 | if isinstance(node, ast.Constant) and isinstance(node.value, str): | Conditional | Checks isinstance(node, ast.Constant) and isinstance(node.value, str). | Only the matching branch executes in test_no_interface_name_or_workspace_path_is_hard_coded. | Branch body |
| 150 | value = node.value | Assignment / annotation | Updates value from node.value. | Evaluated in test_no_interface_name_or_workspace_path_is_hard_coded; state changes may affect later calls. | value |
| 151 | assert not INTERFACE_NAME.fullmatch(value), (path.name, value) | Assertion | Checks not INTERFACE_NAME.fullmatch(value). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 152 | assert "/home/" not in value, (path.name, value) | Assertion | Checks '/home/' not in value. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | # ---- runtime factory -------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | @pytest.mark.parametrize("initialize_dds", [False, True]) | Function or method call | Applies pytest.mark.parametrize to 'initialize_dds', [False, True]. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 159 | def test_factory_builds_r1robot_with_the_real_signature(initialize_dds): | Function definition | Binds test_factory_builds_r1robot_with_the_real_signature with arguments initialize_dds . | Defines the callable during module or class initialization; body runs on invocation. | test_factory_builds_r1robot_with_the_real_signature |
| 160 | robot_class = contract_robot_class() | Assignment / annotation | Updates robot_class from contract_robot_class(). | Evaluated in test_factory_builds_r1robot_with_the_real_signature; state changes may affect later calls. | robot_class |
| 161 | loader = RecordingLoader(robot_class) | Assignment / annotation | Updates loader from RecordingLoader(robot_class). | Evaluated in test_factory_builds_r1robot_with_the_real_signature; state changes may affect later calls. | loader |
| 162 | runtime = _factory(loader, initialize_dds=initialize_dds)(enable_commands=False) | Assignment / annotation | Updates runtime from _factory(loader, initialize_dds=initialize_dds)(enable_commands=False). | Evaluated in test_factory_builds_r1robot_with_the_real_signature; state changes may affect later calls. | runtime |
| 163 | assert len(loader.calls) == 1 | Assertion | Checks len(loader.calls) == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 164 | assert runtime.arguments == { | Assertion | Checks runtime.arguments == {'network_interface': TEST_INTERFACE, 'enable_commands': False, 'initialize_dds': initialize_dds, 'audit_enabled': True}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 165 | "network_interface": TEST_INTERFACE, | Statement / continuation | Contributes "network_interface": TEST_INTERFACE, to the surrounding expression, declaration or configuration. | Interpreted in test_factory_builds_r1robot_with_the_real_signature; effects depend on adjacent lines. | Enclosing construct |
| 166 | "enable_commands": False, | Statement / continuation | Contributes "enable_commands": False, to the surrounding expression, declaration or configuration. | Interpreted in test_factory_builds_r1robot_with_the_real_signature; effects depend on adjacent lines. | Enclosing construct |
| 167 | "initialize_dds": initialize_dds, | Statement / continuation | Contributes "initialize_dds": initialize_dds, to the surrounding expression, declaration or configuration. | Interpreted in test_factory_builds_r1robot_with_the_real_signature; effects depend on adjacent lines. | Enclosing construct |
| 168 | "audit_enabled": True, | Statement / continuation | Contributes "audit_enabled": True, to the surrounding expression, declaration or configuration. | Interpreted in test_factory_builds_r1robot_with_the_real_signature; effects depend on adjacent lines. | Enclosing construct |
| 169 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | def test_factory_without_interface_is_unavailable_and_builds_nothing(): | Function definition | Binds test_factory_without_interface_is_unavailable_and_builds_nothing with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_factory_without_interface_is_unavailable_and_builds_nothing |
| 173 | loader = RecordingLoader() | Assignment / annotation | Updates loader from RecordingLoader(). | Evaluated in test_factory_without_interface_is_unavailable_and_builds_nothing; state changes may affect later calls. | loader |
| 174 | with pytest.raises(UnitreeRuntimeUnavailable, match=INTERFACE_ENV): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 175 | _factory(loader, interface=None)(enable_commands=False) | Function or method call | Applies _factory(loader, interface=None) to the configured arguments. | Runs when test_factory_without_interface_is_unavailable_and_builds_nothing reaches the expression. | _factory(loader, interface=None) |
| 176 | assert loader.calls == [] | Assertion | Checks loader.calls == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | def test_the_old_g1_call_would_fail_against_the_real_contract(): | Function definition | Binds test_the_old_g1_call_would_fail_against_the_real_contract with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_old_g1_call_would_fail_against_the_real_contract |
| 180 | """The pre-Stage 09 call R1Robot(enable_commands=...) misses network_interface.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 181 | with pytest.raises(TypeError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 182 | contract_robot_class()(enable_commands=False) | Function or method call | Applies contract_robot_class() to the configured arguments. | Runs when test_the_old_g1_call_would_fail_against_the_real_contract reaches the expression. | contract_robot_class() |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | # ---- adapter: metadata and status never build the runtime -------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | def test_descriptor_is_selectable_for_motions(): | Function definition | Binds test_descriptor_is_selectable_for_motions with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_descriptor_is_selectable_for_motions |
| 189 | """Stage 19: available (motions path); Stage 23: sensors test later; telemetry and teleop pending.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 190 | adapter = UnitreeR1Adapter(runtime_factory=_factory(RecordingLoader())) | Assignment / annotation | Updates adapter from UnitreeR1Adapter(runtime_factory=_factory(RecordingLoader())). | Evaluated in test_descriptor_is_selectable_for_motions; state changes may affect later calls. | adapter |
| 191 | descriptor = adapter.descriptor | Assignment / annotation | Updates descriptor from adapter.descriptor. | Evaluated in test_descriptor_is_selectable_for_motions; state changes may affect later calls. | descriptor |
| 192 | assert descriptor.id == "unitree_r1" | Assertion | Checks descriptor.id == 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 193 | assert descriptor.adapter == "UnitreeR1Adapter" | Assertion | Checks descriptor.adapter == 'UnitreeR1Adapter'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 194 | assert descriptor.integration_state == "available" | Assertion | Checks descriptor.integration_state == 'available'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 195 | assert descriptor.selectable is True | Assertion | Checks descriptor.selectable is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 196 | assert {k: adapter.capability_support(k) for k in ("telemetry", "teleop", "motions", "sensors")} == { | Assertion | Checks {k: adapter.capability_support(k) for k in ('telemetry', 'teleop', 'motions', 'sensors')} == {'telemetry': 'integration_pending', 'teleop': 'integrat…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 197 | # Stage 23: sensors mapped from a loaded runtime's state reader; hardware test later. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 198 | "telemetry": "integration_pending", "teleop": "integration_pending", "motions": "test_later", "sensors": "test_later", | Statement / continuation | Contributes "telemetry": "integration_pending", "teleop": "integration_pending", "motions": "test_later", "sensors": "test_later", to the surrounding expression, declaration or configuration. | Interpreted in test_descriptor_is_selectable_for_motions; effects depend on adjacent lines. | Enclosing construct |
| 199 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | def test_descriptor_reports_implemented_runtime_capabilities(): | Function definition | Binds test_descriptor_reports_implemented_runtime_capabilities with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_descriptor_reports_implemented_runtime_capabilities |
| 203 | capabilities = UnitreeR1Adapter().descriptor.capabilities | Assignment / annotation | Updates capabilities from UnitreeR1Adapter().descriptor.capabilities. | Evaluated in test_descriptor_reports_implemented_runtime_capabilities; state changes may affect later calls. | capabilities |
| 204 | assert (capabilities.telemetry, capabilities.teleop, capabilities.motions, capabilities.sensors) == (True,) * 4 | Assertion | Checks (capabilities.telemetry, capabilities.teleop, capabilities.motions, capabilities.sensors) == (True,) * 4. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 205 | assert (capabilities.perception, capabilities.navigation) == (False,) * 2 | Assertion | Checks (capabilities.perception, capabilities.navigation) == (False,) * 2. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 206 | # Stage 27: arm action service in the R1 project, integration pending (registered, no dashboard path). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 207 | assert capabilities.manipulation is True and UnitreeR1Adapter().capability_support("manipulation") == "integration_pending" | Assertion | Checks capabilities.manipulation is True and UnitreeR1Adapter().capability_support('manipulation') == 'integration_pending'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 208 | assert (capabilities.audio, capabilities.ai) == (False, False) | Assertion | Checks (capabilities.audio, capabilities.ai) == (False, False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 | def test_metadata_capability_and_status_queries_build_no_runtime_even_when_configured(): | Function definition | Binds test_metadata_capability_and_status_queries_build_no_runtime_even_when_configured with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_metadata_capability_and_status_queries_build_no_runtime_even_when_configured |
| 212 | loader = RecordingLoader() | Assignment / annotation | Updates loader from RecordingLoader(). | Evaluated in test_metadata_capability_and_status_queries_build_no_runtime_even_when_configured; state changes may affect later calls. | loader |
| 213 | adapter = UnitreeR1Adapter(runtime_factory=_factory(loader)) | Assignment / annotation | Updates adapter from UnitreeR1Adapter(runtime_factory=_factory(loader)). | Evaluated in test_metadata_capability_and_status_queries_build_no_runtime_even_when_configured; state changes may affect later calls. | adapter |
| 214 | adapter.descriptor, adapter.capabilities(), adapter.runtime_status(), adapter.get_runtime_status() | Function or method call | Applies adapter.capabilities to the configured arguments. | Runs when test_metadata_capability_and_status_queries_build_no_runtime_even_when_configured reaches the expression. | adapter.capabilities |
| 215 | for key in ("telemetry", "teleop"): | Iteration | Binds key for members of ('telemetry', 'teleop'). | Repeats the enclosed operations in test_metadata_capability_and_status_queries_build_no_runtime_even_when_configured. | Loop body |
| 216 | assert adapter.availability(key).error_code == "ROBOT_INTEGRATION_PENDING" | Assertion | Checks adapter.availability(key).error_code == 'ROBOT_INTEGRATION_PENDING'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 217 | assert adapter.availability("motions").error_code == "CAPABILITY_UNAVAILABLE"  # unbound: no guard yet | Assertion | Checks adapter.availability('motions').error_code == 'CAPABILITY_UNAVAILABLE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 218 | assert loader.calls == [] and adapter.runtime_loaded is False | Assertion | Checks loader.calls == [] and adapter.runtime_loaded is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 219 | status = adapter.runtime_status() | Assignment / annotation | Updates status from adapter.runtime_status(). | Evaluated in test_metadata_capability_and_status_queries_build_no_runtime_even_when_configured; state changes may affect later calls. | status |
| 220 | assert status.loaded is False and status.attached is False and status.physical_commands_enabled is False | Assertion | Checks status.loaded is False and status.attached is False and (status.physical_commands_enabled is False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 221 | assert status.detail == f"R1Robot runtime not loaded (lazy; interface {TEST_INTERFACE}, DDS not initialized by this process)" | Assertion | Checks status.detail == f'R1Robot runtime not loaded (lazy; interface {TEST_INTERFACE}, DDS not initialized by this process)'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | def test_missing_interface_is_a_clean_unavailable_state(): | Function definition | Binds test_missing_interface_is_a_clean_unavailable_state with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_missing_interface_is_a_clean_unavailable_state |
| 225 | loader = RecordingLoader() | Assignment / annotation | Updates loader from RecordingLoader(). | Evaluated in test_missing_interface_is_a_clean_unavailable_state; state changes may affect later calls. | loader |
| 226 | adapter = UnitreeR1Adapter(runtime_factory=_factory(loader, interface=None), command_execution_enabled=True) | Assignment / annotation | Updates adapter from UnitreeR1Adapter(runtime_factory=_factory(loader, interface=None), command_execution_enabled=True). | Evaluated in test_missing_interface_is_a_clean_unavailable_state; state changes may affect later calls. | adapter |
| 227 | assert INTERFACE_ENV in adapter.runtime_status().detail | Assertion | Checks INTERFACE_ENV in adapter.runtime_status().detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 228 | with pytest.raises(UnitreeRuntimeUnavailable): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 229 | adapter.get_runtime() | Function or method call | Applies adapter.get_runtime to the configured arguments. | Runs when test_missing_interface_is_a_clean_unavailable_state reaches the expression. | adapter.get_runtime |
| 230 | with pytest.raises(UnitreeRuntimeUnavailable): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 231 | adapter.execute_command("stop") | Function or method call | Applies adapter.execute_command to 'stop'. | Runs when test_missing_interface_is_a_clean_unavailable_state reaches the expression. | adapter.execute_command |
| 232 | assert adapter.runtime_loaded is False and loader.calls == [] | Assertion | Checks adapter.runtime_loaded is False and loader.calls == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 233 | assert adapter.get_runtime_status()["network_interface"] is None | Assertion | Checks adapter.get_runtime_status()['network_interface'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | def test_commands_disabled_by_default_without_runtime_creation(): | Function definition | Binds test_commands_disabled_by_default_without_runtime_creation with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_commands_disabled_by_default_without_runtime_creation |
| 237 | loader = RecordingLoader() | Assignment / annotation | Updates loader from RecordingLoader(). | Evaluated in test_commands_disabled_by_default_without_runtime_creation; state changes may affect later calls. | loader |
| 238 | adapter = UnitreeR1Adapter(runtime_factory=_factory(loader)) | Assignment / annotation | Updates adapter from UnitreeR1Adapter(runtime_factory=_factory(loader)). | Evaluated in test_commands_disabled_by_default_without_runtime_creation; state changes may affect later calls. | adapter |
| 239 | with pytest.raises(PermissionError, match="command execution is disabled"): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 240 | adapter.execute_command("start") | Function or method call | Applies adapter.execute_command to 'start'. | Runs when test_commands_disabled_by_default_without_runtime_creation reaches the expression. | adapter.execute_command |
| 241 | assert loader.calls == [] and adapter.runtime_loaded is False | Assertion | Checks loader.calls == [] and adapter.runtime_loaded is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 244 | def test_attach_refuses_and_never_builds_the_runtime(): | Function definition | Binds test_attach_refuses_and_never_builds_the_runtime with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_attach_refuses_and_never_builds_the_runtime |
| 245 | from app.robots.paths import AdapterAttachError | Python import | from app.robots.paths import AdapterAttachError | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | loader = RecordingLoader() | Assignment / annotation | Updates loader from RecordingLoader(). | Evaluated in test_attach_refuses_and_never_builds_the_runtime; state changes may affect later calls. | loader |
| 248 | adapter = UnitreeR1Adapter(runtime_factory=_factory(loader)) | Assignment / annotation | Updates adapter from UnitreeR1Adapter(runtime_factory=_factory(loader)). | Evaluated in test_attach_refuses_and_never_builds_the_runtime; state changes may affect later calls. | adapter |
| 249 | with pytest.raises(AdapterAttachError, match="G35"): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 250 | adapter.attach(None)  # type: ignore[arg-type] | Function or method call | Applies adapter.attach to None. | Runs when test_attach_refuses_and_never_builds_the_runtime reaches the expression. | adapter.attach |
| 251 | assert loader.calls == [] and adapter.paths.runtime is None | Assertion | Checks loader.calls == [] and adapter.paths.runtime is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | # ---- adapter: commands route through the real R1CommandManager ------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 255 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 256 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 257 | def test_enabled_adapter_routes_through_the_real_command_manager(): | Function definition | Binds test_enabled_adapter_routes_through_the_real_command_manager with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_enabled_adapter_routes_through_the_real_command_manager |
| 258 | """Test-only enabled adapter: the real R1CommandManager receives the command.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 259 | robot_class = contract_robot_class() | Assignment / annotation | Updates robot_class from contract_robot_class(). | Evaluated in test_enabled_adapter_routes_through_the_real_command_manager; state changes may affect later calls. | robot_class |
| 260 | adapter = UnitreeR1Adapter(runtime_factory=_factory(RecordingLoader(robot_class)), command_execution_enabled=True) | Assignment / annotation | Updates adapter from UnitreeR1Adapter(runtime_factory=_factory(RecordingLoader(robot_class)), command_execution_enabled=True). | Evaluated in test_enabled_adapter_routes_through_the_real_command_manager; state changes may affect later calls. | adapter |
| 261 | result = adapter.execute_command("stop") | Assignment / annotation | Updates result from adapter.execute_command('stop'). | Evaluated in test_enabled_adapter_routes_through_the_real_command_manager; state changes may affect later calls. | result |
| 262 | runtime = adapter.get_runtime() | Assignment / annotation | Updates runtime from adapter.get_runtime(). | Evaluated in test_enabled_adapter_routes_through_the_real_command_manager; state changes may affect later calls. | runtime |
| 263 | assert type(runtime.command).__name__ == "R1CommandManager" | Assertion | Checks type(runtime.command).__name__ == 'R1CommandManager'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 264 | assert runtime.command.last_command == "stop" | Assertion | Checks runtime.command.last_command == 'stop'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 265 | assert runtime.command_client.calls == [("stop_motion", "primary")] | Assertion | Checks runtime.command_client.calls == [('stop_motion', 'primary')]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 266 | assert result == {"called": "stop_motion"} | Assertion | Checks result == {'called': 'stop_motion'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 267 | assert runtime.arguments["enable_commands"] is True | Assertion | Checks runtime.arguments['enable_commands'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 | def test_runtime_is_built_once_even_under_concurrent_requests(): | Function definition | Binds test_runtime_is_built_once_even_under_concurrent_requests with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_runtime_is_built_once_even_under_concurrent_requests |
| 271 | robot_class = contract_robot_class() | Assignment / annotation | Updates robot_class from contract_robot_class(). | Evaluated in test_runtime_is_built_once_even_under_concurrent_requests; state changes may affect later calls. | robot_class |
| 272 | loader = RecordingLoader(robot_class) | Assignment / annotation | Updates loader from RecordingLoader(robot_class). | Evaluated in test_runtime_is_built_once_even_under_concurrent_requests; state changes may affect later calls. | loader |
| 273 | adapter = UnitreeR1Adapter(runtime_factory=_factory(loader), command_execution_enabled=True) | Assignment / annotation | Updates adapter from UnitreeR1Adapter(runtime_factory=_factory(loader), command_execution_enabled=True). | Evaluated in test_runtime_is_built_once_even_under_concurrent_requests; state changes may affect later calls. | adapter |
| 274 | threads = [threading.Thread(target=adapter.get_runtime) for _ in range(8)] | Assignment / annotation | Updates threads from [threading.Thread(target=adapter.get_runtime) for _ in range(8)]. | Evaluated in test_runtime_is_built_once_even_under_concurrent_requests; state changes may affect later calls. | threads |
| 275 | for t in threads: | Iteration | Binds t for members of threads. | Repeats the enclosed operations in test_runtime_is_built_once_even_under_concurrent_requests. | Loop body |
| 276 | t.start() | Function or method call | Applies t.start to the configured arguments. | Runs when test_runtime_is_built_once_even_under_concurrent_requests reaches the expression. | t.start |
| 277 | for t in threads: | Iteration | Binds t for members of threads. | Repeats the enclosed operations in test_runtime_is_built_once_even_under_concurrent_requests. | Loop body |
| 278 | t.join() | Function or method call | Applies t.join to the configured arguments. | Runs when test_runtime_is_built_once_even_under_concurrent_requests reaches the expression. | t.join |
| 279 | adapter.execute_command("wave_hand", continuous=False) | Function or method call | Applies adapter.execute_command to 'wave_hand'. | Runs when test_runtime_is_built_once_even_under_concurrent_requests reaches the expression. | adapter.execute_command |
| 280 | assert len(loader.calls) == 1 and len(robot_class.instances) == 1 | Assertion | Checks len(loader.calls) == 1 and len(robot_class.instances) == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 281 | assert robot_class.instances[0].command_client.calls == [("wave_hand", False)] | Assertion | Checks robot_class.instances[0].command_client.calls == [('wave_hand', False)]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 282 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 283 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 284 | def test_loaded_runtime_status_uses_existing_facade(): | Function definition | Binds test_loaded_runtime_status_uses_existing_facade with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_loaded_runtime_status_uses_existing_facade |
| 285 | adapter = UnitreeR1Adapter(runtime_factory=_factory(RecordingLoader(contract_robot_class())), command_execution_enabled=True) | Assignment / annotation | Updates adapter from UnitreeR1Adapter(runtime_factory=_factory(RecordingLoader(contract_robot_class())), command_execution_enabled=True). | Evaluated in test_loaded_runtime_status_uses_existing_facade; state changes may affect later calls. | adapter |
| 286 | adapter.get_runtime() | Function or method call | Applies adapter.get_runtime to the configured arguments. | Runs when test_loaded_runtime_status_uses_existing_facade reaches the expression. | adapter.get_runtime |
| 287 | status = adapter.get_runtime_status() | Assignment / annotation | Updates status from adapter.get_runtime_status(). | Evaluated in test_loaded_runtime_status_uses_existing_facade; state changes may affect later calls. | status |
| 288 | assert status["runtime_loaded"] is True and status["runtime_status"] == "loaded" | Assertion | Checks status['runtime_loaded'] is True and status['runtime_status'] == 'loaded'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 289 | assert status["command_execution_enabled"] is True | Assertion | Checks status['command_execution_enabled'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 290 | assert status["system"]["network_interface"] == TEST_INTERFACE | Assertion | Checks status['system']['network_interface'] == TEST_INTERFACE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 291 | assert status["system"]["command"]["enable_commands"] is True | Assertion | Checks status['system']['command']['enable_commands'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 292 | typed = adapter.runtime_status() | Assignment / annotation | Updates typed from adapter.runtime_status(). | Evaluated in test_loaded_runtime_status_uses_existing_facade; state changes may affect later calls. | typed |
| 293 | assert typed.loaded is True and typed.attached is False and typed.physical_commands_enabled is True | Assertion | Checks typed.loaded is True and typed.attached is False and (typed.physical_commands_enabled is True). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 294 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 295 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 296 | def test_physical_execution_remains_test_later(): | Function definition | Binds test_physical_execution_remains_test_later with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_physical_execution_remains_test_later |
| 297 | status = UnitreeR1Adapter().get_runtime_status() | Assignment / annotation | Updates status from UnitreeR1Adapter().get_runtime_status(). | Evaluated in test_physical_execution_remains_test_later; state changes may affect later calls. | status |
| 298 | assert status["hardware_tested"] is False | Assertion | Checks status['hardware_tested'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 299 | assert status["physical_execution"] == "test_later" | Assertion | Checks status['physical_execution'] == 'test_later'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 300 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 301 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 302 | # ---- dashboard package boundary ----------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 303 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 304 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 305 | RUNTIME_CLASSES = {"R1Robot", "R1CommandManager", "R1AuditedLocoClient", "R1LocoClient", "R1StateReader"} | Assignment / annotation | Updates RUNTIME_CLASSES from {'R1Robot', 'R1CommandManager', 'R1AuditedLocoClient', 'R1LocoClient', 'R1StateReader'}. | Evaluated in module / file scope; state changes may affect later calls. | RUNTIME_CLASSES |
| 306 | # Command names of R1CommandManager.execute() (and aliases). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 307 | R1_COMMANDS = {"damp", "stance", "start", "lie_to_stand", "stand_to_lie", "zero_torque", "move", "set_velocity", | Assignment / annotation | Updates R1_COMMANDS from {'damp', 'stance', 'start', 'lie_to_stand', 'stand_to_lie', 'zero_torque', 'move', 'set_velocity', 'stop_motion', 'wave_hand', 'shake_hand', 'stop', 'velocity'…. | Evaluated in module / file scope; state changes may affect later calls. | R1_COMMANDS |
| 308 | "stop_motion", "wave_hand", "shake_hand", "stop", "velocity", "wave", "shake"} | Statement / continuation | Contributes "stop_motion", "wave_hand", "shake_hand", "stop", "velocity", "wave", "shake"} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 309 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 310 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 311 | def test_dashboard_copies_no_unitree_runtime_class_and_adds_no_dispatcher(): | Function definition | Binds test_dashboard_copies_no_unitree_runtime_class_and_adds_no_dispatcher with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_dashboard_copies_no_unitree_runtime_class_and_adds_no_dispatcher |
| 312 | for path in sorted(APP_DIR.rglob("*.py")): | Iteration | Binds path for members of sorted(APP_DIR.rglob('*.py')). | Repeats the enclosed operations in test_dashboard_copies_no_unitree_runtime_class_and_adds_no_dispatcher. | Loop body |
| 313 | tree = ast.parse(path.read_text(encoding="utf-8")) | API call | Invokes path.read_text with the resolved arguments. | encoding='utf-8'. Runs in test_dashboard_copies_no_unitree_runtime_class_and_adds_no_dispatcher. | path.read_text |
| 314 | for node in ast.walk(tree): | Iteration | Binds node for members of ast.walk(tree). | Repeats the enclosed operations in test_dashboard_copies_no_unitree_runtime_class_and_adds_no_dispatcher. | Loop body |
| 315 | if isinstance(node, ast.ClassDef): | Conditional | Checks isinstance(node, ast.ClassDef). | Only the matching branch executes in test_dashboard_copies_no_unitree_runtime_class_and_adds_no_dispatcher. | Branch body |
| 316 | assert node.name not in RUNTIME_CLASSES, path | Assertion | Checks node.name not in RUNTIME_CLASSES. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 317 | assert not ("Unitree" in node.name and "Command" in node.name), (path, node.name) | Assertion | Checks not ('Unitree' in node.name and 'Command' in node.name). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 318 | # No dispatch table: no R1 command name appears as a dict key or comparison in the package. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 319 | for path in sorted(UNITREE_DASHBOARD.glob("*.py")): | Iteration | Binds path for members of sorted(UNITREE_DASHBOARD.glob('*.py')). | Repeats the enclosed operations in test_dashboard_copies_no_unitree_runtime_class_and_adds_no_dispatcher. | Loop body |
| 320 | for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))): | API call | Invokes path.read_text with the resolved arguments. | encoding='utf-8'. Runs in test_dashboard_copies_no_unitree_runtime_class_and_adds_no_dispatcher. | path.read_text |
| 321 | if isinstance(node, ast.Dict): | Conditional | Checks isinstance(node, ast.Dict). | Only the matching branch executes in test_dashboard_copies_no_unitree_runtime_class_and_adds_no_dispatcher. | Branch body |
| 322 | keys = {k.value for k in node.keys if isinstance(k, ast.Constant)} | Assignment / annotation | Updates keys from {k.value for k in node.keys if isinstance(k, ast.Constant)}. | Evaluated in test_dashboard_copies_no_unitree_runtime_class_and_adds_no_dispatcher; state changes may affect later calls. | keys |
| 323 | assert not keys & R1_COMMANDS, (path.name, keys & R1_COMMANDS) | Assertion | Checks not keys & R1_COMMANDS. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 324 | if isinstance(node, ast.Compare): | Conditional | Checks isinstance(node, ast.Compare). | Only the matching branch executes in test_dashboard_copies_no_unitree_runtime_class_and_adds_no_dispatcher. | Branch body |
| 325 | consts = {c.value for c in [node.left, *node.comparators] if isinstance(c, ast.Constant)} | Assignment / annotation | Updates consts from {c.value for c in [node.left, *node.comparators] if isinstance(c, ast.Constant)}. | Evaluated in test_dashboard_copies_no_unitree_runtime_class_and_adds_no_dispatcher; state changes may affect later calls. | consts |
| 326 | assert not consts & R1_COMMANDS, (path.name, consts & R1_COMMANDS) | Assertion | Checks not consts & R1_COMMANDS. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 327 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 328 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 329 | def test_adapter_never_calls_runtime_lifecycle_or_motion_methods_itself(): | Function definition | Binds test_adapter_never_calls_runtime_lifecycle_or_motion_methods_itself with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_adapter_never_calls_runtime_lifecycle_or_motion_methods_itself |
| 330 | """The adapter only builds the runtime and forwards to runtime.command.execute().""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 331 | tree = ast.parse((UNITREE_DASHBOARD / "adapter.py").read_text(encoding="utf-8")) | API call | Invokes (UNITREE_DASHBOARD / 'adapter.py').read_text with the resolved arguments. | encoding='utf-8'. Runs in test_adapter_never_calls_runtime_lifecycle_or_motion_methods_itself. | (UNITREE_DASHBOARD / 'adapter.py').read_text |
| 332 | called = {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)} | Assignment / annotation | Updates called from {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}. | Evaluated in test_adapter_never_calls_runtime_lifecycle_or_motion_methods_itself; state changes may affect later calls. | called |
| 333 | assert not called & {"start", "start_state_reader", "stop_move", "stop_motion", "damp", "move", "arm", | Assertion | Checks not called & {'start', 'start_state_reader', 'stop_move', 'stop_motion', 'damp', 'move', 'arm', 'initialize_commands', 'zero_torque'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 334 | "initialize_commands", "zero_torque"} | Statement / continuation | Contributes "initialize_commands", "zero_torque"} to the surrounding expression, declaration or configuration. | Interpreted in test_adapter_never_calls_runtime_lifecycle_or_motion_methods_itself; effects depend on adjacent lines. | Enclosing construct |
| 335 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 336 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 337 | def test_importing_the_package_imports_no_unitree_runtime(): | Function definition | Binds test_importing_the_package_imports_no_unitree_runtime with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_importing_the_package_imports_no_unitree_runtime |
| 338 | script = ( | Assignment / annotation | Updates script from "import json, sys\\nimport app.robots.unitree_r1 as pkg\\na = pkg.UnitreeR1Adapter(); a.descriptor; a.capabilities(); a.runtime_status(); a.get_runtime_status()\\…. | Evaluated in test_importing_the_package_imports_no_unitree_runtime; state changes may affect later calls. | script |
| 339 | "import json, sys\\n" | Statement / continuation | Contributes "import json, sys\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_importing_the_package_imports_no_unitree_runtime; effects depend on adjacent lines. | Enclosing construct |
| 340 | "import app.robots.unitree_r1 as pkg\\n" | Statement / continuation | Contributes "import app.robots.unitree_r1 as pkg\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_importing_the_package_imports_no_unitree_runtime; effects depend on adjacent lines. | Enclosing construct |
| 341 | "a = pkg.UnitreeR1Adapter(); a.descriptor; a.capabilities(); a.runtime_status(); a.get_runtime_status()\\n" | Statement / continuation | Contributes "a = pkg.UnitreeR1Adapter(); a.descriptor; a.capabilities(); a.runtime_status(); a.get_runtime_status()\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_importing_the_package_imports_no_unitree_runtime; effects depend on adjacent lines. | Enclosing construct |
| 342 | "print(json.dumps(sorted(m for m in sys.modules if m.split('.')[0] in ('unitree_r1', 'unitree_sdk2py', 'cyclonedds'))))\\n" | Statement / continuation | Contributes "print(json.dumps(sorted(m for m in sys.modules if m.split('.')[0] in ('unitree_r1', 'unitree_sdk2py', 'cyclonedds'))))\\n" to the surrounding expression, declaration or configuration. | Interpreted in test_importing_the_package_imports_no_unitree_runtime; effects depend on adjacent lines. | Enclosing construct |
| 343 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 344 | env = {**os.environ, "PYTHONPATH": str(APP_DIR.parent), INTERFACE_ENV: "r1test0", INITIALIZE_DDS_ENV: "true"} | Assignment / annotation | Updates env from {**os.environ, 'PYTHONPATH': str(APP_DIR.parent), INTERFACE_ENV: 'r1test0', INITIALIZE_DDS_ENV: 'true'}. | Evaluated in test_importing_the_package_imports_no_unitree_runtime; state changes may affect later calls. | env |
| 345 | result = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True, timeout=60, env=env, cwd=APP_DIR.parent) | API call | Invokes subprocess.run with the resolved arguments. | [sys.executable, '-c', script], capture_output=True, text=True, timeout=60, env=env, cwd=APP_DIR.parent. Runs in test_importing_the_package_imports_no_unitree_runtime. | subprocess.run |
| 346 | assert result.returncode == 0, result.stderr | Assertion | Checks result.returncode == 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 347 | assert json.loads(result.stdout.strip().splitlines()[-1]) == [] | Assertion | Checks json.loads(result.stdout.strip().splitlines()[-1]) == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-b0fbb1447a4450"></a>

#### 10.439 Booster_T2/dashboard/backend/tests/unitree_contract.py

- Package and format — · python · test/development. 137 lines.
- Role Real Unitree R1 runtime contract for dashboard tests (Stage 09, gap G1)..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/dashboard/backend/tests/test_adapter_framework.py](part_044.md#f-f44f6f78f595d2), [Booster_T2/dashboard/backend/tests/test_booster_integration.py](part_045.md#f-c5ee47a57be6d5), [Booster_T2/dashboard/backend/tests/test_health_status.py](part_046.md#f-90f1d07026abeb), [Booster_T2/dashboard/backend/tests/test_motion_execution.py](part_047.md#f-20e5d153e74592), [Booster_T2/dashboard/backend/tests/test_motions_bridge.py](part_047.md#f-93d19be14e52d7), [Booster_T2/dashboard/backend/tests/test_physical_policy.py](part_048.md#f-16f789b76a75ef), [Booster_T2/dashboard/backend/tests/test_runtime_manager.py](part_048.md#f-f899ae9bc4ab3b), [Booster_T2/dashboard/backend/tests/test_teleop_bridge.py](#f-1c36c1fe5abd21), [Booster_T2/dashboard/backend/tests/test_unitree_r1_adapter.py](#f-51439be2348cd7).
- Definitions require_unitree_source L31, parse L36, find_class L41, find_method L45, real_r1robot_signature L49, load_real_command_manager L75, RecordingLocoClient L84, contract_robot_class L105, RecordingLoader L126, __init__ L87, is_armed L92, get_posture_state L95, __getattr__ L98, ContractR1Robot L109, __init__ L129, __call__ L133, record L99, __init__ L112, get_system_status L120.

**Original source with line numbers**

```python
    1  """Real Unitree R1 runtime contract for dashboard tests (Stage 09, gap G1).
    2  
    3  Stage 01 found that the old adapter tests used a fake runtime with a
    4  different constructor, which hid a real ``TypeError``. These helpers take the
    5  contract from the real source in ``~/robot_project/unitree_r1`` instead:
    6  
    7  * ``real_r1robot_signature()`` parses ``R1Robot.__init__`` from robot.py (AST:
    8    nothing is imported, no SDK, no DDS);
    9  * ``contract_robot_class()`` builds a stand-in whose constructor binds its
   10    arguments against that real signature, so a factory passing wrong or
   11    missing arguments fails exactly as the real class would;
   12  * ``load_real_command_manager()`` loads the real ``R1CommandManager`` from
   13    its file (it imports nothing), so routing tests reach the real authority.
   14  """
   15  
   16  from __future__ import annotations
   17  
   18  import ast
   19  import importlib.util
   20  import inspect
   21  import os
   22  from pathlib import Path
   23  from typing import Any, Callable, Optional
   24  
   25  import pytest
   26  
   27  UNITREE_ROOT = Path(os.environ.get("UNITREE_R1_ROOT", "") or Path.home() / "robot_project" / "unitree_r1").expanduser()
   28  UNITREE_PACKAGE = UNITREE_ROOT / "src" / "unitree_r1"
   29  
   30  
   31  def require_unitree_source() -> None:
   32      if not (UNITREE_PACKAGE / "robot.py").is_file():
   33          pytest.skip(f"Unitree R1 project not found at {UNITREE_ROOT}")
   34  
   35  
   36  def parse(module: str) -> ast.Module:
   37      require_unitree_source()
   38      return ast.parse((UNITREE_PACKAGE / f"{module}.py").read_text(encoding="utf-8"))
   39  
   40  
   41  def find_class(tree: ast.Module, name: str) -> ast.ClassDef:
   42      return next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == name)
   43  
   44  
   45  def find_method(cls: ast.ClassDef, name: str) -> ast.FunctionDef:
   46      return next(n for n in cls.body if isinstance(n, ast.FunctionDef) and n.name == name)
   47  
   48  
   49  def real_r1robot_signature() -> inspect.Signature:
   50      """``R1Robot.__init__`` signature (without ``self``) from the real source."""
   51      init = find_method(find_class(parse("robot"), "R1Robot"), "__init__")
   52      args = init.args
   53      positional = args.args[1:]  # drop self
   54      defaults = [ast.literal_eval(d) for d in args.defaults]
   55      first_default = len(positional) - len(defaults)
   56      params = [
   57          inspect.Parameter(
   58              a.arg,
   59              inspect.Parameter.POSITIONAL_OR_KEYWORD,
   60              default=defaults[i - first_default] if i >= first_default else inspect.Parameter.empty,
   61          )
   62          for i, a in enumerate(positional)
   63      ]
   64      params += [
   65          inspect.Parameter(
   66              a.arg,
   67              inspect.Parameter.KEYWORD_ONLY,
   68              default=ast.literal_eval(d) if d is not None else inspect.Parameter.empty,
   69          )
   70          for a, d in zip(args.kwonlyargs, args.kw_defaults)
   71      ]
   72      return inspect.Signature(params)
   73  
   74  
   75  def load_real_command_manager() -> type:
   76      require_unitree_source()
   77      spec = importlib.util.spec_from_file_location("r1_command_manager_under_test", UNITREE_PACKAGE / "command_manager.py")
   78      module = importlib.util.module_from_spec(spec)
   79      assert spec.loader is not None
   80      spec.loader.exec_module(module)
   81      return module.R1CommandManager
   82  
   83  
   84  class RecordingLocoClient:
   85      """Stands in for R1AuditedLocoClient below the real R1CommandManager (no SDK)."""
   86  
   87      def __init__(self, enable_commands: bool) -> None:
   88          self.enable_commands = enable_commands
   89          self.initialized = False
   90          self.calls: list[tuple] = []
   91  
   92      def is_armed(self) -> bool:
   93          return False
   94  
   95      def get_posture_state(self) -> str:
   96          return "UNKNOWN"
   97  
   98      def __getattr__(self, name: str) -> Callable[..., Any]:
   99          def record(*args: Any) -> dict:
  100              self.calls.append((name, *args))
  101              return {"called": name}
  102          return record
  103  
  104  
  105  def contract_robot_class(command_manager: Optional[type] = None) -> type:
  106      """A stand-in for R1Robot whose constructor accepts exactly the real signature."""
  107      signature = real_r1robot_signature()
  108  
  109      class ContractR1Robot:
  110          instances: list["ContractR1Robot"] = []
  111  
  112          def __init__(self, *args: Any, **kwargs: Any) -> None:
  113              bound = signature.bind(*args, **kwargs)  # TypeError on any mismatch
  114              bound.apply_defaults()
  115              self.arguments = dict(bound.arguments)
  116              self.command_client = RecordingLocoClient(bool(self.arguments["enable_commands"]))
  117              self.command = (command_manager or load_real_command_manager())(command_client=self.command_client)
  118              ContractR1Robot.instances.append(self)
  119  
  120          def get_system_status(self) -> dict:
  121              return {"network_interface": self.arguments["network_interface"], "command": self.command.get_status()}
  122  
  123      return ContractR1Robot
  124  
  125  
  126  class RecordingLoader:
  127      """robot_class_loader spy: records every load (a load means a runtime is being built)."""
  128  
  129      def __init__(self, robot_class: Optional[type] = None) -> None:
  130          self.robot_class = robot_class
  131          self.calls: list[Any] = []
  132  
  133      def __call__(self, config: Any) -> type:
  134          self.calls.append(config)
  135          if self.robot_class is None:
  136              raise AssertionError("R1Robot must not be constructed here")
  137          return self.robot_class
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Real Unitree R1 runtime contract for dashboard tests (Stage 09, gap G1). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Stage 01 found that the old adapter tests used a fake runtime with a | Statement / continuation | Contributes Stage 01 found that the old adapter tests used a fake runtime with a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | different constructor, which hid a real ``TypeError``. These helpers take the | Statement / continuation | Contributes different constructor, which hid a real ``TypeError``. These helpers take the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | contract from the real source in ``~/robot_project/unitree_r1`` instead: | Statement / continuation | Contributes contract from the real source in ``~/robot_project/unitree_r1`` instead: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | * ``real_r1robot_signature()`` parses ``R1Robot.__init__`` from robot.py (AST: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | nothing is imported, no SDK, no DDS); | Statement / continuation | Contributes nothing is imported, no SDK, no DDS); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | * ``contract_robot_class()`` builds a stand-in whose constructor binds its | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | arguments against that real signature, so a factory passing wrong or | Statement / continuation | Contributes arguments against that real signature, so a factory passing wrong or to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | missing arguments fails exactly as the real class would; | Statement / continuation | Contributes missing arguments fails exactly as the real class would; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | * ``load_real_command_manager()`` loads the real ``R1CommandManager`` from | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | its file (it imports nothing), so routing tests reach the real authority. | Statement / continuation | Contributes its file (it imports nothing), so routing tests reach the real authority. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | import importlib.util | Python import | import importlib.util | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | import inspect | Python import | import inspect | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from typing import Any, Callable, Optional | Python import | from typing import Any, Callable, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | UNITREE_ROOT = Path(os.environ.get("UNITREE_R1_ROOT", "") or Path.home() / "robot_project" / "unitree_r1").expanduser() | Assignment / annotation | Updates UNITREE_ROOT from Path(os.environ.get('UNITREE_R1_ROOT', '') or Path.home() / 'robot_project' / 'unitree_r1').expanduser(). | Evaluated in module / file scope; state changes may affect later calls. | UNITREE_ROOT |
| 28 | UNITREE_PACKAGE = UNITREE_ROOT / "src" / "unitree_r1" | Assignment / annotation | Updates UNITREE_PACKAGE from UNITREE_ROOT / 'src' / 'unitree_r1'. | Evaluated in module / file scope; state changes may affect later calls. | UNITREE_PACKAGE |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | def require_unitree_source() -&gt; None: | Function definition | Binds require_unitree_source with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | require_unitree_source |
| 32 | if not (UNITREE_PACKAGE / "robot.py").is_file(): | Conditional | Checks not (UNITREE_PACKAGE / 'robot.py').is_file(). | Only the matching branch executes in require_unitree_source. | Branch body |
| 33 | pytest.skip(f"Unitree R1 project not found at {UNITREE_ROOT}") | Function or method call | Applies pytest.skip to f'Unitree R1 project not found at {UNITREE_ROOT}'. | Runs when require_unitree_source reaches the expression. | pytest.skip |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | def parse(module: str) -&gt; ast.Module: | Function definition | Binds parse with arguments module: str . | Defines the callable during module or class initialization; body runs on invocation. | parse |
| 37 | require_unitree_source() | Function or method call | Applies require_unitree_source to the configured arguments. | Runs when parse reaches the expression. | require_unitree_source |
| 38 | return ast.parse((UNITREE_PACKAGE / f"{module}.py").read_text(encoding="utf-8")) | API call | Invokes (UNITREE_PACKAGE / f'{module}.py').read_text with the resolved arguments. | encoding='utf-8'. Runs in parse. | (UNITREE_PACKAGE / f'{module}.py').read_text |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | def find_class(tree: ast.Module, name: str) -&gt; ast.ClassDef: | Function definition | Binds find_class with arguments tree: ast.Module, name: str . | Defines the callable during module or class initialization; body runs on invocation. | find_class |
| 42 | return next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == name) | Return | Exits with next((n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == name)). | Control and any result return to the caller. | Caller |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | def find_method(cls: ast.ClassDef, name: str) -&gt; ast.FunctionDef: | Function definition | Binds find_method with arguments cls: ast.ClassDef, name: str . | Defines the callable during module or class initialization; body runs on invocation. | find_method |
| 46 | return next(n for n in cls.body if isinstance(n, ast.FunctionDef) and n.name == name) | Return | Exits with next((n for n in cls.body if isinstance(n, ast.FunctionDef) and n.name == name)). | Control and any result return to the caller. | Caller |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | def real_r1robot_signature() -&gt; inspect.Signature: | Function definition | Binds real_r1robot_signature with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | real_r1robot_signature |
| 50 | """``R1Robot.__init__`` signature (without ``self``) from the real source.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 51 | init = find_method(find_class(parse("robot"), "R1Robot"), "__init__") | Assignment / annotation | Updates init from find_method(find_class(parse('robot'), 'R1Robot'), '__init__'). | Evaluated in real_r1robot_signature; state changes may affect later calls. | init |
| 52 | args = init.args | Assignment / annotation | Updates args from init.args. | Evaluated in real_r1robot_signature; state changes may affect later calls. | args |
| 53 | positional = args.args[1:]  # drop self | Assignment / annotation | Updates positional from args.args[1:]. | Evaluated in real_r1robot_signature; state changes may affect later calls. | positional |
| 54 | defaults = [ast.literal_eval(d) for d in args.defaults] | Assignment / annotation | Updates defaults from [ast.literal_eval(d) for d in args.defaults]. | Evaluated in real_r1robot_signature; state changes may affect later calls. | defaults |
| 55 | first_default = len(positional) - len(defaults) | Assignment / annotation | Updates first_default from len(positional) - len(defaults). | Evaluated in real_r1robot_signature; state changes may affect later calls. | first_default |
| 56 | params = [ | Assignment / annotation | Updates params from [inspect.Parameter(a.arg, inspect.Parameter.POSITIONAL_OR_KEYWORD, default=defaults[i - first_default] if i &gt;= first_default else inspect.Parameter.empty) for …. | Evaluated in real_r1robot_signature; state changes may affect later calls. | params |
| 57 | inspect.Parameter( | Function or method call | Applies inspect.Parameter to a.arg, inspect.Parameter.POSITIONAL_OR_KEYWORD. | Runs when real_r1robot_signature reaches the expression. | inspect.Parameter |
| 58 | a.arg, | Statement / continuation | Contributes a.arg, to the surrounding expression, declaration or configuration. | Interpreted in real_r1robot_signature; effects depend on adjacent lines. | Enclosing construct |
| 59 | inspect.Parameter.POSITIONAL_OR_KEYWORD, | Statement / continuation | Contributes inspect.Parameter.POSITIONAL_OR_KEYWORD, to the surrounding expression, declaration or configuration. | Interpreted in real_r1robot_signature; effects depend on adjacent lines. | Enclosing construct |
| 60 | default=defaults[i - first_default] if i &gt;= first_default else inspect.Parameter.empty, | Statement / continuation | Contributes default=defaults[i - first_default] if i &gt;= first_default else inspect.Parameter.empty, to the surrounding expression, declaration or configuration. | Interpreted in real_r1robot_signature; effects depend on adjacent lines. | Enclosing construct |
| 61 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | for i, a in enumerate(positional) | Function or method call | Applies enumerate to positional. | Runs when real_r1robot_signature reaches the expression. | enumerate |
| 63 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | params += [ | Assignment / annotation | Updates params from [inspect.Parameter(a.arg, inspect.Parameter.KEYWORD_ONLY, default=ast.literal_eval(d) if d is not None else inspect.Parameter.empty) for a, d in zip(args.kwonl…. | Evaluated in real_r1robot_signature; state changes may affect later calls. | params |
| 65 | inspect.Parameter( | Function or method call | Applies inspect.Parameter to a.arg, inspect.Parameter.KEYWORD_ONLY. | Runs when real_r1robot_signature reaches the expression. | inspect.Parameter |
| 66 | a.arg, | Statement / continuation | Contributes a.arg, to the surrounding expression, declaration or configuration. | Interpreted in real_r1robot_signature; effects depend on adjacent lines. | Enclosing construct |
| 67 | inspect.Parameter.KEYWORD_ONLY, | Statement / continuation | Contributes inspect.Parameter.KEYWORD_ONLY, to the surrounding expression, declaration or configuration. | Interpreted in real_r1robot_signature; effects depend on adjacent lines. | Enclosing construct |
| 68 | default=ast.literal_eval(d) if d is not None else inspect.Parameter.empty, | Function or method call | Applies ast.literal_eval to d. | Runs when real_r1robot_signature reaches the expression. | ast.literal_eval |
| 69 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | for a, d in zip(args.kwonlyargs, args.kw_defaults) | Function or method call | Applies zip to args.kwonlyargs, args.kw_defaults. | Runs when real_r1robot_signature reaches the expression. | zip |
| 71 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 | return inspect.Signature(params) | Return | Exits with inspect.Signature(params). | Control and any result return to the caller. | Caller |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | def load_real_command_manager() -&gt; type: | Function definition | Binds load_real_command_manager with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | load_real_command_manager |
| 76 | require_unitree_source() | Function or method call | Applies require_unitree_source to the configured arguments. | Runs when load_real_command_manager reaches the expression. | require_unitree_source |
| 77 | spec = importlib.util.spec_from_file_location("r1_command_manager_under_test", UNITREE_PACKAGE / "command_manager.py") | Assignment / annotation | Updates spec from importlib.util.spec_from_file_location('r1_command_manager_under_test', UNITREE_PACKAGE / 'command_manager.py'). | Evaluated in load_real_command_manager; state changes may affect later calls. | spec |
| 78 | module = importlib.util.module_from_spec(spec) | Assignment / annotation | Updates module from importlib.util.module_from_spec(spec). | Evaluated in load_real_command_manager; state changes may affect later calls. | module |
| 79 | assert spec.loader is not None | Assertion | Checks spec.loader is not None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 80 | spec.loader.exec_module(module) | Function or method call | Applies spec.loader.exec_module to module. | Runs when load_real_command_manager reaches the expression. | spec.loader.exec_module |
| 81 | return module.R1CommandManager | Return | Exits with module.R1CommandManager. | Control and any result return to the caller. | Caller |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | class RecordingLocoClient: | Class definition | Binds RecordingLocoClient with bases object. | Class body is evaluated when the definition is reached. | RecordingLocoClient |
| 85 | """Stands in for R1AuditedLocoClient below the real R1CommandManager (no SDK).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | def __init__(self, enable_commands: bool) -&gt; None: | Function definition | Binds __init__ with arguments self, enable_commands: bool . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 88 | self.enable_commands = enable_commands | Assignment / annotation | Updates self.enable_commands from enable_commands. | Evaluated in RecordingLocoClient.__init__; state changes may affect later calls. | self.enable_commands |
| 89 | self.initialized = False | Assignment / annotation | Updates self.initialized from False. | Evaluated in RecordingLocoClient.__init__; state changes may affect later calls. | self.initialized |
| 90 | self.calls: list[tuple] = [] | Assignment / annotation | Updates self.calls from []. | Evaluated in RecordingLocoClient.__init__; state changes may affect later calls. | self.calls |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | def is_armed(self) -&gt; bool: | Function definition | Binds is_armed with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | is_armed |
| 93 | return False | Return | Exits with False. | Control and any result return to the caller. | Caller |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | def get_posture_state(self) -&gt; str: | Function definition | Binds get_posture_state with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | get_posture_state |
| 96 | return "UNKNOWN" | Return | Exits with 'UNKNOWN'. | Control and any result return to the caller. | Caller |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | def __getattr__(self, name: str) -&gt; Callable[..., Any]: | Function definition | Binds __getattr__ with arguments self, name: str . | Defines the callable during module or class initialization; body runs on invocation. | __getattr__ |
| 99 | def record(*args: Any) -&gt; dict: | Function definition | Binds record with arguments *args: Any . | Defines the callable during module or class initialization; body runs on invocation. | record |
| 100 | self.calls.append((name, *args)) | Function or method call | Applies self.calls.append to (name, *args). | Runs when RecordingLocoClient.__getattr__.record reaches the expression. | self.calls.append |
| 101 | return {"called": name} | Return | Exits with {'called': name}. | Control and any result return to the caller. | Caller |
| 102 | return record | Return | Exits with record. | Control and any result return to the caller. | Caller |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | def contract_robot_class(command_manager: Optional[type] = None) -&gt; type: | Function definition | Binds contract_robot_class with arguments command_manager: Optional[type]=None . | Defines the callable during module or class initialization; body runs on invocation. | contract_robot_class |
| 106 | """A stand-in for R1Robot whose constructor accepts exactly the real signature.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 107 | signature = real_r1robot_signature() | Assignment / annotation | Updates signature from real_r1robot_signature(). | Evaluated in contract_robot_class; state changes may affect later calls. | signature |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | class ContractR1Robot: | Class definition | Binds ContractR1Robot with bases object. | Class body is evaluated when the definition is reached. | ContractR1Robot |
| 110 | instances: list["ContractR1Robot"] = [] | Assignment / annotation | Updates instances from []. | Evaluated in contract_robot_class.ContractR1Robot; state changes may affect later calls. | instances |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | def __init__(self, *args: Any, **kwargs: Any) -&gt; None: | Function definition | Binds __init__ with arguments self, *args: Any, **kwargs: Any . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 113 | bound = signature.bind(*args, **kwargs)  # TypeError on any mismatch | Assignment / annotation | Updates bound from signature.bind(*args, **kwargs). | Evaluated in contract_robot_class.ContractR1Robot.__init__; state changes may affect later calls. | bound |
| 114 | bound.apply_defaults() | Function or method call | Applies bound.apply_defaults to the configured arguments. | Runs when contract_robot_class.ContractR1Robot.__init__ reaches the expression. | bound.apply_defaults |
| 115 | self.arguments = dict(bound.arguments) | Assignment / annotation | Updates self.arguments from dict(bound.arguments). | Evaluated in contract_robot_class.ContractR1Robot.__init__; state changes may affect later calls. | self.arguments |
| 116 | self.command_client = RecordingLocoClient(bool(self.arguments["enable_commands"])) | Assignment / annotation | Updates self.command_client from RecordingLocoClient(bool(self.arguments['enable_commands'])). | Evaluated in contract_robot_class.ContractR1Robot.__init__; state changes may affect later calls. | self.command_client |
| 117 | self.command = (command_manager or load_real_command_manager())(command_client=self.command_client) | Assignment / annotation | Updates self.command from (command_manager or load_real_command_manager())(command_client=self.command_client). | Evaluated in contract_robot_class.ContractR1Robot.__init__; state changes may affect later calls. | self.command |
| 118 | ContractR1Robot.instances.append(self) | Function or method call | Applies ContractR1Robot.instances.append to self. | Runs when contract_robot_class.ContractR1Robot.__init__ reaches the expression. | ContractR1Robot.instances.append |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | def get_system_status(self) -&gt; dict: | Function definition | Binds get_system_status with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | get_system_status |
| 121 | return {"network_interface": self.arguments["network_interface"], "command": self.command.get_status()} | Return | Exits with {'network_interface': self.arguments['network_interface'], 'command': self.command.get_status()}. | Control and any result return to the caller. | Caller |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | return ContractR1Robot | Return | Exits with ContractR1Robot. | Control and any result return to the caller. | Caller |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | class RecordingLoader: | Class definition | Binds RecordingLoader with bases object. | Class body is evaluated when the definition is reached. | RecordingLoader |
| 127 | """robot_class_loader spy: records every load (a load means a runtime is being built).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | def __init__(self, robot_class: Optional[type] = None) -&gt; None: | Function definition | Binds __init__ with arguments self, robot_class: Optional[type]=None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 130 | self.robot_class = robot_class | Assignment / annotation | Updates self.robot_class from robot_class. | Evaluated in RecordingLoader.__init__; state changes may affect later calls. | self.robot_class |
| 131 | self.calls: list[Any] = [] | Assignment / annotation | Updates self.calls from []. | Evaluated in RecordingLoader.__init__; state changes may affect later calls. | self.calls |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | def __call__(self, config: Any) -&gt; type: | Function definition | Binds __call__ with arguments self, config: Any . | Defines the callable during module or class initialization; body runs on invocation. | __call__ |
| 134 | self.calls.append(config) | Function or method call | Applies self.calls.append to config. | Runs when RecordingLoader.__call__ reaches the expression. | self.calls.append |
| 135 | if self.robot_class is None: | Conditional | Checks self.robot_class is None. | Only the matching branch executes in RecordingLoader.__call__. | Branch body |
| 136 | raise AssertionError("R1Robot must not be constructed here") | Exception | Raises AssertionError('R1Robot must not be constructed here'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 137 | return self.robot_class | Return | Exits with self.robot_class. | Control and any result return to the caller. | Caller |

<a id="f-a59a030a5af76c"></a>

#### 10.440 Booster_T2/dashboard/backend/tests/unitree_sim_driver.py

- Package and format — · python · test/development. 75 lines.
- Role Fresh-interpreter driver for the Unitree simulated command chain (Stage 19)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/assets/booster_assets/src/booster_assets/motions.py](part_035.md#f-d4ef62dd9e85c9), [Booster_T2/dashboard/backend/app/api/errors.py](part_035.md#f-73a6e8251fb8f0), [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/api/simulation.py](part_035.md#f-06778b3fefcdc5), [Booster_T2/dashboard/backend/app/models/motions.py](part_036.md#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/runtime.py](part_037.md#f-4448b6ac67adf6), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](part_040.md#f-283b9e3d572616), [Booster_T2/dashboard/backend/app/robots/unitree_r1/simulation.py](part_041.md#f-562652c5c75717), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c).
- Referenced by [Booster_T2/dashboard/backend/tests/test_unitree_motion_path.py](#f-1fb4642e4e0ae4).
- Definitions UnitreeActive L24, main L34, active L27, command_block L30, forbidden L49.

**Original source with line numbers**

```python
    1  """Fresh-interpreter driver for the Unitree simulated command chain (Stage 19).
    2  
    3  Run as ``python -m tests.unitree_sim_driver '<json>'`` from the backend dir.
    4  Builds the Unitree motions path with a test guard (Unitree active, no
    5  lifecycle refusal), forbids DDS initialization and R1Robot construction, runs
    6  the requested motions and prints a JSON result. Separate process: importing
    7  the real Unitree chain loads its SDK modules, which other tests must not see.
    8  """
    9  
   10  from __future__ import annotations
   11  
   12  import json
   13  import sys
   14  
   15  from app.models.motions import MotionMode
   16  from app.models.robots import RobotDescriptor
   17  from app.robots.unitree_r1 import UnitreeR1Adapter
   18  from app.robots.unitree_r1.motions import UnitreeMotionPath
   19  from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig
   20  from app.robots.unitree_r1.simulation import SimulatedR1Rpc, UnitreeSimulationConfig
   21  from app.services.errors import ApiProblem
   22  
   23  
   24  class UnitreeActive:
   25      """Command guard double: Unitree R1 is active and no lifecycle refusal applies."""
   26  
   27      def active(self) -> RobotDescriptor:
   28          return UnitreeR1Adapter().descriptor
   29  
   30      def command_block(self, robot_id, command, kind=None):
   31          return None
   32  
   33  
   34  def main(spec: dict) -> dict:
   35      source = str(UnitreeR1RuntimeConfig().source_dir)
   36      sim = UnitreeSimulationConfig(session=spec.get("session", "armed"), posture=spec.get("posture", "UNKNOWN"),
   37                                    scenario=spec.get("scenario", "success"))
   38      rpc = SimulatedR1Rpc(sim.scenario)
   39      path = UnitreeMotionPath(guard=UnitreeActive(), source_dir=lambda: source, simulation=sim, rpc=rpc)
   40      path.catalog(), path.prerequisites()
   41      loaded_before = sorted(m for m in sys.modules if m.split(".")[0] in ("unitree_r1", "unitree_sdk2py"))
   42  
   43      # Lock out DDS and R1Robot before the chain is built: any use fails loudly.
   44      if source not in sys.path:
   45          sys.path.insert(0, source)
   46      import unitree_r1.loco_client as loco
   47      import unitree_r1.robot as robot
   48  
   49      def forbidden(*a, **k):
   50          raise AssertionError("DDS initialization or R1Robot construction in the simulation")
   51  
   52      loco.ChannelFactoryInitialize = forbidden
   53      robot.R1Robot.__init__ = forbidden
   54  
   55      results = []
   56      for action, mode in spec["requests"]:
   57          try:
   58              r = path.request(action, MotionMode(mode), request_id=f"{action}-{len(results)}")
   59              results.append({"action": action, "state": r.state.value, "message": r.message, "accepted": r.accepted,
   60                              "backend": r.backend, "physical": r.physical, "events": [e.state.value for e in r.events]})
   61          except ApiProblem as exc:
   62              results.append({"action": action, "error": exc.code.value, "details": exc.details, "message": exc.message})
   63      return {
   64          "loaded_before": loaded_before,
   65          "results": results,
   66          "rpc_calls": [[name, list(args)] for name, args in rpc.calls],
   67          "manager_class": f"{type(path._manager).__module__}.{type(path._manager).__name__}" if path._manager else None,
   68          "client_class": type(path._manager.client).__name__ if path._manager else None,
   69          "prerequisites": [[p.name, p.ok] for p in path.prerequisites()],
   70          "status": path._manager.get_status() if path._manager else None,
   71      }
   72  
   73  
   74  if __name__ == "__main__":
   75      print(json.dumps(main(json.loads(sys.argv[1])), default=str))
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Fresh-interpreter driver for the Unitree simulated command chain (Stage 19). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Run as ``python -m tests.unitree_sim_driver '&lt;json&gt;'`` from the backend dir. | Statement / continuation | Contributes Run as ``python -m tests.unitree_sim_driver '&lt;json&gt;'`` from the backend dir. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | Builds the Unitree motions path with a test guard (Unitree active, no | Statement / continuation | Contributes Builds the Unitree motions path with a test guard (Unitree active, no to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | lifecycle refusal), forbids DDS initialization and R1Robot construction, runs | Statement / continuation | Contributes lifecycle refusal), forbids DDS initialization and R1Robot construction, runs to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | the requested motions and prints a JSON result. Separate process: importing | Statement / continuation | Contributes the requested motions and prints a JSON result. Separate process: importing to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | the real Unitree chain loads its SDK modules, which other tests must not see. | Statement / continuation | Contributes the real Unitree chain loads its SDK modules, which other tests must not see. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from app.models.motions import MotionMode | Python import | from app.models.motions import MotionMode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.models.robots import RobotDescriptor | Python import | from app.models.robots import RobotDescriptor | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.robots.unitree_r1 import UnitreeR1Adapter | Python import | from app.robots.unitree_r1 import UnitreeR1Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.robots.unitree_r1.motions import UnitreeMotionPath | Python import | from app.robots.unitree_r1.motions import UnitreeMotionPath | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig | Python import | from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from app.robots.unitree_r1.simulation import SimulatedR1Rpc, UnitreeSimulationConfig | Python import | from app.robots.unitree_r1.simulation import SimulatedR1Rpc, UnitreeSimulationConfig | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | class UnitreeActive: | Class definition | Binds UnitreeActive with bases object. | Class body is evaluated when the definition is reached. | UnitreeActive |
| 25 | """Command guard double: Unitree R1 is active and no lifecycle refusal applies.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | def active(self) -&gt; RobotDescriptor: | Function definition | Binds active with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | active |
| 28 | return UnitreeR1Adapter().descriptor | Return | Exits with UnitreeR1Adapter().descriptor. | Control and any result return to the caller. | Caller |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | def command_block(self, robot_id, command, kind=None): | Function definition | Binds command_block with arguments self, robot_id, command, kind=None . | Defines the callable during module or class initialization; body runs on invocation. | command_block |
| 31 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | def main(spec: dict) -&gt; dict: | Function definition | Binds main with arguments spec: dict . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 35 | source = str(UnitreeR1RuntimeConfig().source_dir) | Assignment / annotation | Updates source from str(UnitreeR1RuntimeConfig().source_dir). | Evaluated in main; state changes may affect later calls. | source |
| 36 | sim = UnitreeSimulationConfig(session=spec.get("session", "armed"), posture=spec.get("posture", "UNKNOWN"), | Assignment / annotation | Updates sim from UnitreeSimulationConfig(session=spec.get('session', 'armed'), posture=spec.get('posture', 'UNKNOWN'), scenario=spec.get('scenario', 'success')). | Evaluated in main; state changes may affect later calls. | sim |
| 37 | scenario=spec.get("scenario", "success")) | Function or method call | Applies spec.get to 'scenario', 'success'. | Runs when main reaches the expression. | spec.get |
| 38 | rpc = SimulatedR1Rpc(sim.scenario) | Assignment / annotation | Updates rpc from SimulatedR1Rpc(sim.scenario). | Evaluated in main; state changes may affect later calls. | rpc |
| 39 | path = UnitreeMotionPath(guard=UnitreeActive(), source_dir=lambda: source, simulation=sim, rpc=rpc) | Assignment / annotation | Updates path from UnitreeMotionPath(guard=UnitreeActive(), source_dir=lambda: source, simulation=sim, rpc=rpc). | Evaluated in main; state changes may affect later calls. | path |
| 40 | path.catalog(), path.prerequisites() | Function or method call | Applies path.catalog to the configured arguments. | Runs when main reaches the expression. | path.catalog |
| 41 | loaded_before = sorted(m for m in sys.modules if m.split(".")[0] in ("unitree_r1", "unitree_sdk2py")) | Assignment / annotation | Updates loaded_before from sorted((m for m in sys.modules if m.split('.')[0] in ('unitree_r1', 'unitree_sdk2py'))). | Evaluated in main; state changes may affect later calls. | loaded_before |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | # Lock out DDS and R1Robot before the chain is built: any use fails loudly. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | if source not in sys.path: | Conditional | Checks source not in sys.path. | Only the matching branch executes in main. | Branch body |
| 45 | sys.path.insert(0, source) | Function or method call | Applies sys.path.insert to 0, source. | Runs when main reaches the expression. | sys.path.insert |
| 46 | import unitree_r1.loco_client as loco | Python import | import unitree_r1.loco_client as loco | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 47 | import unitree_r1.robot as robot | Python import | import unitree_r1.robot as robot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | def forbidden(*a, **k): | Function definition | Binds forbidden with arguments *a, **k . | Defines the callable during module or class initialization; body runs on invocation. | forbidden |
| 50 | raise AssertionError("DDS initialization or R1Robot construction in the simulation") | Exception | Raises AssertionError('DDS initialization or R1Robot construction in the simulation'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | loco.ChannelFactoryInitialize = forbidden | Assignment / annotation | Updates loco.ChannelFactoryInitialize from forbidden. | Evaluated in main; state changes may affect later calls. | loco.ChannelFactoryInitialize |
| 53 | robot.R1Robot.__init__ = forbidden | Assignment / annotation | Updates robot.R1Robot.__init__ from forbidden. | Evaluated in main; state changes may affect later calls. | robot.R1Robot.__init__ |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | results = [] | Assignment / annotation | Updates results from []. | Evaluated in main; state changes may affect later calls. | results |
| 56 | for action, mode in spec["requests"]: | Iteration | Binds (action, mode) for members of spec['requests']. | Repeats the enclosed operations in main. | Loop body |
| 57 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 58 | r = path.request(action, MotionMode(mode), request_id=f"{action}-{len(results)}") | Assignment / annotation | Updates r from path.request(action, MotionMode(mode), request_id=f'{action}-{len(results)}'). | Evaluated in main; state changes may affect later calls. | r |
| 59 | results.append({"action": action, "state": r.state.value, "message": r.message, "accepted": r.accepted, | Function or method call | Applies results.append to {'action': action, 'state': r.state.value, 'message': r.message, 'accepted': r.accepted, 'backend': r.backend, 'physical': r.physical, 'events':…. | Runs when main reaches the expression. | results.append |
| 60 | "backend": r.backend, "physical": r.physical, "events": [e.state.value for e in r.events]}) | Statement / continuation | Contributes "backend": r.backend, "physical": r.physical, "events": [e.state.value for e in r.events]}) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 61 | except ApiProblem as exc: | Statement / continuation | Contributes except ApiProblem as exc: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 62 | results.append({"action": action, "error": exc.code.value, "details": exc.details, "message": exc.message}) | Function or method call | Applies results.append to {'action': action, 'error': exc.code.value, 'details': exc.details, 'message': exc.message}. | Runs when main reaches the expression. | results.append |
| 63 | return { | Return | Exits with {'loaded_before': loaded_before, 'results': results, 'rpc_calls': [[name, list(args)] for name, args in rpc.calls], 'manager_class': f'{type(pat…. | Control and any result return to the caller. | Caller |
| 64 | "loaded_before": loaded_before, | Statement / continuation | Contributes "loaded_before": loaded_before, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 65 | "results": results, | Statement / continuation | Contributes "results": results, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 66 | "rpc_calls": [[name, list(args)] for name, args in rpc.calls], | Function or method call | Applies list to args. | Runs when main reaches the expression. | list |
| 67 | "manager_class": f"{type(path._manager).__module__}.{type(path._manager).__name__}" if path._manager else None, | Function or method call | Applies type to path._manager. | Runs when main reaches the expression. | type |
| 68 | "client_class": type(path._manager.client).__name__ if path._manager else None, | Function or method call | Applies type to path._manager.client. | Runs when main reaches the expression. | type |
| 69 | "prerequisites": [[p.name, p.ok] for p in path.prerequisites()], | Function or method call | Applies path.prerequisites to the configured arguments. | Runs when main reaches the expression. | path.prerequisites |
| 70 | "status": path._manager.get_status() if path._manager else None, | Function or method call | Applies path._manager.get_status to the configured arguments. | Runs when main reaches the expression. | path._manager.get_status |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 75 | print(json.dumps(main(json.loads(sys.argv[1])), default=str)) | Function or method call | Applies print to json.dumps(main(json.loads(sys.argv[1])), default=str). | Runs when module / file scope reaches the expression. | print |

<a id="f-e2124a5dae2dc8"></a>

#### 10.441 Booster_T2/dashboard/frontend/.gitignore

- Package and format — · text · browser / Node.js build. 3 lines.
- Role .gitignore — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  node_modules/
    2  dist/
    3  *.tsbuildinfo
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | node_modules/ | Statement / continuation | Contributes node_modules/ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | dist/ | Statement / continuation | Contributes dist/ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | *.tsbuildinfo | Statement / continuation | Contributes *.tsbuildinfo to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-c53cba07bda894"></a>

#### 10.442 Booster_T2/dashboard/frontend/index.html

- Package and format — · html · browser / Node.js build. 14 lines.
- Role index — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```html
    1  <!doctype html>
    2  <html lang="en" data-theme="dark">
    3    <head>
    4      <meta charset="UTF-8" />
    5      <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    6      <meta name="color-scheme" content="dark light" />
    7      <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
    8      <title>Humanoid Robot Control Center</title>
    9    </head>
   10    <body>
   11      <div id="root"></div>
   12      <script type="module" src="/src/main.tsx"></script>
   13    </body>
   14  </html>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;!doctype html&gt; | Statement / continuation | Contributes &lt;!doctype html&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | &lt;html lang="en" data-theme="dark"&gt; | Markup element | Defines or closes the html element. | Parsed by the owning manifest, model or markup loader. | html |
| 3 | &lt;head&gt; | Markup element | Defines or closes the head element. | Parsed by the owning manifest, model or markup loader. | head |
| 4 | &lt;meta charset="UTF-8" /&gt; | Markup element | Defines or closes the meta element. | Parsed by the owning manifest, model or markup loader. | meta |
| 5 | &lt;meta name="viewport" content="width=device-width, initial-scale=1.0" /&gt; | Markup element | Defines or closes the meta element. | Parsed by the owning manifest, model or markup loader. | meta |
| 6 | &lt;meta name="color-scheme" content="dark light" /&gt; | Markup element | Defines or closes the meta element. | Parsed by the owning manifest, model or markup loader. | meta |
| 7 | &lt;link rel="icon" type="image/svg+xml" href="/favicon.svg" /&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 8 | &lt;title&gt;Humanoid Robot Control Center&lt;/title&gt; | Markup element | Defines or closes the title element. | Parsed by the owning manifest, model or markup loader. | title |
| 9 | &lt;/head&gt; | Markup element | Defines or closes the head element. | Parsed by the owning manifest, model or markup loader. | head |
| 10 | &lt;body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 11 | &lt;div id="root"&gt;&lt;/div&gt; | Markup element | Defines or closes the div element. | Parsed by the owning manifest, model or markup loader. | div |
| 12 | &lt;script type="module" src="/src/main.tsx"&gt;&lt;/script&gt; | Markup element | Defines or closes the script element. | Parsed by the owning manifest, model or markup loader. | script |
| 13 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 14 | &lt;/html&gt; | Markup element | Defines or closes the html element. | Parsed by the owning manifest, model or markup loader. | html |

