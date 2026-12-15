# Sim-to-Real · Ros2 Nodes And Topics

These are line-numbered endpoint or parameter registration candidates. Follow multiline calls and profiles in source. A declaration can be inactive at runtime.

| Source | Line | Declaration |
|---|---:|---|
| [input_monitor.py](../../../Booster_T2/ros2_ws/src/booster_t2_native_adapter/booster_t2_native_adapter/input_monitor.py) | 26 | `self.base = self.declare_parameter("base_frame", "base_footprint").value` |
| [input_monitor.py](../../../Booster_T2/ros2_ws/src/booster_t2_native_adapter/booster_t2_native_adapter/input_monitor.py) | 30 | `topic = self.declare_parameter(f"{key}_topic", default).value` |
| [input_monitor.py](../../../Booster_T2/ros2_ws/src/booster_t2_native_adapter/booster_t2_native_adapter/input_monitor.py) | 32 | `self.create_subscription(kind, topic, lambda msg, key=key: self.receive(key, msg),` |
| [input_monitor.py](../../../Booster_T2/ros2_ws/src/booster_t2_native_adapter/booster_t2_native_adapter/input_monitor.py) | 34 | `self.publisher = self.create_publisher(DiagnosticArray, "/booster/common/diagnostics", 10)` |
| [input_monitor.py](../../../Booster_T2/ros2_ws/src/booster_t2_native_adapter/booster_t2_native_adapter/input_monitor.py) | 38 | `self.create_timer(1.0, self.report, clock=self.timer_clock)` |
| [input_monitor.py](../../../Booster_T2/ros2_ws/src/booster_t2_native_adapter/booster_t2_native_adapter/input_monitor.py) | 80 | `self.publisher.publish(DiagnosticArray(status=statuses))` |
| [capture.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py) | 23 | `self.mode = self.declare_parameter("mode", "SIM").value` |
| [capture.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py) | 26 | `self.directory = Path(self.declare_parameter("motion_directory", "~/.ros/booster_motions").value).expanduser()` |
| [capture.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py) | 27 | `self.declare_parameter("preview_file", "")` |
| [capture.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py) | 33 | `self.create_subscription(JointState, self.declare_parameter("joint_topic", "/joint_states").value,` |
| [capture.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py) | 35 | `self.status = self.create_publisher(String, "/sim2real/motion_status", 10)` |
| [capture.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py) | 36 | `self.view = self.create_publisher(JointState, "/sim2real/preview/joint_states", 10)` |
| [capture.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py) | 39 | `self.create_service(Trigger, f"/sim2real/{name}", handler)` |
| [stationary_scan.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/stationary_scan.py) | 19 | `self.angles = self.declare_parameter("viewpoints_rad", [-.45, 0., .45, 0.]).value` |
| [stationary_scan.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/stationary_scan.py) | 26 | `self.yaw_pub = self.create_publisher(Float64, "/slam_validation/head/aa_head_yaw_joint", 1)` |
| [stationary_scan.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/stationary_scan.py) | 27 | `self.status = self.create_publisher(String, "/auto_scan/status", 10)` |
| [stationary_scan.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/stationary_scan.py) | 28 | `self.create_subscription(JointState, "/joint_states", self.joints, qos_profile_sensor_data)` |
| [stationary_scan.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/stationary_scan.py) | 30 | `self.create_subscription(kind, f"/boostercamera/head/{suffix}",` |
| [stationary_scan.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/stationary_scan.py) | 32 | `self.create_service(Trigger, "/auto_scan/start", self.start)` |
| [stationary_scan.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/stationary_scan.py) | 33 | `self.create_service(Trigger, "/auto_scan/cancel", self.cancel)` |

[Full static interface index](../reference/INTERFACES_AND_SYMBOLS.md)

[Course index](../00_START_HERE.md)
