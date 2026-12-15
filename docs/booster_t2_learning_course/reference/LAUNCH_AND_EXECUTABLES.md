# Launch, executable and build declaration index

The table records static source evidence in the current working tree. Multiline arguments, compiled target names, and deferred substitutions need interpretation in the linked source. Console entries describe declared wrappers; they do not prove the current overlay has been rebuilt.

## booster_interface

[package.xml](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/package.xml)

| Build file | Line | Declaration |

|---|---:|---|

| [CMakeLists.txt](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/CMakeLists.txt) | 14 | `rosidl_generate_interfaces(${PROJECT_NAME}` |

## booster_msgs

[package.xml](../../../Booster_T2/ros2_ws/src/booster_sdk_msgs/package.xml)

| Build file | Line | Declaration |

|---|---:|---|

| [CMakeLists.txt](../../../Booster_T2/ros2_ws/src/booster_sdk_msgs/CMakeLists.txt) | 15 | `rosidl_generate_interfaces(${PROJECT_NAME}` |

## booster_t2_bringup

[package.xml](../../../Booster_T2/ros2_ws/src/booster_t2_bringup/package.xml)

| Build file | Line | Declaration |

|---|---:|---|

| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_bringup/setup.py) | 15 | `entry_points={"console_scripts": []},` |

## booster_t2_native_adapter

[package.xml](../../../Booster_T2/ros2_ws/src/booster_t2_native_adapter/package.xml)

| Build file | Line | Declaration |

|---|---:|---|

| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_native_adapter/setup.py) | 15 | `entry_points={"console_scripts": ['input_monitor = booster_t2_native_adapter.input_monitor:main']},` |

## booster_t2_perception

[package.xml](../../../Booster_T2/ros2_ws/src/booster_t2_perception/package.xml)

| Build file | Line | Declaration |

|---|---:|---|

| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/setup.py) | 69 | `'console_scripts': [` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/setup.py) | 70 | `'yolo_node = booster_t2_perception.yolo_node:main',` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/setup.py) | 71 | `'fake_camera_node = booster_t2_perception.fake_camera_node:main',` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/setup.py) | 72 | `'extended_camera_node = booster_t2_perception.extended_camera_node:main',` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/setup.py) | 73 | `'opencv_perception_node = booster_t2_perception.opencv_perception_node:main',` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/setup.py) | 74 | `'ocr_node = booster_t2_perception.ocr_node:main',` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/setup.py) | 75 | `'image_sequence_camera_node = booster_t2_perception.image_sequence_camera_node:main',` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/setup.py) | 76 | `'image_debug_node = booster_t2_perception.image_debug_node:main',` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/setup.py) | 77 | `'face_detector_node = booster_t2_perception.face_detector_node:main',` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/setup.py) | 78 | `'face_recognition_node = booster_t2_perception.face_recognition_node:main',` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/setup.py) | 79 | `'human_pose_node = booster_t2_perception.human_pose_node:main',` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/setup.py) | 80 | `'fastener_perception_node = booster_t2_perception.fastener_perception_node:main',` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/setup.py) | 81 | `'object_detection_node = booster_t2_perception.object_detection_node:main',` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/setup.py) | 82 | `'yolo_segmentation_node = booster_t2_perception.yolo_segmentation_node:main',` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/setup.py) | 83 | `'perception_fusion_node = booster_t2_perception.perception_fusion_node:main',` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/setup.py) | 84 | `'perception_runtime_manager_node = booster_t2_perception.perception_runtime_manager_node:main',` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/setup.py) | 85 | `'debug_image_saver_node = booster_t2_perception.debug_image_saver_node:main',` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/setup.py) | 86 | `'objects_json_saver_node = booster_t2_perception.objects_json_saver_node:main',` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/setup.py) | 87 | `'save_segmentation_image_once = booster_t2_perception.save_segmentation_image_once:main',` |

## booster_t2_retarget

[package.xml](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/package.xml)

| Build file | Line | Declaration |

|---|---:|---|

| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/setup.py) | 18 | `'console_scripts': [` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/setup.py) | 19 | `'bvh_retarget_node = booster_t2_retarget.bvh_retarget_node:main',` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/setup.py) | 20 | `'bvh_batch = booster_t2_retarget.batch:main',` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/setup.py) | 21 | `'live_pose_viewer = booster_t2_retarget.live_pose_viewer:main',` |

## booster_t2_ros_bridge

[package.xml](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/package.xml)

| Build file | Line | Declaration |

|---|---:|---|

| [CMakeLists.txt](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/CMakeLists.txt) | 81 | `add_executable(` |
| [CMakeLists.txt](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/CMakeLists.txt) | 146 | `add_executable(` |
| [CMakeLists.txt](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/CMakeLists.txt) | 180 | `add_executable(` |
| [CMakeLists.txt](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/CMakeLists.txt) | 217 | `add_executable(booster_t2_actions_node src/booster_t2_actions_node.cpp)` |
| [CMakeLists.txt](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/CMakeLists.txt) | 221 | `install(TARGETS booster_t2_actions_node DESTINATION lib/${PROJECT_NAME})` |
| [CMakeLists.txt](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/CMakeLists.txt) | 223 | `add_executable(test_action_payloads test/test_action_payloads.cpp)` |
| [CMakeLists.txt](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/CMakeLists.txt) | 227 | `add_executable(test_battery_relay test/test_battery_relay.cpp)` |

## booster_t2_sim2real

[package.xml](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/package.xml)

| Build file | Line | Declaration |

|---|---:|---|

| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/setup.py) | 15 | `entry_points={"console_scripts": ['capture = booster_t2_sim2real.capture:main', 'stationary_scan = booster_t2_sim2real.stationary_scan:main']},` |

## booster_t2_slam

[package.xml](../../../Booster_T2/ros2_ws/src/booster_t2_slam/package.xml)

| Build file | Line | Declaration |

|---|---:|---|

| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/setup.py) | 33 | `"console_scripts": [` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/setup.py) | 34 | `"physical_frontier = booster_t2_slam.physical_frontier:main",` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/setup.py) | 35 | `"autonomy_permit = booster_t2_slam.autonomy_permit:main",` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/setup.py) | 36 | `"sim_cart_pose = booster_t2_slam.sim_cart_pose:main",` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/setup.py) | 37 | `"cart_keyboard = booster_t2_slam.cart_keyboard:main",` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/setup.py) | 38 | `"validate_slam = booster_t2_slam.validate_slam:main",` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/setup.py) | 39 | `"benchmark_slam = booster_t2_slam.benchmark_slam:main",` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/setup.py) | 40 | `"gazebo_camera_route = booster_t2_slam.gazebo_camera_route:main",` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/setup.py) | 41 | `"gazebo_corridor_mission = booster_t2_slam.gazebo_corridor_mission:main",` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/setup.py) | 42 | `"gazebo_corridor_odometry = booster_t2_slam.gazebo_corridor_odometry:main",` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/setup.py) | 43 | `"gazebo_path_follower = booster_t2_slam.gazebo_path_follower:main",` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/setup.py) | 44 | `"corridor_apriltags = booster_t2_slam.corridor_apriltags:main",` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/setup.py) | 45 | `"rgbd_navigation_goal = booster_t2_slam.rgbd_navigation_goal:main",` |
| [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/setup.py) | 46 | `"rgbd_playback_node = booster_t2_slam.rgbd_playback_node:main",` |

