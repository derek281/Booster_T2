"""Build a live hardware map and preview RViz routes without driving the robot."""

from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def head_publisher(context):
    urdf = LaunchConfiguration("head_urdf").perform(context)
    if not urdf:
        return []
    # The operator supplies the calibrated description and stamped measured joints.
    description = Path(urdf).expanduser().read_text(encoding="utf-8")
    return [Node(
        package="robot_state_publisher", executable="robot_state_publisher",
        name="physical_head_state_publisher",
        parameters=[{
            "robot_description": ParameterValue(description, value_type=str),
            "use_sim_time": False,
            "publish_frequency": 50.0,
        }],
        remappings=[("joint_states", LaunchConfiguration("head_joint_states"))],
    )]


def generate_launch_description():
    share = Path(get_package_share_directory("booster_t2_slam"))

    def include(name, **arguments):
        return IncludeLaunchDescription(
            PythonLaunchDescriptionSource(str(share / "launch" / name)),
            launch_arguments=arguments.items(),
        )

    return LaunchDescription([
        DeclareLaunchArgument("preview_rviz", default_value="true"),
        DeclareLaunchArgument("head_urdf", default_value="",
                              description="Optional calibrated URDF for head TF"),
        DeclareLaunchArgument("head_joint_states", default_value="/joint_states",
                              description="Stamped measured joint angles for the supplied URDF"),
        DeclareLaunchArgument("navigation_config",
                              default_value=str(share / "config/rgbd_navigation.yaml")),
        OpaqueFunction(function=head_publisher),
        include("physical_robot.launch.py", use_sim_time="false", rviz="false"),
        include("rgbd_navigation.launch.py", use_sim_time="false",
                navigation_config=LaunchConfiguration("navigation_config")),
        Node(
            package="rviz2", executable="rviz2", name="physical_navigation_preview",
            condition=IfCondition(LaunchConfiguration("preview_rviz")),
            arguments=["-d", str(share / "config/physical_navigation.rviz")],
            parameters=[{"use_sim_time": False}],
        ),
    ])
