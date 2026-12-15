"""Run the jointed native Gazebo sensor carrier and shared RTAB-Map."""

from contextlib import ExitStack
import fcntl
import hashlib
import os
from pathlib import Path
from shutil import which
import subprocess
from tempfile import TemporaryDirectory, gettempdir
import time

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import (
    AppendEnvironmentVariable, DeclareLaunchArgument, ExecuteProcess, IncludeLaunchDescription,
    OpaqueFunction, RegisterEventHandler, Shutdown,
)
from launch.conditions import IfCondition
from launch.event_handlers import OnShutdown
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
import rclpy
from rclpy.context import Context
import yaml

from booster_t2_slam.sim_sensor_rig import create_world


TOPICS = {
    "rgb_topic": "/boostercamera/head/rgb",
    "depth_topic": "/boostercamera/head/depth",
    "camera_info_topic": "/boostercamera/head/rgb/camera_info",
    "odom_topic": "/odom",
    "joint_states_topic": "/joint_states",
    "body_imu_topic": "/imu/data",
}


def reserve_simulation(context, resources, rgb_topic):
    domain = int(context.environment.get("ROS_DOMAIN_ID") or "0")
    partition = context.environment.get("GZ_PARTITION") or "<Gazebo default partition>"
    locks = Path(gettempdir()) / f"booster-t2-slam-{os.getuid()}"
    locks.mkdir(mode=0o700, exist_ok=True)
    for label, value in (("ROS domain", str(domain)), ("Gazebo partition", partition)):
        key = hashlib.sha256(f"{label}:{value}".encode()).hexdigest()
        lock = resources.enter_context((locks / key).open("a"))
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise RuntimeError(
                f"The SLAM simulator already owns {label} {value!r}. Stop that launch "
                "with Ctrl+C, or select a different ROS_DOMAIN_ID and GZ_PARTITION."
            ) from None

    # A Gazebo server can outlive its ROS launch and keep publishing on Gazebo Transport.
    gz = which("gz", path=context.environment.get("PATH"))
    if not gz:
        raise RuntimeError("Source your Gazebo Ionic and ROS-Gazebo runtime before launching.")
    listing = subprocess.run(
        [gz, "topic", "-l"], env=dict(context.environment),
        capture_output=True, text=True, check=True, timeout=8,
    )
    if any(topic.startswith("/world/") and topic.endswith("/clock")
           for topic in listing.stdout.splitlines()):
        raise RuntimeError(
            f"Gazebo partition {partition!r} already has a running world. "
            "Stop the previous Gazebo server or choose a fresh GZ_PARTITION."
        )

    # Also catch an older launch that predates the local session lock.
    ros_context = Context()
    with rclpy.init(args=[], context=ros_context, domain_id=domain):
        probe = rclpy.create_node(f"slam_session_check_{os.getpid()}", context=ros_context,
                                  enable_rosout=False, start_parameter_services=False)
        try:
            deadline = time.monotonic() + 1.5
            while time.monotonic() < deadline:
                for topic in ("/clock", rgb_topic):
                    if probe.count_publishers(topic):
                        raise RuntimeError(
                            f"ROS domain {domain} already has a publisher on {topic}. "
                            "Stop the previous simulation with Ctrl+C or choose a free "
                            "ROS_DOMAIN_ID and a unique GZ_PARTITION."
                        )
                time.sleep(0.15)
        finally:
            probe.destroy_node()


def launch_simulation(context, share):
    topics = {name: LaunchConfiguration(name).perform(context) for name in TOPICS}
    with ExitStack() as resources:
        reserve_simulation(context, resources, topics["rgb_topic"])
        actions = simulation_actions(context, share, topics, resources)
        cleanup = resources.pop_all()
    return [
        RegisterEventHandler(OnShutdown(on_shutdown=[OpaqueFunction(function=lambda _: cleanup.close())])),
        *actions,
    ]


