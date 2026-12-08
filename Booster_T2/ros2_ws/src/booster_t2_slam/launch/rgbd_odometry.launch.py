#!/usr/bin/env python3

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    use_sim_time = LaunchConfiguration("use_sim_time")

    return LaunchDescription([
        DeclareLaunchArgument(
            "use_sim_time",
            default_value="false",
            description="Use simulated ROS time",
        ),

        Node(
            package="rtabmap_odom",
            executable="rgbd_odometry",
            name="rgbd_odometry",
            output="screen",

            parameters=[{
                "use_sim_time": use_sim_time,

                # Robot pose frame.
                "frame_id": "camera_link",

                # Separate visual-odometry coordinate frame.
                "odom_frame_id": "odom",

                # Publish visual odometry TF.
                "publish_tf": True,

                # Dataset publisher must provide identical stamps.
                "approx_sync": False,
                "qos": 2,
                "qos_camera_info": 2,

                # Input subscriber queues.
                "topic_queue_size": 10,
                "sync_queue_size": 10,
            }],

            remappings=[
                (
                    "rgb/image",
                    "/boostercamera/head/rgb",
                ),
                (
                    "depth/image",
                    "/boostercamera/head/depth",
                ),
                (
                    "rgb/camera_info",
                    "/boostercamera/head/rgb/camera_info",
                ),
                (
                    "odom",
                    "/odom",
                ),
            ],
        ),
    ])
