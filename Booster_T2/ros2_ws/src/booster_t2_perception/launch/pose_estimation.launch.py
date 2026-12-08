"""Run pose estimation with a camera topic or an offline sample image."""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue

from booster_t2_perception.paths import fixture_image, package_share


def generate_launch_description():
    share = package_share()
    image_topic = ParameterValue(LaunchConfiguration("image_topic"), value_type=str)
    return LaunchDescription([
        DeclareLaunchArgument("use_fake_camera", default_value="true"),
        DeclareLaunchArgument("camera_source", default_value=str(fixture_image("yolo/yolo_02_bus.jpg"))),
        DeclareLaunchArgument("image_topic", default_value="/camera/image_raw"),
        DeclareLaunchArgument("device", default_value="cpu"),
        DeclareLaunchArgument("model_path", default_value=str(share / "models/yolov8n-pose.pt")),
        Node(
            package="booster_t2_perception",
            executable="fake_camera_node",
            name="fake_camera_node",
            output="screen",
            condition=IfCondition(LaunchConfiguration("use_fake_camera")),
            parameters=[str(share / "config/camera.yaml"), {
                "mode": "image",
                "source": ParameterValue(LaunchConfiguration("camera_source"), value_type=str),
                "image_topic": image_topic,
            }],
        ),
        Node(
            package="booster_t2_perception",
            executable="pose_estimation_node",
            output="screen",
            parameters=[str(share / "config/pose.yaml"), {
                "image_topic": image_topic,
                "device": ParameterValue(LaunchConfiguration("device"), value_type=str),
                "model_path": ParameterValue(LaunchConfiguration("model_path"), value_type=str),
            }],
        ),
    ])