## t2_rtabmap.launch.py

[Booster_T2/dashboard/backend/mapping/t2_rtabmap.launch.py](../../../Booster_T2/dashboard/backend/mapping/t2_rtabmap.launch.py)

| Line | Source evidence |

|---:|---|

| 27 | `from launch.actions import DeclareLaunchArgument, ExecuteProcess, OpaqueFunction` |
| 28 | `from launch.substitutions import LaunchConfiguration` |
| 74 | `return LaunchConfiguration(name).perform(context).strip().lower() in ("1", "true", "yes")` |
| 78 | `arg = lambda name: LaunchConfiguration(name).perform(context)  # noqa: E731` |
| 82 | `t2_node = ExecuteProcess(` |
| 93 | `package="rtabmap_sync", executable="rgbd_sync", name="rgbd_sync", namespace=NAMESPACE, output="screen", ros_arguments=QUIET,` |
| 97 | `remappings=[("rgb/image", arg("rgb_topic")), ("depth/image", arg("depth_topic")), ("rgb/camera_info", arg("camera_info_topic"))],` |
| 100 | `package="rtabmap_odom", executable="rgbd_odometry", name="rgbd_odometry", namespace=NAMESPACE, output="screen", ros_arguments=QUIET,` |
| 103 | `remappings=[("imu", imu)],` |
| 106 | `package="rtabmap_slam", executable="rtabmap", name="rtabmap", namespace=NAMESPACE, output="screen", ros_arguments=QUIET,` |
| 110 | `remappings=[("imu", imu)],` |
| 118 | `DeclareLaunchArgument("rgb_topic", description="Head colour image (sensor_msgs/Image)"),` |
| 119 | `DeclareLaunchArgument("depth_topic", description="Head depth image registered to the colour image"),` |
| 120 | `DeclareLaunchArgument("camera_info_topic", description="Camera info of the colour image"),` |
| 121 | `DeclareLaunchArgument("database_path", default_value=os.path.expanduser("~/.local/share/robot_dashboard/mapping/rtabmap.db")),` |
| 122 | `DeclareLaunchArgument("new_map", default_value="true", description="true: start a new map; false: continue the database"),` |
| 123 | `DeclareLaunchArgument("decimation", default_value="1", description="Image decimation in rgbd_sync (2 halves the resolution)"),` |
| 124 | `DeclareLaunchArgument("image_transport", default_value="raw", description="raw &#124; compressed (rgb_topic is then the base topic)"),` |
| 125 | `DeclareLaunchArgument("depth_transport", default_value="raw", description="raw &#124; compressedDepth"),` |
| 126 | `DeclareLaunchArgument("odom_max_hz", default_value="15.0", description="Odometry processing rate limit"),` |
| 127 | `DeclareLaunchArgument("low_state_topic", default_value="/low_state"),` |
| 128 | `DeclareLaunchArgument("robot_imu_topic", default_value="/imu/data"),` |
| 129 | `DeclareLaunchArgument("imu_source", default_value="auto", description="auto &#124; robot (/imu/data) &#124; low_state"),` |
| 130 | `DeclareLaunchArgument("urdf_path", default_value="", description="T2 URDF (default: the project's T2_31dof)"),` |
| 131 | `OpaqueFunction(function=_nodes),` |

## full_system.launch.py

[Booster_T2/ros2_ws/src/booster_t2_bringup/launch/full_system.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_bringup/launch/full_system.launch.py)

| Line | Source evidence |

|---:|---|

| 7 | `from launch.actions import DeclareLaunchArgument, GroupAction, IncludeLaunchDescription, OpaqueFunction` |
| 8 | `from launch.launch_description_sources import PythonLaunchDescriptionSource` |
| 9 | `from launch.substitutions import LaunchConfiguration` |
| 15 | `return LaunchConfiguration(name).perform(context)` |
| 19 | `return IncludeLaunchDescription(PythonLaunchDescriptionSource(str(launch)),` |
| 29 | `Node(package="booster_t2_native_adapter", executable="input_monitor", parameters=[clock, rgb_topics]),` |
| 30 | `Node(package="booster_t2_sim2real", executable="capture", parameters=[clock, {` |
| 42 | `actions.append(Node(package="booster_t2_sim2real", executable="stationary_scan", parameters=[clock],` |
| 43 | `remappings=[("/boostercamera/head/rgb", rgb_topics["rgb_topic"]),` |
| 49 | `actions.append(Node(package="booster_t2_slam", executable="physical_frontier", parameters=[clock, {"depth_topic": rgb_topics["depth_topic"]}]))` |
| 61 | `DeclareLaunchArgument("mode", default_value="SIM", choices=["SIM", "SHADOW", "REAL"]),` |
| 62 | `DeclareLaunchArgument("enable_rviz", default_value="true"),` |
| 63 | `DeclareLaunchArgument("gazebo_gui", default_value="true"),` |
| 64 | `DeclareLaunchArgument("keyboard", default_value="false"),` |
| 65 | `DeclareLaunchArgument("start_simulator", default_value="true"),` |
| 66 | `DeclareLaunchArgument("enable_slam", default_value="true"),` |
| 67 | `DeclareLaunchArgument("enable_auto_scan", default_value="false"),` |
| 68 | `DeclareLaunchArgument("enable_exploration", default_value="false"),` |
| 69 | `DeclareLaunchArgument("enable_perception", default_value="false"),` |
| 70 | `DeclareLaunchArgument("enable_ocr", default_value="true"),` |
| 71 | `DeclareLaunchArgument("enable_yolo", default_value="true"),` |
| 72 | `DeclareLaunchArgument("rgb_topic", default_value="/boostercamera/head/rgb"),` |
| 73 | `DeclareLaunchArgument("depth_topic", default_value="/boostercamera/head/depth"),` |
| 74 | `DeclareLaunchArgument("camera_info_topic", default_value="/boostercamera/head/rgb/camera_info"),` |
| 75 | `DeclareLaunchArgument("database_path", default_value=""),` |
| 76 | `DeclareLaunchArgument("joint_topic", default_value="/joint_states"),` |
| 77 | `DeclareLaunchArgument("motion_directory", default_value="~/.ros/booster_motions"),` |
| 78 | `OpaqueFunction(function=assemble),` |

## combined_perception.launch.py

[Booster_T2/ros2_ws/src/booster_t2_perception/launch/combined_perception.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/launch/combined_perception.launch.py)

| Line | Source evidence |

|---:|---|

