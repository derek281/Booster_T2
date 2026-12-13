#!/usr/bin/env python3

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration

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
            "localization": "false",
            "namespace": "rtabmap",

            # Robot and TF frames
            "frame_id": LaunchConfiguration("frame_id"),
            "map_frame_id": "map",

            # Select TF-based odometry when a robot already publishes it.
            "odom_frame_id": LaunchConfiguration("odom_frame_id"),
            "odom_topic": "/rtabmap/odom",
            "vo_frame_id": "odom",
            "odom_guess_frame_id": LaunchConfiguration("odom_guess_frame_id"),

            # RTAB-Map publishes map -> the configured odometry frame.
            "publish_tf_map": "true",

            "visual_odometry": LaunchConfiguration("visual_odometry"),
            "icp_odometry": "false",
            "publish_tf_odom": "true",

            # Pre-synchronize RGB, depth and CameraInfo.
            "approx_sync": "false",
            "rgbd_sync": "true",
            "approx_rgbd_sync": LaunchConfiguration("approx_rgbd_sync"),
            "subscribe_rgbd": "true",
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
            "qos": "2",

            # Preserve the Booster T2 mapping database.
            "database_path": database_path,
            "args": LaunchConfiguration("slam_args"),

            # Optional visualization
            "rviz": rviz,
            "rviz_cfg": LaunchConfiguration("rviz_cfg"),
            "rtabmap_viz": rtabmap_viz,
        }.items(),
    )

    return LaunchDescription([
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
                "--Reg/Force3DoF false --Grid/Sensor 1 --Grid/3D true "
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
