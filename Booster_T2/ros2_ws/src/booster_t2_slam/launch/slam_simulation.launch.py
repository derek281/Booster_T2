#!/usr/bin/env python3

from datetime import datetime
from pathlib import Path

from ament_index_python.packages import (
    get_package_share_directory,
)

from launch import LaunchDescription

from launch.actions import (
    DeclareLaunchArgument,
    IncludeLaunchDescription,
)

from launch.launch_description_sources import (
    PythonLaunchDescriptionSource,
)

from launch.substitutions import LaunchConfiguration

from launch_ros.actions import Node

from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():

    # Locate the installed Booster T2 SLAM package.
    package_share = Path(
        get_package_share_directory("booster_t2_slam")
    )

    # Default offline RGB-D dataset location.
    default_dataset = (
        Path.home()
        / "booster_t2_sim"
        / "02_offline"
        / "datasets"
        / "rgbd_dataset_freiburg1_desk"
    )

    # Permanent database directory.
    database_dir = (
        Path.home()
        / "booster_t2_validation"
        / "slam"
        / "databases"
    )

    database_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    # Generate a new database name for every launch.
    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    default_database = (
        database_dir
        / f"booster_t2_slam_{timestamp}.db"
    )

    # Configurable launch parameters.
    dataset_root = LaunchConfiguration("dataset_root")
    playback_rate = LaunchConfiguration("playback_rate")
    start_delay = LaunchConfiguration("start_delay")
    loop = LaunchConfiguration("loop")
    rtabmap_viz = LaunchConfiguration("rtabmap_viz")
    rviz = LaunchConfiguration("rviz")
    database_path = LaunchConfiguration("database_path")

    # Reuse the existing static camera TF launch.
    camera_tf = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            str(
                package_share
                / "launch"
                / "camera_tf.launch.py"
            )
        )
    )

    # Reuse the existing RTAB-Map mapping launch.
    mapping = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            str(
                package_share
                / "launch"
                / "rgbd_mapping.launch.py"
            )
        ),
        launch_arguments={
            "use_sim_time": "false",
            "rtabmap_viz": rtabmap_viz,
            "rviz": rviz,
            "database_path": database_path,
        }.items(),
    )

    # Start the existing RGB-D dataset playback node.
    playback = Node(
        package="booster_t2_slam",
        executable="rgbd_playback_node",
        name="rgbd_playback_node",
        output="screen",
        parameters=[{
            "use_sim_time": False,

            "dataset_root": ParameterValue(
                dataset_root,
                value_type=str,
            ),

            "playback_rate": ParameterValue(
                playback_rate,
                value_type=float,
            ),

            "start_delay": ParameterValue(
                start_delay,
                value_type=float,
            ),

            "loop": ParameterValue(
                loop,
                value_type=bool,
            ),

            "frame_id": "camera_optical_frame",

            "rgb_topic":
                "/boostercamera/head/rgb",

            "depth_topic":
                "/boostercamera/head/depth",

            "camera_info_topic":
                "/boostercamera/head/rgb/camera_info",
        }],
    )

    # Declare arguments and start all components.
    return LaunchDescription([

        DeclareLaunchArgument(
            "dataset_root",
            default_value=str(default_dataset),
            description="Offline RGB-D dataset directory",
        ),

        DeclareLaunchArgument(
            "playback_rate",
            default_value="0.2",
            description="Dataset playback speed multiplier",
        ),

        DeclareLaunchArgument(
            "start_delay",
            default_value="15.0",
            description="Delay before publishing RGB-D data",
        ),

        DeclareLaunchArgument(
            "loop",
            default_value="false",
            description="Repeat dataset playback",
        ),

        DeclareLaunchArgument(
            "rtabmap_viz",
            default_value="false",
            description="Enable RTAB-Map graphical interface",
        ),

        DeclareLaunchArgument(
            "rviz",
            default_value="false",
            description="Enable RViz2 visualization",
        ),

        DeclareLaunchArgument(
            "database_path",
            default_value=str(default_database),
            description="Persistent SLAM database path",
        ),

        camera_tf,

        mapping,

        playback,

    ])
