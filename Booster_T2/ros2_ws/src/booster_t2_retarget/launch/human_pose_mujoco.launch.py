"""Show pose estimation and live T2 retargeting in one dual-view window."""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, Shutdown
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import EnvironmentVariable, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    """Reuse the pose camera and estimator and display their results in MuJoCo."""
    home = EnvironmentVariable('HOME')
    local_data = PathJoinSubstitution([home, '.local', 'share', 'booster_t2'])
    pose_launch = PathJoinSubstitution([
        FindPackageShare('booster_t2_perception'), 'launch', 'human_pose.launch.py',
    ])
    overlay_topic = LaunchConfiguration('overlay_topic')

    return LaunchDescription([
        DeclareLaunchArgument(
            'video_path',
            default_value=PathJoinSubstitution([local_data, 'pose_demo', 'squat.mp4']),
            description='Demo video to loop, or an empty value for a ROS camera.',
        ),
        DeclareLaunchArgument('camera_topic', default_value='/pose_demo/video'),
        DeclareLaunchArgument(
            'overlay_topic', default_value='/humanoid/perception/human_pose/overlay',
        ),
        DeclareLaunchArgument(
            'pose_model_path',
            default_value=PathJoinSubstitution([
                local_data, 'models', 'pose_landmarker_lite.task',
            ]),
        ),
        DeclareLaunchArgument(
            'mujoco_model_path',
            default_value=PathJoinSubstitution([
                home, 'booster_t2_merged', 'Booster_T2', 'assets', 'booster_assets',
                'robots', 'T2', 'T2_31dof', 'T2_31dof.xml',
            ]),
        ),
        DeclareLaunchArgument(
            'simulation_python',
            default_value=PathJoinSubstitution([home, 'booster_t2_venv', 'bin', 'python']),
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(pose_launch),
            launch_arguments={
                'video_path': LaunchConfiguration('video_path'),
                'camera_topic': LaunchConfiguration('camera_topic'),
                'overlay_topic': overlay_topic,
                'model_path': LaunchConfiguration('pose_model_path'),
                'viewer': 'false',
            }.items(),
        ),
        Node(
            package='booster_t2_retarget',
            executable='live_pose_viewer',
            prefix=LaunchConfiguration('simulation_python'),
            parameters=[{
                'model_path': ParameterValue(
                    LaunchConfiguration('mujoco_model_path'), value_type=str,
                ),
                'overlay_topic': ParameterValue(overlay_topic, value_type=str),
            }],
            on_exit=[Shutdown(reason='Dual pose viewer closed')],
            output='screen',
        ),
    ])
