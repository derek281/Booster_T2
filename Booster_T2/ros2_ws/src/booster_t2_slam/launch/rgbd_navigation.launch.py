"""Plan paths on the occupancy grid provided by RGB-D SLAM."""

from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    share = Path(get_package_share_directory("booster_t2_slam"))
    config = LaunchConfiguration("navigation_config")
    clock = {"use_sim_time": ParameterValue(LaunchConfiguration("use_sim_time"), value_type=bool)}

    return LaunchDescription([
        DeclareLaunchArgument("use_sim_time", default_value="true"),
        DeclareLaunchArgument(
            "navigation_config", default_value=str(share / "config" / "rgbd_navigation.yaml"),
        ),
        Node(
            package="nav2_planner",
            executable="planner_server",
            name="planner_server",
            parameters=[config, clock],
            output="screen",
        ),
        Node(
            package="nav2_lifecycle_manager",
            executable="lifecycle_manager",
            name="navigation_planner_lifecycle",
            parameters=[clock, {"autostart": True, "node_names": ["planner_server"]}],
            output="screen",
        ),
        Node(
            package="booster_t2_slam",
            executable="rgbd_navigation_goal",
            parameters=[clock],
            output="screen",
        ),
    ])
