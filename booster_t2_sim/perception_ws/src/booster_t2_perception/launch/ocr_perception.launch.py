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

    # 01. Locate the installed package.

    package_share = Path(
        get_package_share_directory(
            "booster_t2_perception"
        )
    )

    # 02. Locate the default configuration files.

    camera_config_path = (
        package_share
        / "config"
        / "camera.yaml"
    )

    ocr_config_path = (
        package_share
        / "config"
        / "ocr.yaml"
    )

    # 03. Locate the default test photograph.

    default_image = (
        Path.home()
        / "booster_t2_sim"
        / "perception_ws"
        / "fixtures"
        / "images"
        / "ocr"
        / "ocr_02_bilingual.jpg"
    )

    # 04. Declare launch arguments.

    camera_mode_arg = DeclareLaunchArgument(
        "camera_mode",
        default_value="image",
        description="Camera input mode",
    )

    camera_source_arg = DeclareLaunchArgument(
        "camera_source",
        default_value=str(default_image),
        description="Camera image, directory or video",
    )

    camera_config_arg = DeclareLaunchArgument(
        "camera_config",
        default_value=str(camera_config_path),
        description="Camera YAML configuration",
    )

    ocr_config_arg = DeclareLaunchArgument(
        "ocr_config",
        default_value=str(ocr_config_path),
        description="OCR YAML configuration",
    )

    use_fake_camera_arg = DeclareLaunchArgument(
        "use_fake_camera",
        default_value="true",
        description="Enable simulated camera input",
    )

    # 05. Configure the extended camera node.

    camera_node = Node(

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

    # 06. Configure the production OCR node.

    ocr_node = Node(

        package="booster_t2_perception",

        executable="ocr_node",

        name="ocr_node",

        output="screen",

        parameters=[
            LaunchConfiguration("ocr_config"),
        ],
    )

    # 07. Return the complete launch system.

    return LaunchDescription([

        camera_mode_arg,
        camera_source_arg,
        camera_config_arg,
        ocr_config_arg,
        use_fake_camera_arg,

        camera_node,
        ocr_node,
    ])
