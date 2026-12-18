"""Launch physical RGB-D mapping, click-goal planning, and guarded SDK teleop."""

import os
from pathlib import Path
import sys

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess, IncludeLaunchDescription, OpaqueFunction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import EqualsSubstitution, IfElseSubstitution, LaunchConfiguration as Arg
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def configure(context):
    if Arg("hardware_motion").perform(context) == "true" and not Arg("sdk_network_interface").perform(context).strip():
        raise RuntimeError("Set sdk_network_interface to the interface connected to the Booster T2.")
    urdf = Arg("head_urdf").perform(context)
    actions = []
    if Arg("odometry").perform(context) == "native":
        actions.append(Node(
            package="booster_t2_slam", executable="native_body_odometry", output="screen",
            parameters=[{
                "body_frame": Arg("base_frame"), "odom_frame": Arg("odom_frame_id"),
                "odom_topic": Arg("odom_topic"),
            }],
        ))
    if urdf:
        actions.append(Node(
            package="robot_state_publisher", executable="robot_state_publisher",
            parameters=[{"robot_description": ParameterValue(
                Path(urdf).expanduser().read_text(encoding="utf-8"), value_type=str)}],
            remappings=[("joint_states", Arg("head_joint_states"))],
        ))
    directory = os.environ.get("BOOSTER_DASHBOARD_PHYSICAL_DIR")
    script = os.environ.get("BOOSTER_DASHBOARD_PROJECTION_SCRIPT")
    if directory and script:
        actions.append(ExecuteProcess(
            cmd=[sys.executable, script, directory, Arg("database_path"), "",
                 "--ros-args", "-r", "__node:=dashboard_physical_perception",
                 "-p", ["rgb_topic:=", Arg("rgb_topic")],
                 "-p", ["depth_topic:=", Arg("depth_topic")],
                 "-p", ["camera_info_topic:=", Arg("camera_info_topic")],
                 "-p", "sync_slop:=0.025"],
            output="screen",
        ))
    return actions


def generate_launch_description():
    topics = {
        "rgb_topic": "/boostercamera/head/rgb",
        "depth_topic": "/boostercamera/head/depth",
        "camera_info_topic": "/boostercamera/head/rgb/camera_info",
    }
    share = Path(get_package_share_directory("booster_t2_slam"))
    armed = ParameterValue(Arg("hardware_motion"), value_type=bool)
    return LaunchDescription([
        *(DeclareLaunchArgument(key, default_value=value) for key, value in topics.items()),
        DeclareLaunchArgument("hardware_motion", default_value="false", choices=["true", "false"]),
        DeclareLaunchArgument("sdk_network_interface", default_value=""),
        DeclareLaunchArgument("sdk_domain_id", default_value="0"),
        DeclareLaunchArgument("base_frame", default_value="base_footprint"),
        DeclareLaunchArgument("odometry", default_value="rgbd", choices=["rgbd", "topic", "tf", "native"]),
        DeclareLaunchArgument("odom_topic", default_value="/odom"),
        DeclareLaunchArgument("odom_frame_id", default_value="odom"),
        DeclareLaunchArgument("database_path", default_value=""),
        DeclareLaunchArgument("head_urdf", default_value=""),
        DeclareLaunchArgument("head_joint_states", default_value="/joint_states"),
        OpaqueFunction(function=configure),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(str(share / "launch/slam.launch.py")),
            launch_arguments={**{key: Arg(key) for key in topics},
                              **{key: Arg(key) for key in ("odom_topic", "odom_frame_id", "database_path")},
                              "odometry": IfElseSubstitution(EqualsSubstitution(Arg("odometry"), "native"), "tf", Arg("odometry")),
                              "planar_registration": "false",
                              "frame_id": Arg("base_frame"), "use_sim_time": "false", "rviz": "false"}.items(),
        ),
        Node(package="booster_t2_slam", executable="physical_dashboard", output="screen",
             parameters=[{"base_frame": Arg("base_frame"), "depth_topic": Arg("depth_topic"),
                          "enable_motion": armed}]),
        Node(package="booster_t2_ros_bridge", executable="booster_t2_bridge_node", output="screen"),
        Node(package="booster_t2_ros_bridge", executable="booster_t2_teleop_node", output="screen",
             parameters=[{"sdk_backend_enabled": armed, "physical_execution_enabled": armed,
                          "sdk_network_interface": ParameterValue(Arg("sdk_network_interface"), value_type=str),
                          "sdk_domain_id": ParameterValue(Arg("sdk_domain_id"), value_type=int)}],
             remappings=[(f"/booster_t2/teleop/{name}", f"/booster_t2/dashboard_sdk/{name}")
                         for name in ("cmd_vel", "deadman", "execute_enable")]),
    ])
