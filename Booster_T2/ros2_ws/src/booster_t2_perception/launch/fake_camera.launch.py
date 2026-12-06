from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory

import os


def generate_launch_description():
    package_share = get_package_share_directory("booster_t2_perception")

    config_file = os.path.join(
        package_share,
        "config",
        "fake_camera.yaml",
    )

    fake_camera_node = Node(
        package="booster_t2_perception",
        executable="image_sequence_camera_node",
        name="fake_camera_node",
        output="screen",
        parameters=[config_file],
    )

    return LaunchDescription([
        fake_camera_node,
    ])
