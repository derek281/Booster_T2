"""Launch the YOLO perception pipeline."""

from pathlib import Path

from ament_index_python.packages import (
    get_package_share_directory,
)
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import EnvironmentVariable, LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue

from booster_t2_perception.paths import fixture_image, yolo_model


def generate_launch_description():

    share = Path(
        get_package_share_directory(
            "booster_t2_perception"
        )
    )

    default_source = fixture_image("yolo/yolo_02_bus.jpg")
    default_model = yolo_model()

    arguments = [
        DeclareLaunchArgument(
            "use_fake_camera",
            default_value="true",
        ),
        DeclareLaunchArgument(
            "camera_mode",
            default_value="image",
        ),
        DeclareLaunchArgument(
            "camera_source",
            default_value=str(default_source),
        ),
        DeclareLaunchArgument(
            "camera_config",
            default_value=str(
                share / "config/camera.yaml"
            ),
        ),
        DeclareLaunchArgument(
            "yolo_config",
            default_value=str(
                share / "config/yolo.yaml"
            ),
        ),
        DeclareLaunchArgument(
            "model_path",
            default_value=str(default_model),
        ),
        DeclareLaunchArgument(
            "python_executable",
            default_value=EnvironmentVariable("BOOSTER_T2_YOLO_PYTHON", default_value=""),
        ),
        DeclareLaunchArgument(
            "device",
            default_value=EnvironmentVariable("BOOSTER_T2_YOLO_DEVICE", default_value="cuda:0"),
        ),
    ]

    camera = Node(
        package="booster_t2_perception",
        executable="extended_camera_node",
        name="fake_camera_node",
        output="screen",
        condition=IfCondition(
            LaunchConfiguration("use_fake_camera")
        ),
        parameters=[
            LaunchConfiguration("camera_config"),
            {
                "mode": ParameterValue(
                    LaunchConfiguration("camera_mode"),
                    value_type=str,
                ),
                "source": ParameterValue(
                    LaunchConfiguration("camera_source"),
                    value_type=str,
                ),
            },
        ],
    )

    yolo = Node(
        package="booster_t2_perception",
        executable="yolo_node",
        prefix=LaunchConfiguration("python_executable"),
        name="yolo_node",
        output="screen",
        parameters=[
            LaunchConfiguration("yolo_config"),
            {
                "model_path": ParameterValue(
                    LaunchConfiguration("model_path"),
                    value_type=str,
                ),
                "device": ParameterValue(
                    LaunchConfiguration("device"),
                    value_type=str,
                ),
            },
        ],
    )

    return LaunchDescription(
        arguments + [camera, yolo]
    )
