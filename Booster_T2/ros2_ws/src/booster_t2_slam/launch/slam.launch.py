"""Shared passive RTAB-Map entry point for Gazebo and the Booster T2."""

from pathlib import Path
from datetime import datetime
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def default_database_path():
    directory = Path(os.environ.get("ROS_HOME") or (Path.home() / ".ros")).expanduser()
    return directory / f"booster_t2_slam_{datetime.now():%Y%m%d_%H%M%S_%f}.db"


def include_mapping(context, share):
    values = {name: LaunchConfiguration(name).perform(context) for name in (
        "rgb_topic", "depth_topic", "camera_info_topic", "odom_topic", "imu_topic",
        "frame_id", "odom_frame_id", "vo_frame_id", "odometry", "localization", "database_path",
        "use_sim_time", "approx_sync", "qos", "rviz", "initial_pose", "compact_depth",
        "planar_registration",
    )}
    mode = values.pop("odometry")
    values["visual_odometry"] = "true" if mode == "rgbd" else "false"
    if mode != "tf":
        values["odom_frame_id"] = ""
    if mode == "rgbd":
        # Never use the external /odom name as the internal VO output.
        values["odom_topic"] = "/rtabmap/visual_odom"
    configured_path = values["database_path"].strip()
    database = Path(configured_path).expanduser() if configured_path else default_database_path()
    if database.is_dir():
        raise RuntimeError(f"database_path must point to a database file, not a directory: {database}")
    if values["localization"] == "true":
        if not database.is_file() or database.stat().st_size == 0:
            raise RuntimeError(f"Localization requires an existing RTAB-Map database: {database}")
    else:
        database.parent.mkdir(parents=True, exist_ok=True)
    values["database_path"] = str(database)
    if LaunchConfiguration("gazebo_pose_prior").perform(context) == "true":
        values["slam_args"] = (
            "--Grid/Sensor 1 --Grid/3D true --Grid/CellSize 0.05 --Grid/RangeMax 6.0 "
            "--Rtabmap/LoopThr 1.0 --RGBD/ProximityBySpace false --RGBD/NeighborLinkRefining false"
        )
    show_rviz = values.pop("rviz")
    return [IncludeLaunchDescription(
        PythonLaunchDescriptionSource(str(share / "launch/rgbd_mapping.launch.py")),
        launch_arguments={
            **values, "rgbd_sync": "false", "rviz": "false",
        }.items(),
    ), Node(
        package="rviz2", executable="rviz2", name="slam_rviz",
        condition=IfCondition(show_rviz),
        arguments=["-d", str(share / "config/slam.rviz")],
        parameters=[{"use_sim_time": values["use_sim_time"].lower() == "true"}],
    )]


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
        DeclareLaunchArgument("odom_frame_id", default_value="odom"),
        DeclareLaunchArgument("vo_frame_id", default_value="rgbd_odom"),
        DeclareLaunchArgument("odometry", default_value="tf", choices=["tf", "topic", "rgbd"],
                              description="External TF, external Odometry topic, or official RGB-D fallback"),
        DeclareLaunchArgument("localization", default_value="false", choices=["true", "false"]),
        DeclareLaunchArgument("initial_pose", default_value="", description="Optional RTAB-Map localization seed"),
        DeclareLaunchArgument("database_path", default_value=str(default_db)),
        DeclareLaunchArgument(
            "compact_depth", default_value="true", choices=["true", "false"],
            description="Store depth in millimeters using RVL compression",
        ),
        DeclareLaunchArgument("use_sim_time", default_value="false"),
        DeclareLaunchArgument("gazebo_pose_prior", default_value="false", choices=["true", "false"]),
        DeclareLaunchArgument(
            "planar_registration", default_value="false", choices=["true", "false"],
            description="Constrain registration to x, y and yaw for a flat-floor base",
        ),
        DeclareLaunchArgument("approx_sync", default_value="true"),
        DeclareLaunchArgument("qos", default_value="2", choices=["0", "1", "2"]),
        DeclareLaunchArgument("rviz", default_value="false"),
        OpaqueFunction(function=include_mapping, args=[share]),
    ])
