"""Launch the Booster T2 BVH retargeting preview."""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    """Declare an input BVH, a T2 model, and playback options."""
    return LaunchDescription([
        DeclareLaunchArgument(
            'bvh_path', default_value='', description='Path to one CMU BVH clip',
        ),
        DeclareLaunchArgument(
            'dataset_dir', default_value='',
            description='Local CMU dataset for the action browser',
        ),
        DeclareLaunchArgument('library_path', default_value='', description='Batch-generated preview NPZ'),
        DeclareLaunchArgument('model_path', description='Path to the T2 MuJoCo XML'),
        DeclareLaunchArgument('mode', default_value='upper', choices=['upper', 'lower', 'whole']),
        DeclareLaunchArgument('python_executable', default_value='',
                              description='Optional Python interpreter with MuJoCo installed'),
        DeclareLaunchArgument('viewer', default_value='false'),
        DeclareLaunchArgument('loop', default_value='false'),
        DeclareLaunchArgument('speed', default_value='1.0'),
        Node(
            package='booster_t2_retarget',
            executable='bvh_retarget_node',
            prefix=LaunchConfiguration('python_executable'),
            parameters=[{
                name: ParameterValue(LaunchConfiguration(name), value_type=value_type)
                for name, value_type in {
                    'bvh_path': str, 'dataset_dir': str, 'library_path': str, 'model_path': str, 'mode': str,
                    'viewer': bool, 'loop': bool, 'speed': float,
                }.items()
            }],
            output='screen',
        ),
    ])
