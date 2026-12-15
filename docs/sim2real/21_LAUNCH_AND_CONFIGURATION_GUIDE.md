# Launch and configuration guide

## Existing path

Use `booster_t2_bringup/full_system.launch.py mode:=SIM` for the cart-integrated observers. When attaching to an already running virtual T2, use `start_simulator:=false joint_topic:=/booster_t2/gazebo/joint_states` on the same isolated domain. `enable_auto_scan:=true` is for the integrated cart only. SHADOW/REAL are passive in this launch. `enable_slam:=false` is appropriate for observation before an actual camera is available.

## Proposed mock configuration

Proposed `config/mock_audit.yaml`:

```yaml
sim2real_mock_audit:
  ros__parameters:
    expected_joints: [fixture_joint]
    use_sim_time: false
```

The fixture joints are example names. Use names from the fixture and never infer a physical order. False simulated time means the two fixture publishers must stamp with the same system-time convention. ROS arguments can override it for an isolated playback.

Proposed `launch/mock_audit.launch.py`:

```python
from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    config = Path(get_package_share_directory("booster_t2_sim2real")) / "config" / "mock_audit.yaml"
    return LaunchDescription([
        Node(package="booster_t2_sim2real", executable="mock_audit",
             name="sim2real_mock_audit", parameters=[str(config)], output="screen"),
    ])
```

This launch resolves the installed package configuration and creates exactly one mock observer. It deliberately has no hardware transport argument or output remap. The proposed package wiring below is a review diff. New-file contents are in the linked code chapters.

```diff
--- a/Booster_T2/ros2_ws/src/booster_t2_sim2real/setup.py
+++ b/Booster_T2/ros2_ws/src/booster_t2_sim2real/setup.py
@@ -11,6 +11,7 @@
         ("share/ament_index/resource_index/packages", ["resource/booster_t2_sim2real"]),
         ("share/booster_t2_sim2real", ["package.xml"]),
         ("share/booster_t2_sim2real/launch", glob("launch/*.launch.py")),
+        ("share/booster_t2_sim2real/config", glob("config/*.yaml")),
     ],
-    entry_points={"console_scripts": ['capture = booster_t2_sim2real.capture:main', 'stationary_scan = booster_t2_sim2real.stationary_scan:main']},
+    entry_points={"console_scripts": ['capture = booster_t2_sim2real.capture:main', 'stationary_scan = booster_t2_sim2real.stationary_scan:main', 'mock_audit = booster_t2_sim2real.mock_audit:main']},
 )
--- a/Booster_T2/ros2_ws/src/booster_t2_sim2real/package.xml
+++ b/Booster_T2/ros2_ws/src/booster_t2_sim2real/package.xml
@@ -7,6 +7,10 @@
   <license>Apache-2.0</license>
   <buildtool_depend>ament_python</buildtool_depend>
   <exec_depend>sensor_msgs</exec_depend>
+  <exec_depend>geometry_msgs</exec_depend>
+  <exec_depend>ament_index_python</exec_depend>
+  <exec_depend>launch</exec_depend>
+  <exec_depend>launch_ros</exec_depend>
   <exec_depend>std_msgs</exec_depend>
   <exec_depend>std_srvs</exec_depend>
   <exec_depend>rclpy</exec_depend>
```

The setup changes install the configuration and register a console executable while preserving the two existing entry points. The manifest adds the stamped candidate message and launch resource dependencies. These are unapplied proposals. See [Python source](19_COMPLETE_PYTHON_IMPLEMENTATION.md) and [offline tests](23_MOCK_SDK_TESTING_GUIDE.md).

## Proposed build and local validation

After approval and after placing the proposed artifacts in a staging checkout,
source the ROS Kilted underlay and build the one changed package. From its
workspace root use a fresh install name so the old overlay remains available.

```bash
source /opt/ros/kilted/setup.bash
colcon build --packages-select booster_t2_sim2real --install-base install-mock-audit
source install-mock-audit/local_setup.bash
ROS_DOMAIN_ID=74 ros2 launch booster_t2_sim2real mock_audit.launch.py
```

Before launching, verify that the selected domain is isolated from all hardware.
The mock launch should register the fixture readers and status output. An
empty fixture graph should produce no recorded command. Proposed pure tests
can also run with `python3 -m unittest discover -s src/booster_t2_sim2real/test`
in the sourced staging overlay. Restore the earlier setup prefix to roll back.