| 9 | `from launch.actions import DeclareLaunchArgument` |
| 10 | `from launch.conditions import IfCondition` |
| 11 | `from launch.substitutions import LaunchConfiguration` |
| 30 | `DeclareLaunchArgument(` |
| 34 | `DeclareLaunchArgument(` |
| 38 | `DeclareLaunchArgument(` |
| 42 | `DeclareLaunchArgument(` |
| 46 | `DeclareLaunchArgument(` |
| 50 | `DeclareLaunchArgument(` |
| 56 | `DeclareLaunchArgument(` |
| 62 | `DeclareLaunchArgument(` |
| 68 | `DeclareLaunchArgument(` |
| 72 | `DeclareLaunchArgument(` |
| 80 | `executable="extended_camera_node",` |
| 83 | `condition=IfCondition(` |
| 84 | `LaunchConfiguration("use_fake_camera")` |
| 87 | `LaunchConfiguration("camera_config"),` |
| 90 | `LaunchConfiguration("camera_mode"),` |
| 94 | `LaunchConfiguration("camera_source"),` |
| 103 | `executable="ocr_node",` |
| 106 | `condition=IfCondition(` |
| 107 | `LaunchConfiguration("enable_ocr")` |
| 110 | `LaunchConfiguration("ocr_config"),` |
| 116 | `executable="yolo_node",` |
| 119 | `condition=IfCondition(` |
| 120 | `LaunchConfiguration("enable_yolo")` |
| 123 | `LaunchConfiguration("yolo_config"),` |
| 126 | `LaunchConfiguration("model_path"),` |
| 130 | `LaunchConfiguration("device"),` |

## face_detector.launch.py

[Booster_T2/ros2_ws/src/booster_t2_perception/launch/face_detector.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/launch/face_detector.launch.py)

| Line | Source evidence |

|---:|---|

| 33 | `executable='face_detector_node',` |

## face_recognition.launch.py

[Booster_T2/ros2_ws/src/booster_t2_perception/launch/face_recognition.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/launch/face_recognition.launch.py)

| Line | Source evidence |

|---:|---|

| 4 | `from launch.actions import DeclareLaunchArgument` |
| 5 | `from launch.substitutions import LaunchConfiguration` |
| 13 | `DeclareLaunchArgument(` |
| 16 | `DeclareLaunchArgument(` |
| 19 | `DeclareLaunchArgument('camera_topic', default_value='/camera/color/image_raw'),` |
| 20 | `DeclareLaunchArgument('playback', default_value='false',` |
| 22 | `DeclareLaunchArgument(` |
| 26 | `DeclareLaunchArgument('python_executable', default_value='',` |
| 30 | `executable='face_recognition_node',` |
| 31 | `prefix=LaunchConfiguration('python_executable'),` |
| 34 | `LaunchConfiguration('camera_topic'), value_type=str,` |
| 36 | `'models_dir': ParameterValue(LaunchConfiguration('models_dir'), value_type=str),` |
| 37 | `'gallery_dir': ParameterValue(LaunchConfiguration('gallery_dir'), value_type=str),` |
| 38 | `'playback': ParameterValue(LaunchConfiguration('playback'), value_type=bool),` |
| 40 | `LaunchConfiguration('expression_model'), value_type=str,` |

## face_video_demo.launch.py

[Booster_T2/ros2_ws/src/booster_t2_perception/launch/face_video_demo.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/launch/face_video_demo.launch.py)

| Line | Source evidence |

|---:|---|

| 4 | `from launch.actions import DeclareLaunchArgument, Shutdown` |
| 5 | `from launch.substitutions import EnvironmentVariable, LaunchConfiguration, PathJoinSubstitution` |
| 16 | `camera_topic = ParameterValue(LaunchConfiguration('camera_topic'), value_type=str)` |
| 17 | `python = LaunchConfiguration('python_executable')` |
| 20 | `DeclareLaunchArgument(` |
| 24 | `DeclareLaunchArgument(` |
| 28 | `DeclareLaunchArgument(` |
| 32 | `DeclareLaunchArgument('expression_model', default_value=''),` |
| 33 | `DeclareLaunchArgument('python_executable', default_value=''),` |
| 34 | `DeclareLaunchArgument('camera_topic', default_value='/face_demo/video'),` |
| 37 | `executable='extended_camera_node',` |
| 42 | `'source': ParameterValue(LaunchConfiguration('video_path'), value_type=str),` |
| 53 | `executable='face_recognition_node',` |
| 58 | `'models_dir': ParameterValue(LaunchConfiguration('models_dir'), value_type=str),` |
| 59 | `'gallery_dir': ParameterValue(LaunchConfiguration('gallery_dir'), value_type=str),` |
| 61 | `LaunchConfiguration('expression_model'), value_type=str,` |

## fake_camera.launch.py

[Booster_T2/ros2_ws/src/booster_t2_perception/launch/fake_camera.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/launch/fake_camera.launch.py)

| Line | Source evidence |

|---:|---|

| 19 | `executable="image_sequence_camera_node",` |

## fake_camera_debug.launch.py

[Booster_T2/ros2_ws/src/booster_t2_perception/launch/fake_camera_debug.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/launch/fake_camera_debug.launch.py)

| Line | Source evidence |

|---:|---|

| 25 | `executable="image_sequence_camera_node",` |
| 33 | `executable="image_debug_node",` |

## fake_camera_object_detection.launch.py

[Booster_T2/ros2_ws/src/booster_t2_perception/launch/fake_camera_object_detection.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/launch/fake_camera_object_detection.launch.py)

| Line | Source evidence |

|---:|---|

| 25 | `executable="image_sequence_camera_node",` |
| 33 | `executable="object_detection_node",` |

## fastener_perception.launch.py

[Booster_T2/ros2_ws/src/booster_t2_perception/launch/fastener_perception.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/launch/fastener_perception.launch.py)

| Line | Source evidence |

|---:|---|

| 4 | `from launch.actions import DeclareLaunchArgument` |
| 5 | `from launch.substitutions import LaunchConfiguration, PathJoinSubstitution` |
| 30 | `*(DeclareLaunchArgument(name, default_value=value) for name, value in parameters.items()),` |
| 31 | `*(DeclareLaunchArgument(name, default_value=value)` |
| 33 | `DeclareLaunchArgument(` |
| 38 | `executable='fastener_perception_node',` |
| 39 | `prefix=LaunchConfiguration('python_executable'),` |
| 41 | `name: ParameterValue(LaunchConfiguration(name), value_type=value_type)` |

## human_pose.launch.py

[Booster_T2/ros2_ws/src/booster_t2_perception/launch/human_pose.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/launch/human_pose.launch.py)

| Line | Source evidence |

|---:|---|

