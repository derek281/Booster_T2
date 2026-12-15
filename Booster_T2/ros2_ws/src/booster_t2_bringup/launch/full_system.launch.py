"""Start a single simulation or physical observation graph."""

from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, GroupAction, IncludeLaunchDescription, OpaqueFunction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node, SetRemap


def assemble(context):
    def value(name):
        return LaunchConfiguration(name).perform(context)

    def include(package, file, **arguments):
        launch = Path(get_package_share_directory(package)) / "launch" / file
        return IncludeLaunchDescription(PythonLaunchDescriptionSource(str(launch)),
                                        launch_arguments=arguments.items())

    mode = value("mode")
    sim = mode == "SIM"
    clock = {"use_sim_time": sim}
    if value("enable_auto_scan") == "true" and (not sim or value("start_simulator") == "false"):
        raise RuntimeError("Automatic head scanning requires the verified simulated head interface")
    rgb_topics = {key: value(key) for key in ("rgb_topic", "depth_topic", "camera_info_topic")}
    actions = [
        Node(package="booster_t2_native_adapter", executable="input_monitor", parameters=[clock, rgb_topics]),
        Node(package="booster_t2_sim2real", executable="capture", parameters=[clock, {
            "mode": mode, "joint_topic": value("joint_topic"), "motion_directory": value("motion_directory"),
        }]),
    ]
    args = {"rviz": value("enable_rviz"), **rgb_topics}
    if value("database_path"):
        args["database_path"] = value("database_path")
    if sim and value("start_simulator") == "true":
        actions.append(include("booster_t2_slam", "simulation.launch.py", **args,
                               gazebo_gui=value("gazebo_gui"), keyboard=value("keyboard"),
                               head_scan=value("enable_auto_scan"), enable_slam=value("enable_slam")))
        if value("enable_auto_scan") == "true":
            actions.append(Node(package="booster_t2_sim2real", executable="stationary_scan", parameters=[clock],
                                remappings=[("/boostercamera/head/rgb", rgb_topics["rgb_topic"]),
                                            ("/boostercamera/head/depth", rgb_topics["depth_topic"]),
                                            ("/boostercamera/head/rgb/camera_info", rgb_topics["camera_info_topic"])]))
    elif not sim and value("enable_slam") == "true":
        actions.append(include("booster_t2_slam", "physical_robot.launch.py", **args, use_sim_time="false"))
    if value("enable_exploration") == "true":
        actions.append(Node(package="booster_t2_slam", executable="physical_frontier", parameters=[clock, {"depth_topic": rgb_topics["depth_topic"]}]))
    if value("enable_perception") == "true":
        actions.append(GroupAction([
            SetRemap(src="/camera/image_raw", dst=rgb_topics["rgb_topic"]),
            include("booster_t2_perception", "combined_perception.launch.py", use_fake_camera="false",
                    enable_ocr=value("enable_ocr"), enable_yolo=value("enable_yolo")),
        ]))
    return actions


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument("mode", default_value="SIM", choices=["SIM", "SHADOW", "REAL"]),
        DeclareLaunchArgument("enable_rviz", default_value="true"),
        DeclareLaunchArgument("gazebo_gui", default_value="true"),
        DeclareLaunchArgument("keyboard", default_value="false"),
        DeclareLaunchArgument("start_simulator", default_value="true"),
        DeclareLaunchArgument("enable_slam", default_value="true"),
        DeclareLaunchArgument("enable_auto_scan", default_value="false"),
        DeclareLaunchArgument("enable_exploration", default_value="false"),
        DeclareLaunchArgument("enable_perception", default_value="false"),
        DeclareLaunchArgument("enable_ocr", default_value="true"),
        DeclareLaunchArgument("enable_yolo", default_value="true"),
        DeclareLaunchArgument("rgb_topic", default_value="/boostercamera/head/rgb"),
        DeclareLaunchArgument("depth_topic", default_value="/boostercamera/head/depth"),
        DeclareLaunchArgument("camera_info_topic", default_value="/boostercamera/head/rgb/camera_info"),
        DeclareLaunchArgument("database_path", default_value=""),
        DeclareLaunchArgument("joint_topic", default_value="/joint_states"),
        DeclareLaunchArgument("motion_directory", default_value="~/.ros/booster_motions"),
        OpaqueFunction(function=assemble),
    ])
