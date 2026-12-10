"""Launch face recognition on a ROS image topic with a local photo gallery."""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    """Declare input paths and launch the recognition node."""
    return LaunchDescription([
        DeclareLaunchArgument(
            'models_dir', description='Directory with the YuNet and SFace ONNX files',
        ),
        DeclareLaunchArgument(
            'gallery_dir', description='Directory with one photo folder per identity',
        ),
        DeclareLaunchArgument('camera_topic', default_value='/camera/color/image_raw'),
        DeclareLaunchArgument('playback', default_value='false',
                              description='Open the interactive camera and enrollment window'),
        DeclareLaunchArgument(
            'expression_model', default_value='',
            description='Path to the OpenCV Zoo MobileFaceNet expression ONNX model',
        ),
        DeclareLaunchArgument('python_executable', default_value='',
                              description='Optional Python interpreter for OpenCV'),
        Node(
            package='booster_t2_perception',
            executable='face_recognition_node',
            prefix=LaunchConfiguration('python_executable'),
            parameters=[{
                'camera_topic': ParameterValue(
                    LaunchConfiguration('camera_topic'), value_type=str,
                ),
                'models_dir': ParameterValue(LaunchConfiguration('models_dir'), value_type=str),
                'gallery_dir': ParameterValue(LaunchConfiguration('gallery_dir'), value_type=str),
                'playback': ParameterValue(LaunchConfiguration('playback'), value_type=bool),
                'expression_model': ParameterValue(
                    LaunchConfiguration('expression_model'), value_type=str,
                ),
            }],
            output='screen',
        ),
    ])