| 4 | `from launch.actions import DeclareLaunchArgument, Shutdown` |
| 5 | `from launch.conditions import IfCondition` |
| 7 | `EnvironmentVariable, EqualsSubstitution, LaunchConfiguration, NotSubstitution,` |
| 17 | `video = LaunchConfiguration('video_path')` |
| 18 | `camera = ParameterValue(LaunchConfiguration('camera_topic'), value_type=str)` |
| 19 | `overlay = LaunchConfiguration('overlay_topic')` |
| 20 | `python = LaunchConfiguration('python_executable')` |
| 22 | `DeclareLaunchArgument(` |
| 26 | `DeclareLaunchArgument(` |
| 30 | `DeclareLaunchArgument(` |
| 35 | `DeclareLaunchArgument('camera_topic', default_value='/pose_demo/video'),` |
| 36 | `DeclareLaunchArgument(` |
| 39 | `DeclareLaunchArgument('viewer', default_value='true'),` |
| 40 | `DeclareLaunchArgument('num_poses', default_value='1'),` |
| 43 | `executable='extended_camera_node',` |
| 46 | `condition=IfCondition(NotSubstitution(EqualsSubstitution(video, ''))),` |
| 60 | `executable='human_pose_node',` |
| 65 | `'model_path': ParameterValue(LaunchConfiguration('model_path'), value_type=str),` |
| 66 | `'num_poses': ParameterValue(LaunchConfiguration('num_poses'), value_type=int),` |
| 73 | `executable='rqt_image_view',` |
| 75 | `condition=IfCondition(LaunchConfiguration('viewer')),` |

## image_debug.launch.py

[Booster_T2/ros2_ws/src/booster_t2_perception/launch/image_debug.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/launch/image_debug.launch.py)

| Line | Source evidence |

|---:|---|

| 19 | `executable="image_debug_node",` |

## object_detection.launch.py

[Booster_T2/ros2_ws/src/booster_t2_perception/launch/object_detection.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/launch/object_detection.launch.py)

| Line | Source evidence |

|---:|---|

| 19 | `executable="object_detection_node",` |

## ocr_perception.launch.py

[Booster_T2/ros2_ws/src/booster_t2_perception/launch/ocr_perception.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/launch/ocr_perception.launch.py)

| Line | Source evidence |

|---:|---|

| 9 | `from launch.actions import DeclareLaunchArgument` |
| 11 | `from launch.conditions import IfCondition` |
| 13 | `from launch.substitutions import LaunchConfiguration` |
| 52 | `camera_mode_arg = DeclareLaunchArgument(` |
| 58 | `camera_source_arg = DeclareLaunchArgument(` |
| 64 | `camera_config_arg = DeclareLaunchArgument(` |
| 70 | `ocr_config_arg = DeclareLaunchArgument(` |
| 76 | `use_fake_camera_arg = DeclareLaunchArgument(` |
| 88 | `executable="extended_camera_node",` |
| 94 | `condition=IfCondition(` |
| 95 | `LaunchConfiguration("use_fake_camera")` |
| 100 | `LaunchConfiguration("camera_config"),` |
| 104 | `LaunchConfiguration("camera_mode"),` |
| 109 | `LaunchConfiguration("camera_source"),` |
| 122 | `executable="ocr_node",` |
| 129 | `LaunchConfiguration("ocr_config"),` |

## yolo_perception.launch.py

[Booster_T2/ros2_ws/src/booster_t2_perception/launch/yolo_perception.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/launch/yolo_perception.launch.py)

| Line | Source evidence |

|---:|---|

| 9 | `from launch.actions import DeclareLaunchArgument` |
| 10 | `from launch.conditions import IfCondition` |
| 11 | `from launch.substitutions import LaunchConfiguration` |
| 30 | `DeclareLaunchArgument(` |
| 34 | `DeclareLaunchArgument(` |
| 38 | `DeclareLaunchArgument(` |
| 42 | `DeclareLaunchArgument(` |
| 48 | `DeclareLaunchArgument(` |
| 54 | `DeclareLaunchArgument(` |
| 58 | `DeclareLaunchArgument(` |
| 66 | `executable="extended_camera_node",` |
| 69 | `condition=IfCondition(` |
| 70 | `LaunchConfiguration("use_fake_camera")` |
| 73 | `LaunchConfiguration("camera_config"),` |
| 76 | `LaunchConfiguration("camera_mode"),` |
| 80 | `LaunchConfiguration("camera_source"),` |
| 89 | `executable="yolo_node",` |
| 93 | `LaunchConfiguration("yolo_config"),` |
| 96 | `LaunchConfiguration("model_path"),` |
| 100 | `LaunchConfiguration("device"),` |

## bvh_retarget.launch.py

[Booster_T2/ros2_ws/src/booster_t2_retarget/launch/bvh_retarget.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/launch/bvh_retarget.launch.py)

| Line | Source evidence |

|---:|---|

| 4 | `from launch.actions import DeclareLaunchArgument` |
| 5 | `from launch.substitutions import LaunchConfiguration` |
| 13 | `DeclareLaunchArgument(` |
| 16 | `DeclareLaunchArgument(` |
| 20 | `DeclareLaunchArgument('library_path', default_value='', description='Batch-generated preview NPZ'),` |
| 21 | `DeclareLaunchArgument('model_path', description='Path to the T2 MuJoCo XML'),` |
| 22 | `DeclareLaunchArgument('mode', default_value='upper', choices=['upper', 'lower', 'whole']),` |
| 23 | `DeclareLaunchArgument('python_executable', default_value='',` |
| 25 | `DeclareLaunchArgument('viewer', default_value='false'),` |
| 26 | `DeclareLaunchArgument('loop', default_value='false'),` |
| 27 | `DeclareLaunchArgument('speed', default_value='1.0'),` |
| 30 | `executable='bvh_retarget_node',` |
| 31 | `prefix=LaunchConfiguration('python_executable'),` |
| 33 | `name: ParameterValue(LaunchConfiguration(name), value_type=value_type)` |

## human_pose_mujoco.launch.py

[Booster_T2/ros2_ws/src/booster_t2_retarget/launch/human_pose_mujoco.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/launch/human_pose_mujoco.launch.py)

| Line | Source evidence |

|---:|---|

| 4 | `from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, Shutdown` |
| 5 | `from launch.launch_description_sources import PythonLaunchDescriptionSource` |
| 6 | `from launch.substitutions import EnvironmentVariable, LaunchConfiguration, PathJoinSubstitution` |
| 19 | `overlay_topic = LaunchConfiguration('overlay_topic')` |
| 22 | `DeclareLaunchArgument(` |
| 27 | `DeclareLaunchArgument('camera_topic', default_value='/pose_demo/video'),` |
| 28 | `DeclareLaunchArgument(` |
| 31 | `DeclareLaunchArgument(` |
| 37 | `DeclareLaunchArgument(` |
| 44 | `DeclareLaunchArgument(` |
| 48 | `IncludeLaunchDescription(` |
| 49 | `PythonLaunchDescriptionSource(pose_launch),` |
| 51 | `'video_path': LaunchConfiguration('video_path'),` |
| 52 | `'camera_topic': LaunchConfiguration('camera_topic'),` |
| 54 | `'model_path': LaunchConfiguration('pose_model_path'),` |
| 60 | `executable='live_pose_viewer',` |
| 61 | `prefix=LaunchConfiguration('simulation_python'),` |
| 64 | `LaunchConfiguration('mujoco_model_path'), value_type=str,` |

## booster_t2_bridge.launch.py

[Booster_T2/ros2_ws/src/booster_t2_ros_bridge/launch/booster_t2_bridge.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/launch/booster_t2_bridge.launch.py)

