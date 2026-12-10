"""Loop a local video through the fake camera and open face recognition playback."""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, Shutdown
from launch.substitutions import EnvironmentVariable, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    """Start the video publisher and the face recognition listener together."""
    data_dir = PathJoinSubstitution([
        EnvironmentVariable('HOME'), '.local', 'share', 'booster_t2',
    ])
    demo_dir = PathJoinSubstitution([data_dir, 'face_video_demo'])
    camera_topic = ParameterValue(LaunchConfiguration('camera_topic'), value_type=str)
    python = LaunchConfiguration('python_executable')

    return LaunchDescription([
        DeclareLaunchArgument(
            'video_path',
            default_value=PathJoinSubstitution([demo_dir, 'face-playback-5s.mp4']),
        ),
        DeclareLaunchArgument(
            'gallery_dir',
            default_value=PathJoinSubstitution([demo_dir, 'gallery']),
        ),
        DeclareLaunchArgument(
            'models_dir',
            default_value=PathJoinSubstitution([data_dir, 'models']),
        ),
        DeclareLaunchArgument('expression_model', default_value=''),
        DeclareLaunchArgument('python_executable', default_value=''),
        DeclareLaunchArgument('camera_topic', default_value='/face_demo/video'),
        Node(
            package='booster_t2_perception',
            executable='extended_camera_node',
            name='face_demo_camera',
            prefix=python,
            parameters=[{
                'mode': 'video',
                'source': ParameterValue(LaunchConfiguration('video_path'), value_type=str),
                'image_topic': camera_topic,
                'width': 360,
                'height': 640,
                'fps': 25.0,
            }],
            on_exit=[Shutdown(reason='Face demo camera closed')],
            output='screen',
        ),
        Node(
            package='booster_t2_perception',
            executable='face_recognition_node',
            name='face_demo_recognition',
            prefix=python,
            parameters=[{
                'camera_topic': camera_topic,
                'models_dir': ParameterValue(LaunchConfiguration('models_dir'), value_type=str),
                'gallery_dir': ParameterValue(LaunchConfiguration('gallery_dir'), value_type=str),
                'expression_model': ParameterValue(
                    LaunchConfiguration('expression_model'), value_type=str,
                ),
                'playback': True,
            }],
            on_exit=[Shutdown(reason='Face demo playback closed')],
            output='screen',
        ),
    ])
