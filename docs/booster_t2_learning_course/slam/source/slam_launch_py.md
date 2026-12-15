# slam.launch.py

Estimate where the camera moved and assemble observations into a reusable map.

[Open the original source](../../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

Launch selects the input topics, time and odometry mode. An included RTAB-Map launch starts synchronization, mapping and optional visual odometry.

This file is the startup/configuration reference. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["slam.launch"]
  N1["slam.launch"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 9–13

```python
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
```

### Lines 16–20

```python
def default_database_path():
    directory = Path(os.environ.get("ROS_HOME") or (Path.home() / ".ros")).expanduser()
    return directory / f"booster_t2_slam_{datetime.now():%Y%m%d_%H%M%S_%f}.db"


```

### Lines 21–25

```python
def include_mapping(context, share):
    values = {name: LaunchConfiguration(name).perform(context) for name in (
        "rgb_topic", "depth_topic", "camera_info_topic", "odom_topic", "imu_topic",
        "frame_id", "odom_frame_id", "vo_frame_id", "odometry", "localization", "database_path",
        "use_sim_time", "approx_sync", "qos", "rviz", "initial_pose", "compact_depth",
```

## Definitions to trace

| Line | Definition |
|---:|---|
| 16 | `def default_database_path` |
| 21 | `def include_mapping` |
| 64 | `def generate_launch_description` |

## Data, math and interpretation

An aligned depth pixel projects into meters using its focal lengths and principal point. Transform the point at the image stamp before accumulating it; graph optimization can revise previous poses.

With u=420, cx=320, fx=500 and Z=2 m, X=(420−320)×2/500=0.4 m.

The physical launch expects firmware camera streams and a matching frame chain. The cart preset can inject a Gazebo-derived pose prior, which changes how mapping error should be interpreted.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).
