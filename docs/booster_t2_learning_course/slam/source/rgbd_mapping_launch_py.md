# rgbd_mapping.launch.py

Estimate where the camera moved and assemble observations into a reusable map.

[Open the original source](../../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

Launch selects the input topics, time and odometry mode. An included RTAB-Map launch starts synchronization, mapping and optional visual odometry.

This file is the first implementation step to read. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["slam.launch"]
  N1["rgbd_mapping.launch"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 8–12

```python
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import IfElseSubstitution, LaunchConfiguration

def generate_launch_description():
```

### Lines 12–16

```python
def generate_launch_description():
    use_sim_time = LaunchConfiguration("use_sim_time")
    rviz = LaunchConfiguration("rviz")
    rtabmap_viz = LaunchConfiguration("rtabmap_viz")

```

### Lines 25–29

```python
    rtabmap = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(official_launch),
        launch_arguments={
            # Runtime
            "use_sim_time": use_sim_time,
```

## Definitions to trace

| Line | Definition |
|---:|---|
| 12 | `def generate_launch_description` |

## Data, math and interpretation

An aligned depth pixel projects into meters using its focal lengths and principal point. Transform the point at the image stamp before accumulating it; graph optimization can revise previous poses.

With u=420, cx=320, fx=500 and Z=2 m, X=(420−320)×2/500=0.4 m.

The physical launch expects firmware camera streams and a matching frame chain. The cart preset can inject a Gazebo-derived pose prior, which changes how mapping error should be interpreted.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).