| Line | Source evidence |

|---:|---|

| 12 | `executable="booster_t2_bridge_node",` |

## booster_t2_teleop.launch.py

[Booster_T2/ros2_ws/src/booster_t2_ros_bridge/launch/booster_t2_teleop.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/launch/booster_t2_teleop.launch.py)

| Line | Source evidence |

|---:|---|

| 12 | `executable="booster_t2_teleop_node",` |

## camera_tf.launch.py

[Booster_T2/ros2_ws/src/booster_t2_slam/launch/camera_tf.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/camera_tf.launch.py)

| Line | Source evidence |

|---:|---|

| 15 | `executable="static_transform_publisher",` |

## gazebo_corridor.launch.py

[Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_corridor.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_corridor.launch.py)

| Line | Source evidence |

|---:|---|

| 11 | `DeclareLaunchArgument,` |
| 12 | `ExecuteProcess,` |
| 13 | `IncludeLaunchDescription,` |
| 14 | `OpaqueFunction,` |
| 17 | `from launch.conditions import IfCondition` |
| 18 | `from launch.launch_description_sources import PythonLaunchDescriptionSource` |
| 19 | `from launch.substitutions import IfElseSubstitution, LaunchConfiguration` |
| 53 | `mapping_route = LaunchConfiguration("survey")` |
| 54 | `six_dof = LaunchConfiguration("six_dof")` |
| 58 | `DeclareLaunchArgument("gazebo_gui", default_value="false"),` |
| 59 | `DeclareLaunchArgument("rviz", default_value="false"),` |
| 60 | `DeclareLaunchArgument(` |
| 64 | `DeclareLaunchArgument("survey", default_value="true"),` |
| 65 | `DeclareLaunchArgument("auto_navigate", default_value="true"),` |
| 66 | `DeclareLaunchArgument("apriltags", default_value="true"),` |
| 67 | `DeclareLaunchArgument(` |
| 74 | `DeclareLaunchArgument(` |
| 82 | `OpaqueFunction(function=check_gazebo_dependencies),` |
| 85 | `"GZ_SIM_RESOURCE_PATH", LaunchConfiguration("portrait_assets"), prepend=True,` |
| 87 | `ExecuteProcess(` |
| 92 | `ExecuteProcess(` |
| 94 | `condition=IfCondition(LaunchConfiguration("gazebo_gui")),` |
| 99 | `executable="parameter_bridge",` |
| 106 | `executable="parameter_bridge",` |
| 117 | `executable="gazebo_corridor_odometry",` |
| 121 | `IncludeLaunchDescription(` |
| 122 | `PythonLaunchDescriptionSource(str(share / "launch" / "camera_tf.launch.py")),` |
| 126 | `executable="static_transform_publisher",` |
| 133 | `IncludeLaunchDescription(` |
| 134 | `PythonLaunchDescriptionSource(str(share / "launch" / "rgbd_mapping.launch.py")),` |
| 141 | `"database_path": LaunchConfiguration("database_path"),` |
| 142 | `"rviz": LaunchConfiguration("rviz"),` |
| 162 | `IncludeLaunchDescription(` |
| 163 | `PythonLaunchDescriptionSource(str(share / "launch" / "rgbd_navigation.launch.py")),` |
| 170 | `executable="gazebo_path_follower",` |
| 179 | `executable="gazebo_corridor_mission",` |
| 180 | `condition=IfCondition(mapping_route),` |
| 183 | `LaunchConfiguration("auto_navigate"), value_type=bool,` |
| 190 | `executable="corridor_apriltags",` |
| 191 | `condition=IfCondition(LaunchConfiguration("apriltags")),` |

## gazebo_rgbd_mapping.launch.py

[Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_rgbd_mapping.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_rgbd_mapping.launch.py)

| Line | Source evidence |

|---:|---|

| 8 | `DeclareLaunchArgument,` |
| 9 | `ExecuteProcess,` |
| 10 | `IncludeLaunchDescription,` |
| 11 | `OpaqueFunction,` |
| 14 | `from launch.conditions import IfCondition, UnlessCondition` |
| 15 | `from launch.launch_description_sources import PythonLaunchDescriptionSource` |
| 17 | `AndSubstitution, IfElseSubstitution, LaunchConfiguration, OrSubstitution,` |
| 30 | `six_dof = LaunchConfiguration("six_dof")` |
| 33 | `DeclareLaunchArgument("move_camera", default_value="true"),` |
| 34 | `DeclareLaunchArgument(` |
| 39 | `DeclareLaunchArgument("rviz", default_value="false"),` |
| 40 | `DeclareLaunchArgument(` |
| 44 | `DeclareLaunchArgument(` |
| 47 | `DeclareLaunchArgument(` |
| 50 | `DeclareLaunchArgument(` |
| 58 | `OpaqueFunction(` |
| 60 | `condition=IfCondition(AndSubstitution(six_dof, OrSubstitution(` |
| 61 | `LaunchConfiguration("navigation"), LaunchConfiguration("follow_path"),` |
| 64 | `ExecuteProcess(` |
| 69 | `ExecuteProcess(` |
| 71 | `condition=IfCondition(LaunchConfiguration("gazebo_gui")),` |
| 76 | `executable="parameter_bridge",` |
| 83 | `IncludeLaunchDescription(` |
| 84 | `PythonLaunchDescriptionSource(str(share / "launch" / "camera_tf.launch.py")),` |
| 88 | `executable="static_transform_publisher",` |
| 90 | `condition=UnlessCondition(six_dof),` |
| 96 | `IncludeLaunchDescription(` |
| 97 | `PythonLaunchDescriptionSource(str(share / "launch" / "rgbd_mapping.launch.py")),` |
| 104 | `"database_path": LaunchConfiguration("database_path"),` |
| 105 | `"rviz": LaunchConfiguration("rviz"),` |
| 109 | `IncludeLaunchDescription(` |
| 110 | `PythonLaunchDescriptionSource(str(share / "launch" / "rgbd_navigation.launch.py")),` |
| 111 | `condition=IfCondition(LaunchConfiguration("navigation")),` |
| 115 | `executable="gazebo_path_follower",` |
| 119 | `LaunchConfiguration("move_camera"), value_type=bool,` |
| 122 | `condition=IfCondition(AndSubstitution(` |
| 123 | `LaunchConfiguration("navigation"), LaunchConfiguration("follow_path"),` |
| 129 | `executable="gazebo_camera_route",` |
| 134 | `condition=IfCondition(LaunchConfiguration("move_camera")),` |

## physical_exploration.launch.py

[Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py)

| Line | Source evidence |

|---:|---|

