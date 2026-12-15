# RGB-D SLAM · Entry Point And Launch Flow

Launch selects the input topics, time and odometry mode. An included RTAB-Map launch starts synchronization, mapping and optional visual odometry.

[slam.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py) · lines 64–73 in the inspected worktree.

```python
def generate_launch_description():
    share = Path(get_package_share_directory("booster_t2_slam"))
    default_db = default_database_path()
    return LaunchDescription([
        DeclareLaunchArgument("rgb_topic", default_value="/boostercamera/head/rgb"),
        DeclareLaunchArgument("depth_topic", default_value="/boostercamera/head/depth"),
        DeclareLaunchArgument("camera_info_topic", default_value="/boostercamera/head/rgb/camera_info"),
        DeclareLaunchArgument("odom_topic", default_value="/odom"),
        DeclareLaunchArgument("imu_topic", default_value="/rtabmap/unused_imu"),
        DeclareLaunchArgument("frame_id", default_value="base_footprint"),
```

Read arguments and dependency checks before the first constructor. Distinguish launch actions from executable entry points and imported helpers.

[Course index](../00_START_HERE.md)
