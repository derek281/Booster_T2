"""Survey the Gazebo corridor with RGB-D SLAM and follow an independent Nav2 route."""

from pathlib import Path
from shutil import which

from ament_index_python.packages import get_package_share_directory
from ament_index_python.resources import has_resource
from launch import LaunchDescription
from launch.actions import (
    AppendEnvironmentVariable,
    DeclareLaunchArgument,
    ExecuteProcess,
    IncludeLaunchDescription,
    OpaqueFunction,
    Shutdown,
)
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import IfElseSubstitution, LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


CAMERA_HEIGHT = "1.362322"
CAMERA_PITCH = "0.436332313"


def check_gazebo_dependencies(context):
    packages = (
        "ros_gz_bridge",
        "nav2_planner",
        "nav2_navfn_planner",
        "nav2_lifecycle_manager",
    )
    missing = [package for package in packages if not has_resource("packages", package)]
    if which("gz", path=context.environment.get("PATH")) is None:
        missing.insert(0, "gz")
    if missing:
        raise RuntimeError(
            f"Missing corridor runtime dependencies ({', '.join(missing)}). Source the "
            "workspace's .gazebo-runtime/setup.bash if available, or install "
            "ros-kilted-ros-gz ros-kilted-nav2-planner ros-kilted-nav2-navfn-planner "
            "ros-kilted-nav2-lifecycle-manager and source /opt/ros/kilted/setup.bash."
        )


def generate_launch_description():
    """Connect the simulated wheeled base, RGB-D mapper, and map-based follower."""
    share = Path(get_package_share_directory("booster_t2_slam"))
    models = share / "models"
    world = share / "worlds" / "booster_rgbd_corridor.sdf"
    config = share / "config"
    mapping_route = LaunchConfiguration("survey")
    six_dof = LaunchConfiguration("six_dof")
    sim_time = {"use_sim_time": True}

    return LaunchDescription([
        DeclareLaunchArgument("gazebo_gui", default_value="false"),
        DeclareLaunchArgument("rviz", default_value="false"),
        DeclareLaunchArgument(
            "six_dof", default_value="false",
            description="Use wheel/IMU 3D odometry and unconstrained RGB-D map registration",
        ),
        DeclareLaunchArgument("survey", default_value="true"),
        DeclareLaunchArgument("auto_navigate", default_value="true"),
        DeclareLaunchArgument("apriltags", default_value="true"),
        DeclareLaunchArgument(
            "portrait_assets",
            default_value=str(
                Path.home() / ".local/share/booster_t2/face_video_demo/corridor_assets"
            ),
            description="Directory containing corridor_demo_portraits/person-{1,2}.png",
        ),
        DeclareLaunchArgument(
            "database_path",
            default_value=IfElseSubstitution(
                six_dof,
                if_value=str(Path.home() / ".ros" / "booster_t2_corridor_6dof.db"),
                else_value=str(Path.home() / ".ros" / "booster_t2_corridor.db"),
            ),
        ),
        OpaqueFunction(function=check_gazebo_dependencies),
        AppendEnvironmentVariable("GZ_SIM_RESOURCE_PATH", str(models), prepend=True),
        AppendEnvironmentVariable(
            "GZ_SIM_RESOURCE_PATH", LaunchConfiguration("portrait_assets"), prepend=True,
        ),
        ExecuteProcess(
            cmd=["gz", "sim", "-s", "-r", "--headless-rendering", str(world)],
            on_exit=[Shutdown(reason="Gazebo corridor server stopped")],
            output="screen",
        ),
        ExecuteProcess(
            cmd=["gz", "sim", "-g", "--gui-config", str(config / "gazebo_corridor.config")],
            condition=IfCondition(LaunchConfiguration("gazebo_gui")),
            output="screen",
        ),
        Node(
            package="ros_gz_bridge",
            executable="parameter_bridge",
            name="corridor_rgbd_bridge",
            parameters=[{"config_file": str(config / "gazebo_rgbd_bridge.yaml")}],
            output="screen",
        ),
        Node(
            package="ros_gz_bridge",
            executable="parameter_bridge",
            name="corridor_wheel_bridge",
            arguments=[
                "/booster_corridor/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist",
                "/booster_corridor/wheel_odom@nav_msgs/msg/Odometry[gz.msgs.Odometry",
                "/booster_corridor/imu@sensor_msgs/msg/Imu[gz.msgs.IMU",
            ],
            output="screen",
        ),
        Node(
            package="booster_t2_slam",
            executable="gazebo_corridor_odometry",
            parameters=[sim_time, {"six_dof": ParameterValue(six_dof, value_type=bool)}],
            output="screen",
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(str(share / "launch" / "camera_tf.launch.py")),
        ),
        Node(
            package="tf2_ros",
            executable="static_transform_publisher",
            name="corridor_camera_mount",
            arguments=[
                "--z", CAMERA_HEIGHT, "--pitch", CAMERA_PITCH,
                "--frame-id", "base_footprint", "--child-frame-id", "camera_link",
            ],
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(str(share / "launch" / "rgbd_mapping.launch.py")),
            launch_arguments={
                "use_sim_time": "true",
                "approx_rgbd_sync": "false",
                "frame_id": "base_footprint",
                "odom_frame_id": "wheel_odom",
                "visual_odometry": "false",
                "database_path": LaunchConfiguration("database_path"),
                "rviz": LaunchConfiguration("rviz"),
                "rviz_cfg": str(config / "gazebo_corridor.rviz"),
                "slam_args": [
                    IfElseSubstitution(
                        six_dof,
                        if_value="--Reg/Force3DoF false --Mem/UseOdomGravity true ",
                        else_value="--Reg/Force3DoF true ",
                    ),
                    "--RGBD/CreateOccupancyGrid true "
                    "--Grid/Sensor 1 --Grid/3D true --Grid/RangeMax 6.0 "
                    "--Grid/CellSize 0.05 --Grid/MaxGroundHeight 0.16 "
                    "--Grid/MaxObstacleHeight 1.65 --RGBD/LinearUpdate 0.20 "
                    "--RGBD/AngularUpdate 0.14 --Rtabmap/DetectionRate 2.0 "
                    "--Vis/MinInliers 35 --Rtabmap/LoopThr 1.0 "
                    "--RGBD/ProximityOdomGuess true --RGBD/LocalRadius 0.65 "
                    "--RGBD/ProximityAngle 12 --RGBD/ProximityPathFilteringRadius 0.25 "
                    "--RGBD/MaxLoopClosureDistance 0.40 --RGBD/OptimizeMaxError 0.15"
                ],
            }.items(),
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(str(share / "launch" / "rgbd_navigation.launch.py")),
            launch_arguments={
                "navigation_config": str(config / "gazebo_corridor_navigation.yaml"),
            }.items(),
        ),
        Node(
            package="booster_t2_slam",
            executable="gazebo_path_follower",
            parameters=[sim_time, {
                "wheel_control": True,
                "wait_for_mapping_route": ParameterValue(mapping_route, value_type=bool),
            }],
            output="screen",
        ),
        Node(
            package="booster_t2_slam",
            executable="gazebo_corridor_mission",
            condition=IfCondition(mapping_route),
            parameters=[str(config / "gazebo_corridor_survey.yaml"), sim_time, {
                "auto_navigate": ParameterValue(
                    LaunchConfiguration("auto_navigate"), value_type=bool,
                ),
            }],
            output="screen",
        ),
        Node(
            package="booster_t2_slam",
            executable="corridor_apriltags",
            condition=IfCondition(LaunchConfiguration("apriltags")),
            parameters=[sim_time],
            output="screen",
        ),
    ])