def simulation_actions(context, share, topics, resources):
    get_package_share_directory("ros_gz_bridge")
    rate = float(LaunchConfiguration("camera_rate").perform(context))
    if not 0 < rate <= 30:
        raise RuntimeError("camera_rate must be greater than zero and at most 30 Hz.")
    work = Path(resources.enter_context(TemporaryDirectory(prefix="t2-slam-gazebo-")))
    world = work / "simulation.sdf"
    create_world(share, world, rate)
    bridges = yaml.safe_load((share / "config/gazebo_rgbd_bridge.yaml").read_text())
    clock_bridge = next(item for item in bridges if item["ros_topic_name"] == "/clock")
    bridges.remove(clock_bridge)
    clock_topic = clock_bridge["gz_topic_name"]
    for item in bridges:
        for key in ("rgb_topic", "depth_topic", "camera_info_topic"):
            if item["ros_topic_name"] == TOPICS[key]:
                item["ros_topic_name"] = topics[key]
    odometry = LaunchConfiguration("odometry").perform(context)
    for ros, gz, ros_type, gz_type in [
        (topics["odom_topic"], "/booster_corridor/wheel_odom", "nav_msgs/msg/Odometry", "Odometry"),
        (topics["body_imu_topic"], "/booster_corridor/imu", "sensor_msgs/msg/Imu", "IMU"),
        (topics["joint_states_topic"], "/slam_validation/joints", "sensor_msgs/msg/JointState", "Model"),
        ("/tf", "/booster_corridor/wheel_tf", "tf2_msgs/msg/TFMessage", "Pose_V"),
    ]:
        if ros == "/tf" and odometry in ("gazebo", "rgbd"):
            continue  # A single source owns the base transform.
        bridges.append(dict(ros_topic_name=ros, gz_topic_name=gz, ros_type_name=ros_type,
                            gz_type_name=f"gz.msgs.{gz_type}", direction="GZ_TO_ROS"))
    bridge_path = work / "bridge.yaml"
    if LaunchConfiguration("keyboard").perform(context) == "true":
        bridges.append(dict(
            ros_topic_name="/slam_validation/cart/cmd_vel",
            gz_topic_name="/booster_corridor/cmd_vel",
            ros_type_name="geometry_msgs/msg/Twist",
            gz_type_name="gz.msgs.Twist",
            direction="ROS_TO_GZ",
        ))
    if LaunchConfiguration("head_scan").perform(context) == "true":
        for joint in ("aa_head_yaw_joint", "head_pitch_joint"):
            topic = f"/slam_validation/head/{joint}"
            bridges.append(dict(ros_topic_name=topic, gz_topic_name=topic,
                                ros_type_name="std_msgs/msg/Float64", gz_type_name="gz.msgs.Double",
                                direction="ROS_TO_GZ"))
    bridge_path.write_text(yaml.safe_dump(bridges))
    slam_args = {key: topics[key] for key in ("rgb_topic", "depth_topic", "camera_info_topic", "odom_topic")}
    slam_args.update(
        use_sim_time="true", frame_id="base_footprint", odom_frame_id="wheel_odom",
        planar_registration="true",
    )
    if odometry == "gazebo":
        slam_args.update(
            odometry="tf", odom_frame_id="gazebo_cart_odom", planar_registration="false",
            approx_sync="false", gazebo_pose_prior="true",
        )
    return [
        AppendEnvironmentVariable("GZ_SIM_RESOURCE_PATH", str(share / "models"), prepend=True),
        AppendEnvironmentVariable("GZ_SIM_RESOURCE_PATH", LaunchConfiguration("portrait_assets"), prepend=True),
        ExecuteProcess(cmd=["gz", "sim", "-s", "-r", "--headless-rendering", str(world)],
                       name="slam_gazebo", on_exit=[Shutdown(reason="Gazebo server stopped")], output="screen"),
        ExecuteProcess(cmd=["gz", "sim", "-g", "--gui-config", str(share / "config/gazebo_corridor.config")],
                       condition=IfCondition(LaunchConfiguration("gazebo_gui")), output="screen"),
        # Keep simulation time independent of image transport and the nodes that consume it.
        Node(package="ros_gz_bridge", executable="parameter_bridge", name="slam_clock_bridge",
             arguments=[f"{clock_topic}@rosgraph_msgs/msg/Clock[gz.msgs.Clock"],
             remappings=[(clock_topic, "/clock")], output="screen"),
        Node(package="ros_gz_bridge", executable="parameter_bridge", name="slam_sensor_bridge",
             parameters=[{"config_file": str(bridge_path), "use_sim_time": True}], output="screen"),
        Node(package="booster_t2_slam", executable="sim_cart_pose",
             condition=IfCondition(str(odometry == "gazebo").lower()), output="screen"),
        Node(package="booster_t2_slam", executable="cart_keyboard",
             condition=IfCondition(LaunchConfiguration("keyboard")), output="screen"),
        Node(package="robot_state_publisher", executable="robot_state_publisher",
             name="slam_head_state_publisher",
             parameters=[{"robot_description": (share / "config/gazebo_head.urdf").read_text(),
                          "use_sim_time": True, "publish_frequency": 40.0}],
             remappings=[("joint_states", topics["joint_states_topic"])]),
        IncludeLaunchDescription(PythonLaunchDescriptionSource(str(share / "launch/slam.launch.py")),
                                 launch_arguments=slam_args.items(),
                                 condition=IfCondition(LaunchConfiguration("enable_slam"))),
    ]


def generate_launch_description():
    share = Path(get_package_share_directory("booster_t2_slam"))
    return LaunchDescription([
        *(DeclareLaunchArgument(name, default_value=topic) for name, topic in TOPICS.items()),
        DeclareLaunchArgument("gazebo_gui", default_value="false"),
        DeclareLaunchArgument("enable_slam", default_value="true"),
        DeclareLaunchArgument("head_scan", default_value="false", choices=["true", "false"]),
        DeclareLaunchArgument("keyboard", default_value="false", choices=["true", "false"],
                              description="Open hold-to-drive controls for the simulated cart"),
        DeclareLaunchArgument("odometry", default_value="gazebo", choices=["gazebo", "tf", "topic", "rgbd"]),
        DeclareLaunchArgument("camera_rate", default_value="12"),
        DeclareLaunchArgument(
            "compact_depth", default_value="true", choices=["true", "false"],
            description="Store depth in millimeters using RVL compression",
        ),
        DeclareLaunchArgument("portrait_assets", default_value=str(
            Path.home() / ".local/share/booster_t2/face_video_demo/corridor_assets")),
        OpaqueFunction(function=launch_simulation, args=[share]),
    ])
