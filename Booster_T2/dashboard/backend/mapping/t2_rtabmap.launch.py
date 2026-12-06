"""RTAB-Map mapping of the Booster T2: head RGB-D camera + IMU (ROS 2 Humble, RTAB-Map 0.23).

The dashboard starts it (Navigation page, ``app/services/mapping_runtime.py``);
by hand, from a shell with ROS 2 and ros2_ws sourced::

    ros2 launch ~/robot_project/booster_t2/dashboard/backend/mapping/t2_rtabmap.launch.py \\
        rgb_topic:=/camera/head/color/image_raw \\
        depth_topic:=/camera/head/aligned_depth_to_color/image_raw \\
        camera_info_topic:=/camera/head/color/camera_info new_map:=true

Nodes (namespace /booster_t2/mapping; TF map -> t2_vo_odom -> t2_ground -> trunk -> head -> camera):

* ``rgbd_sync``: colour + depth (registered to colour) + camera info -> ``rgbd_image``;
* ``rgbd_odometry``: visual odometry of the ground frame, initialised and kept
  gravity-aligned by the IMU (``wait_imu_to_init``); it publishes ``odom`` only
  (``t2_mapping`` publishes it as TF unless the robot's /tf already places the trunk);
* ``rtabmap``: the SLAM graph, loop closures and the 2D occupancy grid ``map``
  from the depth image (obstacles 0.08 – 1.9 m above the floor);
* ``t2_mapping``: the IMU, the T2's missing TF and the status for the dashboard.

Reads the robot's topics only; publishes nothing the robot subscribes to.
"""

import os

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess, OpaqueFunction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

BACKEND_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAMESPACE = "/booster_t2/mapping"
GROUND_FRAME = "t2_ground"
ODOM_FRAME = "t2_vo_odom"
MAP_FRAME = "map"
BEST_EFFORT = 2  # RTAB-Map QoS: matches both best-effort and reliable publishers
QUIET = ["--log-level", "warn"]  # RTAB-Map logs every frame at info; the dashboard keeps warnings and errors

# RTAB-Map parameters (strings, as RTAB-Map expects them).
SLAM_PARAMETERS = {
    "Rtabmap/DetectionRate": "1",
    "RGBD/CreateOccupancyGrid": "true",
    "RGBD/LinearUpdate": "0.1",
    "RGBD/AngularUpdate": "0.1",
    "Mem/IncrementalMemory": "true",
    "Mem/InitWMWithAllNodes": "false",
    "Reg/Force3DoF": "false",
    "Optimizer/GravitySigma": "0.3",
    "Vis/MinInliers": "15",
    # 2D occupancy grid from the depth image, heights above the ground frame (the floor).
    "Grid/Sensor": "1",
    "Grid/3D": "false",
    "Grid/CellSize": "0.05",
    "Grid/RangeMax": "4.0",
    "Grid/RayTracing": "true",
    "Grid/NormalsSegmentation": "false",
    "Grid/MaxGroundHeight": "0.08",
    "Grid/MaxObstacleHeight": "1.9",
    # The robot's own arms in front of the camera are not obstacles.
    "Grid/FootprintLength": "0.5",
    "Grid/FootprintWidth": "0.7",
    "Grid/FootprintHeight": "2.0",
}
ODOM_PARAMETERS = {
    "Odom/Strategy": "0",
    # A lost frame restarts odometry from its last pose (RTAB-Map links the new session when it recognises a place).
    "Odom/ResetCountdown": "1",
    "Vis/MinInliers": "15",
    "Reg/Force3DoF": "false",
}


def _bool(context, name):
    return LaunchConfiguration(name).perform(context).strip().lower() in ("1", "true", "yes")


