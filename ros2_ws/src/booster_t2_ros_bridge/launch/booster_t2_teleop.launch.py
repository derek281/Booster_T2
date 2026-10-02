from launch import LaunchDescription

from launch_ros.actions import Node


def generate_launch_description():

    return LaunchDescription(
        [
            Node(
                package="booster_t2_ros_bridge",
                executable="booster_t2_teleop_node",
                name="booster_t2_teleop",
                output="screen",
                parameters=[
                    {
                        "watchdog_ms": 500,
                    }
                ],
            )
        ]
    )
