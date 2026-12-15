# physical_exploration.launch.py

Find reachable space at the boundary of what the robot has observed.

[Open the original source](../../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

Load a map and pose, filter by clearance, extract reachable candidates and plan. The simulated walker and the physical frontier node are different controller paths.

This file is the startup/configuration reference. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["physical_exploration.launch"]
  N1["physical_exploration.launch"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 7–11

```python
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
```

### Lines 15–19

```python
def generate_launch_description():
    share = Path(get_package_share_directory("booster_t2_slam"))
    depth = LaunchConfiguration("depth_topic")
    base = LaunchConfiguration("base_frame")
    return LaunchDescription([
```

### Lines 26–30

```python
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(str(share / "launch/physical_robot.launch.py")),
            launch_arguments={"use_sim_time": "false", "frame_id": base, "depth_topic": depth,
                              "localization": "false", "rviz": "false"}.items(),
            condition=IfCondition(LaunchConfiguration("start_slam")),
```

## Definitions to trace

| Line | Definition |
|---:|---|
| 15 | `def generate_launch_description` |

## Data, math and interpretation

Distance to obstacles restricts the admissible grid. Track unknown cells as missing evidence. Map-based planning still needs current obstacle and localization checks.

At 0.05 m per cell, 0.45 m is nine cells along an axis. A corridor with less usable width can lose its connected free region after inflation.

The physical exploration launch exposes an explicit hardware_motion argument defaulting to false. Read the preview graph and permit handling independently of the Gazebo goal socket.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).
