# RGB-D SLAM · File Connections

Follow the installed entry point, then verify who constructs the receiver and who publishes matching data. Files listed together may run in separate processes.

[slam.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py) · [rgbd_mapping.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py) · [sim_cart_pose.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/sim_cart_pose.py) · [validate_slam.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/validate_slam.py)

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

[Course index](../00_START_HERE.md)