| 7 | `from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription` |
| 8 | `from launch.conditions import IfCondition` |
| 9 | `from launch.launch_description_sources import PythonLaunchDescriptionSource` |
| 10 | `from launch.substitutions import LaunchConfiguration` |
| 17 | `depth = LaunchConfiguration("depth_topic")` |
| 18 | `base = LaunchConfiguration("base_frame")` |
| 20 | `DeclareLaunchArgument("hardware_motion", default_value="false", choices=["true", "false"]),` |
| 21 | `DeclareLaunchArgument("start_slam", default_value="true"),` |
| 22 | `DeclareLaunchArgument("exploration_rviz", default_value="true"),` |
| 23 | `DeclareLaunchArgument("base_frame", default_value="base_footprint"),` |
| 24 | `DeclareLaunchArgument("depth_topic", default_value="/boostercamera/head/depth"),` |
| 25 | `DeclareLaunchArgument("clearance_m", default_value="0.45"),` |
| 26 | `IncludeLaunchDescription(` |
| 27 | `PythonLaunchDescriptionSource(str(share / "launch/physical_robot.launch.py")),` |
| 30 | `condition=IfCondition(LaunchConfiguration("start_slam")),` |
| 33 | `package="booster_t2_slam", executable="physical_frontier", output="screen",` |
| 35 | `"hardware_motion": ParameterValue(LaunchConfiguration("hardware_motion"), value_type=bool),` |
| 38 | `"clearance_m": ParameterValue(LaunchConfiguration("clearance_m"), value_type=float),` |
| 42 | `package="rviz2", executable="rviz2", name="physical_exploration_rviz",` |
| 43 | `condition=IfCondition(LaunchConfiguration("exploration_rviz")),` |

## physical_navigation_preview.launch.py

[Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_navigation_preview.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_navigation_preview.launch.py)

| Line | Source evidence |

|---:|---|

| 7 | `from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction` |
| 8 | `from launch.conditions import IfCondition` |
| 9 | `from launch.launch_description_sources import PythonLaunchDescriptionSource` |
| 10 | `from launch.substitutions import LaunchConfiguration` |
| 16 | `urdf = LaunchConfiguration("head_urdf").perform(context)` |
| 22 | `package="robot_state_publisher", executable="robot_state_publisher",` |
| 29 | `remappings=[("joint_states", LaunchConfiguration("head_joint_states"))],` |
| 37 | `return IncludeLaunchDescription(` |
| 38 | `PythonLaunchDescriptionSource(str(share / "launch" / name)),` |
| 43 | `DeclareLaunchArgument("preview_rviz", default_value="true"),` |
| 44 | `DeclareLaunchArgument("head_urdf", default_value="",` |
| 46 | `DeclareLaunchArgument("head_joint_states", default_value="/joint_states",` |
| 48 | `DeclareLaunchArgument("navigation_config",` |
| 50 | `OpaqueFunction(function=head_publisher),` |
| 53 | `navigation_config=LaunchConfiguration("navigation_config")),` |
| 55 | `package="rviz2", executable="rviz2", name="physical_navigation_preview",` |
| 56 | `condition=IfCondition(LaunchConfiguration("preview_rviz")),` |

## physical_robot.launch.py

[Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_robot.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_robot.launch.py)

| Line | Source evidence |

|---:|---|

| 6 | `from launch.actions import IncludeLaunchDescription` |
| 7 | `from launch.launch_description_sources import PythonLaunchDescriptionSource` |
| 13 | `IncludeLaunchDescription(PythonLaunchDescriptionSource(str(share / "launch/slam.launch.py"))),` |

## rgbd_mapping.launch.py

[Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py)

| Line | Source evidence |

|---:|---|

| 7 | `from launch.actions import DeclareLaunchArgument` |
| 8 | `from launch.actions import IncludeLaunchDescription` |
| 9 | `from launch.launch_description_sources import PythonLaunchDescriptionSource` |
| 10 | `from launch.substitutions import IfElseSubstitution, LaunchConfiguration` |
| 13 | `use_sim_time = LaunchConfiguration("use_sim_time")` |
| 14 | `rviz = LaunchConfiguration("rviz")` |
| 15 | `rtabmap_viz = LaunchConfiguration("rtabmap_viz")` |
| 23 | `database_path = LaunchConfiguration("database_path")` |
| 25 | `rtabmap = IncludeLaunchDescription(` |
| 26 | `PythonLaunchDescriptionSource(official_launch),` |
| 30 | `"localization": LaunchConfiguration("localization"),` |
| 31 | `"initial_pose": LaunchConfiguration("initial_pose"),` |
| 37 | `"frame_id": LaunchConfiguration("frame_id"),` |
| 41 | `"odom_frame_id": LaunchConfiguration("odom_frame_id"),` |
| 42 | `"odom_topic": LaunchConfiguration("odom_topic"),` |
| 43 | `"vo_frame_id": LaunchConfiguration("vo_frame_id"),` |
| 44 | `"odom_guess_frame_id": LaunchConfiguration("odom_guess_frame_id"),` |
| 49 | `"visual_odometry": LaunchConfiguration("visual_odometry"),` |
| 51 | `"publish_tf_odom": LaunchConfiguration("visual_odometry"),` |
| 54 | `"approx_sync": LaunchConfiguration("approx_sync"),` |
| 55 | `"rgbd_sync": LaunchConfiguration("rgbd_sync"),` |
| 56 | `"approx_rgbd_sync": LaunchConfiguration("approx_rgbd_sync"),` |
| 57 | `"subscribe_rgbd": LaunchConfiguration("rgbd_sync"),` |
| 63 | `"rgb_topic": LaunchConfiguration("rgb_topic"),` |
| 64 | `"depth_topic": LaunchConfiguration("depth_topic"),` |
| 65 | `"camera_info_topic": LaunchConfiguration("camera_info_topic"),` |
| 73 | `"qos": LaunchConfiguration("qos"),` |
| 74 | `"imu_topic": LaunchConfiguration("imu_topic"),` |
| 75 | `"ground_truth_frame_id": LaunchConfiguration("ground_truth_frame_id"),` |
| 80 | `LaunchConfiguration("slam_args"),` |
| 82 | `LaunchConfiguration("planar_registration"),` |
| 87 | `LaunchConfiguration("compact_depth"),` |
| 95 | `"rviz_cfg": LaunchConfiguration("rviz_cfg"),` |
| 101 | `DeclareLaunchArgument("planar_registration", default_value="false", choices=["true", "false"]),` |
| 102 | `DeclareLaunchArgument("compact_depth", default_value="false", choices=["true", "false"]),` |
| 103 | `DeclareLaunchArgument("localization", default_value="false"),` |
| 104 | `DeclareLaunchArgument("initial_pose", default_value=""),` |
| 105 | `DeclareLaunchArgument("odom_topic", default_value="/rtabmap/odom"),` |
| 106 | `DeclareLaunchArgument("vo_frame_id", default_value="odom"),` |
| 107 | `DeclareLaunchArgument("approx_sync", default_value="false"),` |
| 108 | `DeclareLaunchArgument("rgbd_sync", default_value="true"),` |
| 109 | `DeclareLaunchArgument("qos", default_value="2"),` |
| 110 | `DeclareLaunchArgument("imu_topic", default_value="/imu/data"),` |
| 111 | `DeclareLaunchArgument("ground_truth_frame_id", default_value=""),` |
| 112 | `DeclareLaunchArgument(` |
| 115 | `DeclareLaunchArgument(` |
| 118 | `DeclareLaunchArgument(` |
| 121 | `DeclareLaunchArgument("rgb_topic", default_value="/boostercamera/head/rgb"),` |
| 122 | `DeclareLaunchArgument("depth_topic", default_value="/boostercamera/head/depth"),` |
| 123 | `DeclareLaunchArgument("camera_info_topic", default_value="/boostercamera/head/rgb/camera_info"),` |
| 124 | `DeclareLaunchArgument("odom_guess_frame_id", default_value=""),` |
| 125 | `DeclareLaunchArgument(` |
| 133 | `DeclareLaunchArgument(` |
| 139 | `DeclareLaunchArgument(` |
| 145 | `DeclareLaunchArgument(` |
| 151 | `DeclareLaunchArgument(` |
| 157 | `DeclareLaunchArgument(` |
| 163 | `DeclareLaunchArgument(` |

