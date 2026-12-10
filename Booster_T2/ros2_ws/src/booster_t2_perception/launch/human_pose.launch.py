"""Preview MediaPipe's 33 pose landmarks on demo video or a ROS camera topic."""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, Shutdown
from launch.conditions import IfCondition
from launch.substitutions import (
    EnvironmentVariable, EqualsSubstitution, LaunchConfiguration, NotSubstitution,
    PathJoinSubstitution,
)
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    """Start pose inference, with an optional file publisher and image viewer."""
    data = PathJoinSubstitution([EnvironmentVariable('HOME'), '.local', 'share', 'booster_t2'])
    video = LaunchConfiguration('video_path')
    camera = ParameterValue(LaunchConfiguration('camera_topic'), value_type=str)
    overlay = LaunchConfiguration('overlay_topic')
    python = LaunchConfiguration('python_executable')
    return LaunchDescription([
        DeclareLaunchArgument(
            'python_executable',
            default_value=PathJoinSubstitution([data, 'pose_venv', 'bin', 'python']),
        ),
        DeclareLaunchArgument(
            'model_path',
            default_value=PathJoinSubstitution([data, 'models', 'pose_landmarker_lite.task']),
        ),
        DeclareLaunchArgument(
            'video_path',
            default_value=PathJoinSubstitution([data, 'pose_demo', 'squat.mp4']),
            description='Loop this video with the fake camera. Set empty for a live camera.',
        ),
        DeclareLaunchArgument('camera_topic', default_value='/pose_demo/video'),
        DeclareLaunchArgument(
            'overlay_topic', default_value='/humanoid/perception/human_pose/overlay',
        ),
        DeclareLaunchArgument('viewer', default_value='true'),
        DeclareLaunchArgument('num_poses', default_value='1'),
        Node(
            package='booster_t2_perception',
            executable='extended_camera_node',
            name='pose_demo_camera',
            prefix=python,
            condition=IfCondition(NotSubstitution(EqualsSubstitution(video, ''))),
            parameters=[{
                'mode': 'video',
                'source': ParameterValue(video, value_type=str),
                'image_topic': camera,
                'width': 640,
                'height': 480,
                'fps': 25.0,
            }],
            on_exit=[Shutdown(reason='Pose demo camera closed')],
            output='screen',
        ),
        Node(
            package='booster_t2_perception',
            executable='human_pose_node',
            prefix=python,
            parameters=[{
                'camera_topic': camera,
                'overlay_topic': ParameterValue(overlay, value_type=str),
                'model_path': ParameterValue(LaunchConfiguration('model_path'), value_type=str),
                'num_poses': ParameterValue(LaunchConfiguration('num_poses'), value_type=int),
            }],
            on_exit=[Shutdown(reason='Pose estimator closed')],
            output='screen',
        ),
        Node(
            package='rqt_image_view',
            executable='rqt_image_view',
            arguments=[overlay],
            condition=IfCondition(LaunchConfiguration('viewer')),
            on_exit=[Shutdown(reason='Pose viewer closed')],
            output='screen',
        ),
    ])
