"""Run RGB-D SLAM and frontier exploration with hardware motion opt-in."""

from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    share = Path(get_package_share_directory("booster_t2_slam"))
    depth = LaunchConfiguration("depth_topic")
    base = LaunchConfiguration("base_frame")
    return LaunchDescription([
        DeclareLaunchArgument("hardware_motion", default_value="false", choices=["true", "false"]),
        DeclareLaunchArgument("start_slam", default_value="true"),
        DeclareLaunchArgument("exploration_rviz", default_value="true"),
        DeclareLaunchArgument("base_frame", default_value="base_footprint"),
        DeclareLaunchArgument("depth_topic", default_value="/boostercamera/head/depth"),
        DeclareLaunchArgument("clearance_m", default_value="0.45"),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(str(share / "launch/physical_robot.launch.py")),
            launch_arguments={"use_sim_time": "false", "frame_id": base, "depth_topic": depth,
                              "localization": "false", "rviz": "false"}.items(),
            condition=IfCondition(LaunchConfiguration("start_slam")),
        ),
        Node(
            package="booster_t2_slam", executable="physical_frontier", output="screen",
            parameters=[{
                "hardware_motion": ParameterValue(LaunchConfiguration("hardware_motion"), value_type=bool),
                "base_frame": ParameterValue(base, value_type=str),
                "depth_topic": ParameterValue(depth, value_type=str),
                "clearance_m": ParameterValue(LaunchConfiguration("clearance_m"), value_type=float),
            }],
        ),
        Node(
            package="rviz2", executable="rviz2", name="physical_exploration_rviz",
            condition=IfCondition(LaunchConfiguration("exploration_rviz")),
            arguments=["-d", str(share / "config/physical_navigation.rviz")],
        ),
    ])
