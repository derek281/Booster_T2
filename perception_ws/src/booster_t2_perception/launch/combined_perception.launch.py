"""Launch independent OCR and YOLO nodes with one camera."""

from pathlib import Path

from ament_index_python.packages import (
    get_package_share_directory,
)
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():

    share = Path(
        get_package_share_directory(
            "booster_t2_perception"
        )
    )

    project = Path.home() / "booster_t2_sim"

    default_source = (
        project
        / "perception_ws/fixtures/images/ocr"
        / "ocr_02_bilingual.jpg"
    )

    default_model = (
        project
        / "02_offline/models/yolo/yolo11n.pt"
    )

    arguments = [
        DeclareLaunchArgument(
            "use_fake_camera",
            default_value="true",
        ),
        DeclareLaunchArgument(
            "enable_ocr",
            default_value="true",
        ),
        DeclareLaunchArgument(
            "enable_yolo",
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
            "ocr_config",
            default_value=str(
                share / "config/ocr.yaml"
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
            "device",
            default_value="cuda:0",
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

    ocr = Node(
        package="booster_t2_perception",
        executable="ocr_node",
        name="ocr_node",
        output="screen",
        condition=IfCondition(
            LaunchConfiguration("enable_ocr")
        ),
        parameters=[
            LaunchConfiguration("ocr_config"),
        ],
    )

    yolo = Node(
        package="booster_t2_perception",
        executable="yolo_node",
        name="yolo_node",
        output="screen",
        condition=IfCondition(
            LaunchConfiguration("enable_yolo")
        ),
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
        arguments + [camera, ocr, yolo]
    )
