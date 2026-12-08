#!/usr/bin/env python3

"""Static camera coordinate transformation."""

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    return LaunchDescription([

        Node(
            package="tf2_ros",
            executable="static_transform_publisher",
            name="camera_optical_tf",
            output="screen",

            arguments=[
                "--x", "0.0",
                "--y", "0.0",
                "--z", "0.0",

                "--roll", "-1.5707963267948966",
                "--pitch", "0.0",
                "--yaw", "-1.5707963267948966",

                "--frame-id", "camera_link",

                "--child-frame-id",
                "camera_optical_frame",
            ],
        ),

    ])
