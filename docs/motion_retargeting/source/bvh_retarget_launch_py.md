# bvh_retarget.launch.py source atlas

[Open original](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/launch/bvh_retarget.launch.py)

## Source lines and scope

| Line | Source | Syntax and meaning | Enclosing scope |
| ---: | --- | --- | --- |
| 1 | """Launch the Booster T2 BVH retargeting preview.""" | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 2 |  | Separator | module |
| 3 | from launch import LaunchDescription | Loads dependency and binds names | module |
| 4 | from launch.actions import DeclareLaunchArgument | Loads dependency and binds names | module |
| 5 | from launch.substitutions import LaunchConfiguration | Loads dependency and binds names | module |
| 6 | from launch_ros.actions import Node | Loads dependency and binds names | module |
| 7 | from launch_ros.parameter_descriptions import ParameterValue | Loads dependency and binds names | module |
| 8 |  | Separator | module |
| 9 |  | Separator | module |
| 10 | def generate_launch_description(): | Defines generate_launch_description(). Declare an input BVH, a T2 model, and playback options. | generate_launch_description |
| 11 |     """Declare an input BVH, a T2 model, and playback options.""" | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 12 |     return LaunchDescription([ | Returns LaunchDescription([DeclareLaunchArgument('bvh_path', default_value='', description='Path to one CMU BVH clip'), DeclareLaunchArgument('dataset_dir', default_value='', des | generate_launch_description |
| 13 |         DeclareLaunchArgument( | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 14 |             'bvh_path', default_value='', description='Path to one CMU BVH clip', | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 15 |         ), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 16 |         DeclareLaunchArgument( | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 17 |             'dataset_dir', default_value='', | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 18 |             description='Local CMU dataset for the action browser', | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 19 |         ), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 20 |         DeclareLaunchArgument('library_path', default_value='', description='Batch-generated preview NPZ'), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 21 |         DeclareLaunchArgument('model_path', description='Path to the T2 MuJoCo XML'), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 22 |         DeclareLaunchArgument('mode', default_value='upper', choices=['upper', 'lower', 'whole']), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 23 |         DeclareLaunchArgument('python_executable', default_value='', | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 24 |                               description='Optional Python interpreter with MuJoCo installed'), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 25 |         DeclareLaunchArgument('viewer', default_value='false'), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 26 |         DeclareLaunchArgument('loop', default_value='false'), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 27 |         DeclareLaunchArgument('speed', default_value='1.0'), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 28 |         Node( | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 29 |             package='booster_t2_retarget', | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 30 |             executable='bvh_retarget_node', | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 31 |             prefix=LaunchConfiguration('python_executable'), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 32 |             parameters=[{ | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 33 |                 name: ParameterValue(LaunchConfiguration(name), value_type=value_type) | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 34 |                 for name, value_type in { | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 35 |                     'bvh_path': str, 'dataset_dir': str, 'library_path': str, 'model_path': str, 'mode': str, | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 36 |                     'viewer': bool, 'loop': bool, 'speed': float, | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 37 |                 }.items() | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 38 |             }], | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 39 |             output='screen', | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 40 |         ), | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
| 41 |     ]) | Continuing expression, declaration or block. Inspect adjoining lines. | generate_launch_description |