## rgbd_navigation.launch.py

[Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_navigation.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_navigation.launch.py)

| Line | Source evidence |

|---:|---|

| 7 | `from launch.actions import DeclareLaunchArgument` |
| 8 | `from launch.substitutions import LaunchConfiguration` |
| 15 | `config = LaunchConfiguration("navigation_config")` |
| 16 | `clock = {"use_sim_time": ParameterValue(LaunchConfiguration("use_sim_time"), value_type=bool)}` |
| 19 | `DeclareLaunchArgument("use_sim_time", default_value="true"),` |
| 20 | `DeclareLaunchArgument(` |
| 25 | `executable="planner_server",` |
| 32 | `executable="lifecycle_manager",` |
| 39 | `executable="rgbd_navigation_goal",` |

## rgbd_odometry.launch.py

[Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_odometry.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_odometry.launch.py)

| Line | Source evidence |

|---:|---|

| 4 | `from launch.actions import DeclareLaunchArgument` |
| 5 | `from launch.substitutions import LaunchConfiguration` |
| 9 | `use_sim_time = LaunchConfiguration("use_sim_time")` |
| 12 | `DeclareLaunchArgument(` |
| 20 | `executable="rgbd_odometry",` |
| 46 | `remappings=[` |

## simulation.launch.py

[Booster_T2/ros2_ws/src/booster_t2_slam/launch/simulation.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/simulation.launch.py)

| Line | Source evidence |

|---:|---|

| 16 | `AppendEnvironmentVariable, DeclareLaunchArgument, ExecuteProcess, IncludeLaunchDescription,` |
| 17 | `OpaqueFunction, RegisterEventHandler, Shutdown,` |
| 19 | `from launch.conditions import IfCondition` |
| 21 | `from launch.launch_description_sources import PythonLaunchDescriptionSource` |
| 22 | `from launch.substitutions import LaunchConfiguration` |
| 93 | `topics = {name: LaunchConfiguration(name).perform(context) for name in TOPICS}` |
| 99 | `RegisterEventHandler(OnShutdown(on_shutdown=[OpaqueFunction(function=lambda _: cleanup.close())])),` |
| 106 | `rate = float(LaunchConfiguration("camera_rate").perform(context))` |
| 120 | `odometry = LaunchConfiguration("odometry").perform(context)` |
| 132 | `if LaunchConfiguration("keyboard").perform(context) == "true":` |
| 140 | `if LaunchConfiguration("head_scan").perform(context) == "true":` |
| 159 | `AppendEnvironmentVariable("GZ_SIM_RESOURCE_PATH", LaunchConfiguration("portrait_assets"), prepend=True),` |
| 160 | `ExecuteProcess(cmd=["gz", "sim", "-s", "-r", "--headless-rendering", str(world)],` |
| 162 | `ExecuteProcess(cmd=["gz", "sim", "-g", "--gui-config", str(share / "config/gazebo_corridor.config")],` |
| 163 | `condition=IfCondition(LaunchConfiguration("gazebo_gui")), output="screen"),` |
| 165 | `Node(package="ros_gz_bridge", executable="parameter_bridge", name="slam_clock_bridge",` |
| 167 | `remappings=[(clock_topic, "/clock")], output="screen"),` |
| 168 | `Node(package="ros_gz_bridge", executable="parameter_bridge", name="slam_sensor_bridge",` |
| 170 | `Node(package="booster_t2_slam", executable="sim_cart_pose",` |
| 171 | `condition=IfCondition(str(odometry == "gazebo").lower()), output="screen"),` |
| 172 | `Node(package="booster_t2_slam", executable="cart_keyboard",` |
| 173 | `condition=IfCondition(LaunchConfiguration("keyboard")), output="screen"),` |
| 174 | `Node(package="robot_state_publisher", executable="robot_state_publisher",` |
| 178 | `remappings=[("joint_states", topics["joint_states_topic"])]),` |
| 179 | `IncludeLaunchDescription(PythonLaunchDescriptionSource(str(share / "launch/slam.launch.py")),` |
| 181 | `condition=IfCondition(LaunchConfiguration("enable_slam"))),` |
| 188 | `*(DeclareLaunchArgument(name, default_value=topic) for name, topic in TOPICS.items()),` |
| 189 | `DeclareLaunchArgument("gazebo_gui", default_value="false"),` |
| 190 | `DeclareLaunchArgument("enable_slam", default_value="true"),` |
| 191 | `DeclareLaunchArgument("head_scan", default_value="false", choices=["true", "false"]),` |
| 192 | `DeclareLaunchArgument("keyboard", default_value="false", choices=["true", "false"],` |
| 194 | `DeclareLaunchArgument("odometry", default_value="gazebo", choices=["gazebo", "tf", "topic", "rgbd"]),` |
| 195 | `DeclareLaunchArgument("camera_rate", default_value="12"),` |
| 196 | `DeclareLaunchArgument(` |
| 200 | `DeclareLaunchArgument("portrait_assets", default_value=str(` |
| 202 | `OpaqueFunction(function=launch_simulation, args=[share]),` |

## slam.launch.py

[Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py)

| Line | Source evidence |

|---:|---|