def _nodes(context, *_args, **_kwargs):
    arg = lambda name: LaunchConfiguration(name).perform(context)  # noqa: E731
    imu = f"{NAMESPACE}/imu"
    common = {"frame_id": GROUND_FRAME, "wait_for_transform": 0.2, "qos_imu": BEST_EFFORT}
    env = {"PYTHONPATH": os.pathsep.join(p for p in (BACKEND_DIR, os.environ.get("PYTHONPATH", "")) if p)}
    t2_node = ExecuteProcess(
        cmd=["python3", "-m", "mapping.t2_mapping_node", "--ros-args", "-r", f"__ns:={NAMESPACE}",
             "-p", f"camera_info_topic:={arg('camera_info_topic')}",
             "-p", f"low_state_topic:={arg('low_state_topic')}",
             "-p", f"robot_imu_topic:={arg('robot_imu_topic')}",
             "-p", f"imu_source:={arg('imu_source')}",
             "-p", f"ground_frame:={GROUND_FRAME}", "-p", f"odom_frame:={ODOM_FRAME}", "-p", f"map_frame:={MAP_FRAME}",
             *(["-p", f"urdf_path:={arg('urdf_path')}"] if arg("urdf_path") else [])],
        cwd=BACKEND_DIR, additional_env=env, output="screen", name="t2_mapping",
    )
    rgbd_sync = Node(
        package="rtabmap_sync", executable="rgbd_sync", name="rgbd_sync", namespace=NAMESPACE, output="screen", ros_arguments=QUIET,
        parameters=[{"approx_sync": True, "approx_sync_max_interval": 0.05, "qos": BEST_EFFORT, "qos_camera_info": BEST_EFFORT,
                     "decimation": int(arg("decimation")), "topic_queue_size": 2, "sync_queue_size": 10,
                     "image_transport": arg("image_transport"), "depth_transport": arg("depth_transport")}],
        remappings=[("rgb/image", arg("rgb_topic")), ("depth/image", arg("depth_topic")), ("rgb/camera_info", arg("camera_info_topic"))],
    )
    odometry = Node(
        package="rtabmap_odom", executable="rgbd_odometry", name="rgbd_odometry", namespace=NAMESPACE, output="screen", ros_arguments=QUIET,
        parameters=[{**common, **ODOM_PARAMETERS, "odom_frame_id": ODOM_FRAME, "publish_tf": False, "subscribe_rgbd": True,
                     "wait_imu_to_init": True, "max_update_rate": float(arg("odom_max_hz"))}],
        remappings=[("imu", imu)],
    )
    slam = Node(
        package="rtabmap_slam", executable="rtabmap", name="rtabmap", namespace=NAMESPACE, output="screen", ros_arguments=QUIET,
        parameters=[{**common, **SLAM_PARAMETERS, "map_frame_id": MAP_FRAME, "odom_frame_id": "", "publish_tf": True,
                     "subscribe_depth": False, "subscribe_rgb": False, "subscribe_rgbd": True, "subscribe_odom_info": True,
                     "approx_sync": False, "database_path": arg("database_path")}],
        remappings=[("imu", imu)],
        arguments=["--delete_db_on_start"] if _bool(context, "new_map") else [],
    )
    return [t2_node, rgbd_sync, odometry, slam]


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument("rgb_topic", description="Head colour image (sensor_msgs/Image)"),
        DeclareLaunchArgument("depth_topic", description="Head depth image registered to the colour image"),
        DeclareLaunchArgument("camera_info_topic", description="Camera info of the colour image"),
        DeclareLaunchArgument("database_path", default_value=os.path.expanduser("~/.local/share/robot_dashboard/mapping/rtabmap.db")),
        DeclareLaunchArgument("new_map", default_value="true", description="true: start a new map; false: continue the database"),
        DeclareLaunchArgument("decimation", default_value="1", description="Image decimation in rgbd_sync (2 halves the resolution)"),
        DeclareLaunchArgument("image_transport", default_value="raw", description="raw | compressed (rgb_topic is then the base topic)"),
        DeclareLaunchArgument("depth_transport", default_value="raw", description="raw | compressedDepth"),
        DeclareLaunchArgument("odom_max_hz", default_value="15.0", description="Odometry processing rate limit"),
        DeclareLaunchArgument("low_state_topic", default_value="/low_state"),
        DeclareLaunchArgument("robot_imu_topic", default_value="/imu/data"),
        DeclareLaunchArgument("imu_source", default_value="auto", description="auto | robot (/imu/data) | low_state"),
        DeclareLaunchArgument("urdf_path", default_value="", description="T2 URDF (default: the project's T2_31dof)"),
        OpaqueFunction(function=_nodes),
    ])
