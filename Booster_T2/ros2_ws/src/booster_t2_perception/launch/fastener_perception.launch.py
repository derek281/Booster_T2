"""Launch RGB-D fastener recognition and measurement."""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    """Configure model paths and aligned camera inputs."""
    parameters = {
        'model_path': '',
        'prompt_embeddings': PathJoinSubstitution([
            FindPackageShare('booster_t2_perception'), 'models', 'fastener_yoloe11s_prompts.npy',
        ]),
        'image_topic': '/boostercamera/head/rgb',
        'depth_topic': '/boostercamera/head/depth',
        'camera_info_topic': '/boostercamera/head/rgb/camera_info',
        'device': 'cpu',
    }
    numeric_parameters = {
        'confidence': ('0.20', float),
        'image_size': ('768', int),
        'clearance_px': ('4', int),
        'depth_tolerance_m': ('0.010', float),
    }
    return LaunchDescription([
        *(DeclareLaunchArgument(name, default_value=value) for name, value in parameters.items()),
        *(DeclareLaunchArgument(name, default_value=value)
          for name, (value, _) in numeric_parameters.items()),
        DeclareLaunchArgument(
            'python_executable', default_value='', description='Python with Ultralytics installed',
        ),
        Node(
            package='booster_t2_perception',
            executable='fastener_perception_node',
            prefix=LaunchConfiguration('python_executable'),
            parameters=[{
                name: ParameterValue(LaunchConfiguration(name), value_type=value_type)
                for name, value_type in (
                    {name: str for name in parameters}
                    | {name: spec[1] for name, spec in numeric_parameters.items()}
                ).items()
            }],
            output='screen',
        ),
    ])
