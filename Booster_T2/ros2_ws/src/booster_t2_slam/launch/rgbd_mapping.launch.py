#!/usr/bin/env python3

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import IfElseSubstitution, LaunchConfiguration

def generate_launch_description():
    use_sim_time = LaunchConfiguration("use_sim_time")
    rviz = LaunchConfiguration("rviz")
    rtabmap_viz = LaunchConfiguration("rtabmap_viz")

    official_launch = os.path.join(
        get_package_share_directory("rtabmap_launch"),
        "launch",
        "rtabmap.launch.py",
    )

    database_path = LaunchConfiguration("database_path")

    rtabmap = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(official_launch),
        launch_arguments={
            # Runtime
            "use_sim_time": use_sim_time,
            "localization": LaunchConfiguration("localization"),
            "initial_pose": LaunchConfiguration("initial_pose"),
            "namespace": "rtabmap",
            # RTAB-Map always creates a GPS subscription. Keep it hidden and unused.
            "gps_topic": "_unused_gps",

            # Robot and TF frames
            "frame_id": LaunchConfiguration("frame_id"),
            "map_frame_id": "map",

            # Select TF-based odometry when a robot already publishes it.
            "odom_frame_id": LaunchConfiguration("odom_frame_id"),
            "odom_topic": LaunchConfiguration("odom_topic"),
            "vo_frame_id": LaunchConfiguration("vo_frame_id"),
            "odom_guess_frame_id": LaunchConfiguration("odom_guess_frame_id"),

            # RTAB-Map publishes map -> the configured odometry frame.
            "publish_tf_map": "true",

            "visual_odometry": LaunchConfiguration("visual_odometry"),
            "icp_odometry": "false",
            "publish_tf_odom": LaunchConfiguration("visual_odometry"),

            # Pre-synchronize RGB, depth and CameraInfo.
            "approx_sync": LaunchConfiguration("approx_sync"),
            "rgbd_sync": LaunchConfiguration("rgbd_sync"),
            "approx_rgbd_sync": LaunchConfiguration("approx_rgbd_sync"),
            "subscribe_rgbd": LaunchConfiguration("rgbd_sync"),
            "rgbd_topic": "rgbd_image",
            "topic_queue_size": "10",
            "sync_queue_size": "10",

            # Booster T2 RGB-D camera topics
            "rgb_topic": LaunchConfiguration("rgb_topic"),
            "depth_topic": LaunchConfiguration("depth_topic"),
            "camera_info_topic": LaunchConfiguration("camera_info_topic"),

            # Do not subscribe to LiDAR in this visual-only test.
            "subscribe_scan": "false",
            "subscribe_scan_cloud": "false",

            # Use raw camera topics.
            "compressed": "false",
            "qos": LaunchConfiguration("qos"),
            "imu_topic": LaunchConfiguration("imu_topic"),
            "ground_truth_frame_id": LaunchConfiguration("ground_truth_frame_id"),

            # Preserve the Booster T2 mapping database.
            "database_path": database_path,
            "args": [
                LaunchConfiguration("slam_args"),
                IfElseSubstitution(
                    LaunchConfiguration("planar_registration"),
                    if_value=" --Reg/Force3DoF true",
                    else_value="",
                ),
                IfElseSubstitution(
                    LaunchConfiguration("compact_depth"),
                    if_value=" --Mem/SaveDepth16Format true --Mem/DepthCompressionFormat .rvl",
                    else_value="",
                ),
            ],

            # Optional visualization
            "rviz": rviz,
            "rviz_cfg": LaunchConfiguration("rviz_cfg"),
            "rtabmap_viz": rtabmap_viz,
        }.items(),
    )

    return LaunchDescription([
        DeclareLaunchArgument("planar_registration", default_value="false", choices=["true", "false"]),
        DeclareLaunchArgument("compact_depth", default_value="false", choices=["true", "false"]),
        DeclareLaunchArgument("localization", default_value="false"),
        DeclareLaunchArgument("initial_pose", default_value=""),
        DeclareLaunchArgument("odom_topic", default_value="/rtabmap/odom"),
        DeclareLaunchArgument("vo_frame_id", default_value="odom"),
        DeclareLaunchArgument("approx_sync", default_value="false"),
        DeclareLaunchArgument("rgbd_sync", default_value="true"),
        DeclareLaunchArgument("qos", default_value="2"),
        DeclareLaunchArgument("imu_topic", default_value="/imu/data"),
        DeclareLaunchArgument("ground_truth_frame_id", default_value=""),
        DeclareLaunchArgument(
            "frame_id", default_value="camera_link", description="Frame tracked by visual odometry",
        ),
        DeclareLaunchArgument(
            "odom_frame_id", default_value="", description="External odometry TF frame",
        ),
        DeclareLaunchArgument(
            "visual_odometry", default_value="true", description="Run RGB-D visual odometry",
        ),
        DeclareLaunchArgument("rgb_topic", default_value="/boostercamera/head/rgb"),
        DeclareLaunchArgument("depth_topic", default_value="/boostercamera/head/depth"),
        DeclareLaunchArgument("camera_info_topic", default_value="/boostercamera/head/rgb/camera_info"),
        DeclareLaunchArgument("odom_guess_frame_id", default_value=""),
        DeclareLaunchArgument(
            "slam_args",
            default_value=(
                "--Grid/Sensor 1 --Grid/3D true "
                "--Grid/CellSize 0.05 --Grid/RangeMax 6.0"
            ),
        ),

        DeclareLaunchArgument(
            "use_sim_time",
            default_value="false",
            description="Use simulated ROS time",
        ),

        DeclareLaunchArgument(
            "approx_rgbd_sync",
            default_value="true",
            description="Allow RGB, depth, and camera info timestamps to differ",
        ),

        DeclareLaunchArgument(
            "rviz",
            default_value="false",
            description="Start RViz2 with RTAB-Map configuration",
        ),

        DeclareLaunchArgument(
            "rviz_cfg",
            default_value=os.path.join(os.path.dirname(official_launch), "config", "rgbd.rviz"),
            description="RViz display configuration",
        ),

        DeclareLaunchArgument(
            "rtabmap_viz",
            default_value="false",
            description="Start the RTAB-Map graphical interface",
        ),

        DeclareLaunchArgument(
            "database_path",
            default_value=os.path.expanduser(
                "~/.ros/booster_t2_rgbd_mapping.db"
            ),
            description="SLAM database path",
        ),

        rtabmap,
    ])