| 9 | `from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction` |
| 10 | `from launch.conditions import IfCondition` |
| 11 | `from launch.launch_description_sources import PythonLaunchDescriptionSource` |
| 12 | `from launch.substitutions import LaunchConfiguration` |
| 22 | `values = {name: LaunchConfiguration(name).perform(context) for name in (` |
| 45 | `if LaunchConfiguration("gazebo_pose_prior").perform(context) == "true":` |
| 51 | `return [IncludeLaunchDescription(` |
| 52 | `PythonLaunchDescriptionSource(str(share / "launch/rgbd_mapping.launch.py")),` |
| 57 | `package="rviz2", executable="rviz2", name="slam_rviz",` |
| 58 | `condition=IfCondition(show_rviz),` |
| 68 | `DeclareLaunchArgument("rgb_topic", default_value="/boostercamera/head/rgb"),` |
| 69 | `DeclareLaunchArgument("depth_topic", default_value="/boostercamera/head/depth"),` |
| 70 | `DeclareLaunchArgument("camera_info_topic", default_value="/boostercamera/head/rgb/camera_info"),` |
| 71 | `DeclareLaunchArgument("odom_topic", default_value="/odom"),` |
| 72 | `DeclareLaunchArgument("imu_topic", default_value="/rtabmap/unused_imu"),` |
| 73 | `DeclareLaunchArgument("frame_id", default_value="base_footprint"),` |
| 74 | `DeclareLaunchArgument("odom_frame_id", default_value="odom"),` |
| 75 | `DeclareLaunchArgument("vo_frame_id", default_value="rgbd_odom"),` |
| 76 | `DeclareLaunchArgument("odometry", default_value="tf", choices=["tf", "topic", "rgbd"],` |
| 78 | `DeclareLaunchArgument("localization", default_value="false", choices=["true", "false"]),` |
| 79 | `DeclareLaunchArgument("initial_pose", default_value="", description="Optional RTAB-Map localization seed"),` |
| 80 | `DeclareLaunchArgument("database_path", default_value=str(default_db)),` |
| 81 | `DeclareLaunchArgument(` |
| 85 | `DeclareLaunchArgument("use_sim_time", default_value="false"),` |
| 86 | `DeclareLaunchArgument("gazebo_pose_prior", default_value="false", choices=["true", "false"]),` |
| 87 | `DeclareLaunchArgument(` |
| 91 | `DeclareLaunchArgument("approx_sync", default_value="true"),` |
| 92 | `DeclareLaunchArgument("qos", default_value="2", choices=["0", "1", "2"]),` |
| 93 | `DeclareLaunchArgument("rviz", default_value="false"),` |
| 94 | `OpaqueFunction(function=include_mapping, args=[share]),` |

## slam_simulation.launch.py

[Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam_simulation.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam_simulation.launch.py)

| Line | Source evidence |

|---:|---|

| 13 | `DeclareLaunchArgument,` |
| 14 | `IncludeLaunchDescription,` |
| 18 | `PythonLaunchDescriptionSource,` |
| 21 | `from launch.substitutions import LaunchConfiguration` |
| 68 | `dataset_root = LaunchConfiguration("dataset_root")` |
| 69 | `playback_rate = LaunchConfiguration("playback_rate")` |
| 70 | `start_delay = LaunchConfiguration("start_delay")` |
| 71 | `loop = LaunchConfiguration("loop")` |
| 72 | `rtabmap_viz = LaunchConfiguration("rtabmap_viz")` |
| 73 | `rviz = LaunchConfiguration("rviz")` |
| 74 | `database_path = LaunchConfiguration("database_path")` |
| 77 | `camera_tf = IncludeLaunchDescription(` |
| 78 | `PythonLaunchDescriptionSource(` |
| 88 | `mapping = IncludeLaunchDescription(` |
| 89 | `PythonLaunchDescriptionSource(` |
| 107 | `executable="rgbd_playback_node",` |
| 149 | `DeclareLaunchArgument(` |
| 155 | `DeclareLaunchArgument(` |
| 161 | `DeclareLaunchArgument(` |
| 167 | `DeclareLaunchArgument(` |
| 173 | `DeclareLaunchArgument(` |
| 179 | `DeclareLaunchArgument(` |
| 185 | `DeclareLaunchArgument(` |

## gazebo_rgbd_slam.launch.py

[Booster_T2/ros2_ws/src/booster_t2_slam/reference/gazebo_rgbd_slam.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/reference/gazebo_rgbd_slam.launch.py)

| Line | Source evidence |

|---:|---|

| 9 | `DeclareLaunchArgument,` |
| 10 | `IncludeLaunchDescription,` |
| 12 | `SetEnvironmentVariable,` |
| 15 | `from launch.launch_description_sources import PythonLaunchDescriptionSource` |
| 16 | `from launch.substitutions import LaunchConfiguration` |
| 19 | `use_sim_time = LaunchConfiguration("use_sim_time")` |
| 20 | `rviz = LaunchConfiguration("rviz")` |
| 21 | `rtabmap_viz = LaunchConfiguration("rtabmap_viz")` |
| 22 | `database_path = LaunchConfiguration("database_path")` |
| 23 | `rtabmap_args = LaunchConfiguration("rtabmap_args")` |
| 38 | `gazebo_launch = IncludeLaunchDescription(` |
| 39 | `PythonLaunchDescriptionSource(gazebo_launch_file),` |
| 44 | `rtabmap_launch = IncludeLaunchDescription(` |
| 45 | `PythonLaunchDescriptionSource(` |
| 128 | `SetEnvironmentVariable(` |
| 133 | `DeclareLaunchArgument(` |
| 139 | `DeclareLaunchArgument(` |
| 145 | `DeclareLaunchArgument(` |
| 151 | `DeclareLaunchArgument(` |
| 157 | `DeclareLaunchArgument(` |

## rgbd_odometry_test.launch.py

[Booster_T2/ros2_ws/src/booster_t2_slam/reference/rgbd_odometry_test.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/reference/rgbd_odometry_test.launch.py)

| Line | Source evidence |

|---:|---|

| 4 | `from launch.actions import DeclareLaunchArgument` |
| 5 | `from launch.substitutions import LaunchConfiguration` |
| 9 | `use_sim_time = LaunchConfiguration("use_sim_time")` |
| 12 | `DeclareLaunchArgument(` |
| 20 | `executable="rgbd_odometry",` |
| 44 | `remappings=[` |

## rtabmap_rgbd_mapping.launch.py

[Booster_T2/ros2_ws/src/booster_t2_slam/reference/rtabmap_rgbd_mapping.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/reference/rtabmap_rgbd_mapping.launch.py)

| Line | Source evidence |

|---:|---|

| 7 | `from launch.actions import DeclareLaunchArgument` |
| 8 | `from launch.actions import IncludeLaunchDescription` |
| 9 | `from launch.launch_description_sources import PythonLaunchDescriptionSource` |
| 10 | `from launch.substitutions import LaunchConfiguration` |
| 13 | `use_sim_time = LaunchConfiguration("use_sim_time")` |
| 14 | `rviz = LaunchConfiguration("rviz")` |
| 15 | `rtabmap_viz = LaunchConfiguration("rtabmap_viz")` |
| 27 | `rtabmap = IncludeLaunchDescription(` |
| 28 | `PythonLaunchDescriptionSource(official_launch),` |
| 81 | `DeclareLaunchArgument(` |
| 87 | `DeclareLaunchArgument(` |
| 93 | `DeclareLaunchArgument(` |

## Resolved native bridge target names

- **booster_t2_bridge_node** · [CMake declaration](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/CMakeLists.txt) line 81.
- **booster_t2_teleop_node** · [CMake declaration](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/CMakeLists.txt) line 146.
- **test_ros_teleop_core** · [CMake declaration](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/CMakeLists.txt) line 180.
- **booster_t2_actions_node** · [CMake declaration](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/CMakeLists.txt) line 217.
- **test_action_payloads** · [CMake declaration](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/CMakeLists.txt) line 223.
- **test_battery_relay** · [CMake declaration](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/CMakeLists.txt) line 227.
