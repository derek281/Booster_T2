# RGB-D SLAM · Callback Execution Flow

Launch selects the input topics, time and odometry mode. An included RTAB-Map launch starts synchronization, mapping and optional visual odometry.

[rgbd_mapping.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py) · lines 12–21 in the inspected worktree.

```python
def generate_launch_description():
    use_sim_time = LaunchConfiguration("use_sim_time")
    rviz = LaunchConfiguration("rviz")
    rtabmap_viz = LaunchConfiguration("rtabmap_viz")

    official_launch = os.path.join(
        get_package_share_directory("rtabmap_launch"),
        "launch",
        "rtabmap.launch.py",
    )
```

```mermaid
flowchart LR
  N0["Message or event arrives"]
  N1["Executor, server or main loop dispatch"]
  N2["rgbd_mapping.launch"]
  N3["Validate and transform"]
  N4["Publish, persist or return"]
  N0 --> N1 --> N2 --> N3 --> N4
```

On shutdown, trace what owns the worker, socket, node or child process. A service responds when its handler returns; action lifecycle applies only where an action interface exists.

[Course index](../00_START_HERE.md)
