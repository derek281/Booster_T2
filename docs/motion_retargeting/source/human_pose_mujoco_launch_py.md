# human_pose_mujoco.launch.py source atlas

[Open original](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/launch/human_pose_mujoco.launch.py)

## Source lines and scope

| Line | Source | Syntax and meaning | Enclosing scope |
| ---: | --- | --- | --- |
| 1 | """Show pose estimation and live T2 retargeting in one dual-view window.""" | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 2 |  | Separator | module |
| 3 | from launch import LaunchDescription | Loads dependency and binds names | module |
| 4 | from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, Shutdown | Loads dependency and binds names | module |
| 5 | from launch.launch_description_sources import PythonLaunchDescriptionSource | Loads dependency and binds names | module |
| 6 | from launch.substitutions import EnvironmentVariable, LaunchConfiguration, PathJoinSubstitution | Loads dependency and binds names | module |
| 7 | from launch_ros.actions import Node | Loads dependency and binds names | module |
| 8 | from launch_ros.parameter_descriptions import ParameterValue | Loads dependency and binds names | module |
| 9 | from launch_ros.substitutions import FindPackageShare | Loads dependency and binds names | module |
| 10 |  | Separator | module |
| 11 |  | Separator | module |
| 12 | def generate_launch_description(): | Defines generate_launch_description(). Reuse the pose camera and estimator and display their results in MuJoCo. | generate_launch_description |
| 13 |     """Reuse the pose camera and estimator and display their results in MuJoCo.""" | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 14 |     home = EnvironmentVariable('HOME') | Assigns from EnvironmentVariable('HOME') | generate_launch_description |
| 15 |     local_data = PathJoinSubstitution([home, '.local', 'share', 'booster_t2']) | Assigns from PathJoinSubstitution([home, '.local', 'share', 'booster_t2']) | generate_launch_description |
| 16 |     pose_launch = PathJoinSubstitution([ | Assigns from PathJoinSubstitution([FindPackageShare('booster_t2_perception'), 'launch', 'human_pose.launch.py']) | generate_launch_description |
| 17 |         FindPackageShare('booster_t2_perception'), 'launch', 'human_pose.launch.py', | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 18 |     ]) | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 19 |     overlay_topic = LaunchConfiguration('overlay_topic') | Assigns from LaunchConfiguration('overlay_topic') | generate_launch_description |
| 20 |  | Separator | generate_launch_description |
| 21 |     return LaunchDescription([ | Returns LaunchDescription([DeclareLaunchArgument('video_path', default_value=PathJoinSubstitution([local_data, 'pose_demo', 'squat.mp4']), description='Demo video to loop, or an  | generate_launch_description |
| 22 |         DeclareLaunchArgument( | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 23 |             'video_path', | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 24 |             default_value=PathJoinSubstitution([local_data, 'pose_demo', 'squat.mp4']), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 25 |             description='Demo video to loop, or an empty value for a ROS camera.', | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 26 |         ), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 27 |         DeclareLaunchArgument('camera_topic', default_value='/pose_demo/video'), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 28 |         DeclareLaunchArgument( | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 29 |             'overlay_topic', default_value='/humanoid/perception/human_pose/overlay', | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 30 |         ), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 31 |         DeclareLaunchArgument( | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 32 |             'pose_model_path', | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 33 |             default_value=PathJoinSubstitution([ | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 34 |                 local_data, 'models', 'pose_landmarker_lite.task', | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 35 |             ]), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 36 |         ), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 37 |         DeclareLaunchArgument( | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 38 |             'mujoco_model_path', | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 39 |             default_value=PathJoinSubstitution([ | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 40 |                 home, 'booster_t2_merged', 'Booster_T2', 'assets', 'booster_assets', | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 41 |                 'robots', 'T2', 'T2_31dof', 'T2_31dof.xml', | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 42 |             ]), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 43 |         ), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 44 |         DeclareLaunchArgument( | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 45 |             'simulation_python', | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 46 |             default_value=PathJoinSubstitution([home, 'booster_t2_venv', 'bin', 'python']), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 47 |         ), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 48 |         IncludeLaunchDescription( | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 49 |             PythonLaunchDescriptionSource(pose_launch), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 50 |             launch_arguments={ | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 51 |                 'video_path': LaunchConfiguration('video_path'), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 52 |                 'camera_topic': LaunchConfiguration('camera_topic'), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 53 |                 'overlay_topic': overlay_topic, | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 54 |                 'model_path': LaunchConfiguration('pose_model_path'), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 55 |                 'viewer': 'false', | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 56 |             }.items(), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 57 |         ), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 58 |         Node( | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 59 |             package='booster_t2_retarget', | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 60 |             executable='live_pose_viewer', | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 61 |             prefix=LaunchConfiguration('simulation_python'), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 62 |             parameters=[{ | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 63 |                 'model_path': ParameterValue( | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 64 |                     LaunchConfiguration('mujoco_model_path'), value_type=str, | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 65 |                 ), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 66 |                 'overlay_topic': ParameterValue(overlay_topic, value_type=str), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 67 |             }], | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 68 |             on_exit=[Shutdown(reason='Dual pose viewer closed')], | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 69 |             output='screen', | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 70 |         ), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 71 |     ]) | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
