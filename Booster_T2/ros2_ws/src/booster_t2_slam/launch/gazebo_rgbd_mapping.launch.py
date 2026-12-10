"""Run the Booster T2 head-height camera rig and RTAB-Map in Gazebo."""

from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import (
    DeclareLaunchArgument,
    ExecuteProcess,
    IncludeLaunchDescription,
    Shutdown,
)
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import AndSubstitution, LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    share = Path(get_package_share_directory("booster_t2_slam"))
    world = share / "worlds" / "booster_rgbd_room.sdf"

    return LaunchDescription([
        DeclareLaunchArgument("move_camera", default_value="true"),
        DeclareLaunchArgument(
            "gazebo_gui",
            default_value="false",
            description="Open a Gazebo window showing the camera rig and room",
        ),
        DeclareLaunchArgument("rviz", default_value="false"),
        DeclareLaunchArgument(
            "navigation", default_value="false", description="Enable Nav2 path planning",
        ),
        DeclareLaunchArgument(
            "follow_path", default_value="false", description="Move the simulated rig along the plan",
        ),
        DeclareLaunchArgument(
            "database_path",
            default_value=str(Path.home() / ".ros" / "booster_t2_gazebo_rgbd.db"),
        ),
        ExecuteProcess(
            cmd=["gz", "sim", "-s", "-r", "--headless-rendering", str(world)],
            on_exit=[Shutdown(reason="Gazebo server stopped")],
            output="screen",
        ),
        ExecuteProcess(
            cmd=["gz", "sim", "-g", "--gui-config", str(share / "config" / "gazebo_room.config")],
            condition=IfCondition(LaunchConfiguration("gazebo_gui")),
            output="screen",
        ),
        Node(
            package="ros_gz_bridge",
            executable="parameter_bridge",
            arguments=["/world/booster_rgbd/set_pose@ros_gz_interfaces/srv/SetEntityPose"],
            parameters=[{
                "config_file": str(share / "config" / "gazebo_rgbd_bridge.yaml"),
            }],
            output="screen",
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(str(share / "launch" / "camera_tf.launch.py")),
        ),
        Node(
            package="tf2_ros",
            executable="static_transform_publisher",
            name="gazebo_camera_mount_tf",
            arguments=[
                "--z", "1.362322", "--pitch", "0.6084217732",
                "--frame-id", "base_footprint", "--child-frame-id", "camera_link",
            ],
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(str(share / "launch" / "rgbd_mapping.launch.py")),
            launch_arguments={
                "use_sim_time": "true",
                "approx_rgbd_sync": "false",
                "frame_id": "base_footprint",
                "database_path": LaunchConfiguration("database_path"),
                "rviz": LaunchConfiguration("rviz"),
                "rviz_cfg": str(share / "config" / "gazebo_rgbd.rviz"),
            }.items(),
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(str(share / "launch" / "rgbd_navigation.launch.py")),
            condition=IfCondition(LaunchConfiguration("navigation")),
        ),
        Node(
            package="booster_t2_slam",
            executable="gazebo_path_follower",
            parameters=[{
                "use_sim_time": True,
                "wait_for_mapping_route": ParameterValue(
                    LaunchConfiguration("move_camera"), value_type=bool,
                ),
            }],
            condition=IfCondition(AndSubstitution(
                LaunchConfiguration("navigation"), LaunchConfiguration("follow_path"),
            )),
            output="screen",
        ),
        Node(
            package="booster_t2_slam",
            executable="gazebo_camera_route",
            parameters=[{"use_sim_time": True}],
            condition=IfCondition(LaunchConfiguration("move_camera")),
            output="screen",
        ),
    ])
