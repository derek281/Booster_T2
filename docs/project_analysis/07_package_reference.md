# Package reference

[Complete project analysis](../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md)

## 7. Package reference

### 7.1 booster_interface

TODO: Package description

- Directory `Booster_T2/ros2_ws/src/booster_ros2_interface`. Manifest [Booster_T2/ros2_ws/src/booster_ros2_interface/package.xml](10_source_atlas/part_001.md#f-74fb3b6e90b828). Build type `ament_cmake`.
- Source languages and formats cmake, cpp, text, xml.
- Workspace dependencies none declared.
- External dependencies ament_cmake, rclcpp, rosidl_default_generators, rosidl_default_runtime.
- Executables interface, launch, or library package.
- Launch —.
- Configuration —.
- Topics/services/actions/TF in source no registrations indexed.
- Runtime mode, executable conditions, callback arguments and QoS appear in the registration and launch indexes below. Install the declared underlay dependencies and source the resulting overlay for the selected mode.

### 7.2 booster_msgs

ROS 2 definitions of the Booster SDK RPC envelope and audio capture types (wire-identical to libbooster_robotics_sdk.a)

- Directory `Booster_T2/ros2_ws/src/booster_sdk_msgs`. Manifest [Booster_T2/ros2_ws/src/booster_sdk_msgs/package.xml](10_source_atlas/part_001.md#f-4f2bdcedc3aacf). Build type `ament_cmake`.
- Source languages and formats cmake, text, xml.
- Workspace dependencies none declared.
- External dependencies ament_cmake, rosidl_default_generators, rosidl_default_runtime.
- Executables interface, launch, or library package.
- Launch —.
- Configuration —.
- Topics/services/actions/TF in source no registrations indexed.
- Runtime mode, executable conditions, callback arguments and QoS appear in the registration and launch indexes below. Install the declared underlay dependencies and source the resulting overlay for the selected mode.

### 7.3 booster_t2_bringup

Integrated Booster T2 bringup

- Directory `Booster_T2/ros2_ws/src/booster_t2_bringup`. Manifest [Booster_T2/ros2_ws/src/booster_t2_bringup/package.xml](10_source_atlas/part_001.md#f-740f24a74dedf8). Build type `ament_python`.
- Source languages and formats ini, python, xml.
- Workspace dependencies booster_t2_native_adapter, booster_t2_sim2real, booster_t2_slam.
- External dependencies ament_index_python, ament_python, launch, launch_ros.
- Executables interface, launch, or library package.
- Launch [Booster_T2/ros2_ws/src/booster_t2_bringup/launch/full_system.launch.py](10_source_atlas/part_001.md#f-b1c30a4853f325).
- Configuration —.
- Topics/services/actions/TF in source no registrations indexed.
- Runtime mode, executable conditions, callback arguments and QoS appear in the registration and launch indexes below. Install the declared underlay dependencies and source the resulting overlay for the selected mode.

### 7.4 booster_t2_native_adapter

Read-only Booster input diagnostics

- Directory `Booster_T2/ros2_ws/src/booster_t2_native_adapter`. Manifest [Booster_T2/ros2_ws/src/booster_t2_native_adapter/package.xml](10_source_atlas/part_001.md#f-0172b2042d5dbb). Build type `ament_python`.
- Source languages and formats ini, python, xml.
- Workspace dependencies none declared.
- External dependencies ament_python, diagnostic_msgs, rclpy, sensor_msgs, tf2_ros.
- Executables `input_monitor` (booster_t2_native_adapter.input_monitor:main).
- Launch —.
- Configuration —.
- Topics/services/actions/TF in source TransformListener 1, create_publisher 1, create_subscription 1, create_timer 1, declare_parameter 2.
- Runtime mode, executable conditions, callback arguments and QoS appear in the registration and launch indexes below. Install the declared underlay dependencies and source the resulting overlay for the selected mode.

### 7.5 booster_t2_perception

Booster T2 robot and offline perception

- Directory `Booster_T2/ros2_ws/src/booster_t2_perception`. Manifest [Booster_T2/ros2_ws/src/booster_t2_perception/package.xml](10_source_atlas/part_013.md#f-b4f0e5b37aa107). Build type `ament_python`.
- Source languages and formats ini, json, python, xml, yaml.
- Workspace dependencies none declared.
- External dependencies ament_copyright, ament_flake8, ament_index_python, ament_pep257, ament_python, cv_bridge, launch, launch_ros, message_filters, python3-numpy, python3-opencv, python3-pil.imagetk, python3-pytest, python3-tk, rclpy, rqt_image_view, sensor_msgs, std_msgs, std_srvs.
- Executables `yolo_node` (booster_t2_perception.yolo_node:main), `fake_camera_node` (booster_t2_perception.fake_camera_node:main), `extended_camera_node` (booster_t2_perception.extended_camera_node:main), `opencv_perception_node` (booster_t2_perception.opencv_perception_node:main), `ocr_node` (booster_t2_perception.ocr_node:main), `image_sequence_camera_node` (booster_t2_perception.image_sequence_camera_node:main), `image_debug_node` (booster_t2_perception.image_debug_node:main), `face_detector_node` (booster_t2_perception.face_detector_node:main), `face_recognition_node` (booster_t2_perception.face_recognition_node:main), `human_pose_node` (booster_t2_perception.human_pose_node:main), `fastener_perception_node` (booster_t2_perception.fastener_perception_node:main), `object_detection_node` (booster_t2_perception.object_detection_node:main), `yolo_segmentation_node` (booster_t2_perception.yolo_segmentation_node:main), `perception_fusion_node` (booster_t2_perception.perception_fusion_node:main), `perception_runtime_manager_node` (booster_t2_perception.perception_runtime_manager_node:main), `debug_image_saver_node` (booster_t2_perception.debug_image_saver_node:main), `objects_json_saver_node` (booster_t2_perception.objects_json_saver_node:main), `save_segmentation_image_once` (booster_t2_perception.save_segmentation_image_once:main).
- Launch [Booster_T2/ros2_ws/src/booster_t2_perception/launch/combined_perception.launch.py](10_source_atlas/part_004.md#f-f105af5b363658), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/face_detector.launch.py](10_source_atlas/part_004.md#f-dae915a4421b2f), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/face_recognition.launch.py](10_source_atlas/part_004.md#f-793c948038745c), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/face_video_demo.launch.py](10_source_atlas/part_004.md#f-c68e358d6c7478), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/fake_camera.launch.py](10_source_atlas/part_004.md#f-9c0b10886cd9fb), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/fake_camera_debug.launch.py](10_source_atlas/part_004.md#f-13e52aa2aab0b6), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/fake_camera_object_detection.launch.py](10_source_atlas/part_004.md#f-98566ddf439ed0), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/fastener_perception.launch.py](10_source_atlas/part_004.md#f-0db85cb953607d), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/human_pose.launch.py](10_source_atlas/part_004.md#f-871a9ae0997856), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/image_debug.launch.py](10_source_atlas/part_004.md#f-3d9d6403048e53), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/object_detection.launch.py](10_source_atlas/part_004.md#f-aa5f20674cc1cc), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/ocr_perception.launch.py](10_source_atlas/part_004.md#f-e0fccce118753b), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/yolo_perception.launch.py](10_source_atlas/part_004.md#f-f834af64f6229a).
- Configuration [Booster_T2/ros2_ws/src/booster_t2_perception/config/camera.yaml](10_source_atlas/part_004.md#f-b3c88a5ec7a0ed), [Booster_T2/ros2_ws/src/booster_t2_perception/config/face_detector.yaml](10_source_atlas/part_004.md#f-ef84bb336b7d19), [Booster_T2/ros2_ws/src/booster_t2_perception/config/fake_camera.yaml](10_source_atlas/part_004.md#f-67ad67e922681f), [Booster_T2/ros2_ws/src/booster_t2_perception/config/image_debug.yaml](10_source_atlas/part_004.md#f-786a4bf6cc53a4), [Booster_T2/ros2_ws/src/booster_t2_perception/config/object_detection.yaml](10_source_atlas/part_004.md#f-6bbe703ef689fb), [Booster_T2/ros2_ws/src/booster_t2_perception/config/ocr.yaml](10_source_atlas/part_004.md#f-f146850ffad36c), [Booster_T2/ros2_ws/src/booster_t2_perception/config/yolo.yaml](10_source_atlas/part_004.md#f-457371df28088c).
- Topics/services/actions/TF in source create_publisher 23, create_service 3, create_subscription 18, create_timer 1, declare_parameter 97.
- Runtime mode, executable conditions, callback arguments and QoS appear in the registration and launch indexes below. Install the declared underlay dependencies and source the resulting overlay for the selected mode.

### 7.6 booster_t2_retarget

CMU BVH action browser and motion preview for Booster T2

- Directory `Booster_T2/ros2_ws/src/booster_t2_retarget`. Manifest [Booster_T2/ros2_ws/src/booster_t2_retarget/package.xml](10_source_atlas/part_013.md#f-ac2141e2456bf6). Build type `ament_python`.
- Source languages and formats ini, python, xml.
- Workspace dependencies booster_t2_perception.
- External dependencies ament_python, cv_bridge, launch, launch_ros, python3-numpy, python3-pil.imagetk, python3-scipy, python3-tk, rclpy, sensor_msgs, std_msgs.
- Executables `bvh_retarget_node` (booster_t2_retarget.bvh_retarget_node:main), `live_pose_viewer` (booster_t2_retarget.live_pose_viewer:main).
- Launch [Booster_T2/ros2_ws/src/booster_t2_retarget/launch/bvh_retarget.launch.py](10_source_atlas/part_013.md#f-20bab7b66c6aae), [Booster_T2/ros2_ws/src/booster_t2_retarget/launch/human_pose_mujoco.launch.py](10_source_atlas/part_013.md#f-aafb3d30a808d7).
- Configuration —.
- Topics/services/actions/TF in source create_publisher 1, create_subscription 2, create_timer 1, declare_parameter 10.
- Runtime mode, executable conditions, callback arguments and QoS appear in the registration and launch indexes below. Install the declared underlay dependencies and source the resulting overlay for the selected mode.

### 7.7 booster_t2_ros_bridge

Read-only ROS 2 bridge for the Booster T2 application wrapper.

- Directory `Booster_T2/ros2_ws/src/booster_t2_ros_bridge`. Manifest [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/package.xml](10_source_atlas/part_014.md#f-061bb76ab5d281). Build type `
      ament_cmake
    `.
- Source languages and formats cmake, cpp, python, xml.
- Workspace dependencies booster_interface.
- External dependencies 
    ament_cmake
  , 
    geometry_msgs
  , 
    launch
  , 
    launch_ros
  , 
    rclcpp
  , 
    std_msgs
  , 
    std_srvs
  , sensor_msgs.
- Executables `booster_t2_bridge_node` (CMake target), `booster_t2_teleop_node` (CMake target), `test_ros_teleop_core` (CMake target), `booster_t2_actions_node` (CMake target), `test_action_payloads` (CMake target), `test_battery_relay` (CMake target).
- Launch [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/launch/booster_t2_bridge.launch.py](10_source_atlas/part_014.md#f-ab7dcaba3e372d), [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/launch/booster_t2_teleop.launch.py](10_source_atlas/part_014.md#f-f46f1032d68a24).
- Configuration —.
- Topics/services/actions/TF in source create_publisher 1, create_service 1, declare_parameter 9.
- Runtime mode, executable conditions, callback arguments and QoS appear in the registration and launch indexes below. Install the declared underlay dependencies and source the resulting overlay for the selected mode.

### 7.8 booster_t2_sim2real

Motion recording and stationary RGB-D capture

- Directory `Booster_T2/ros2_ws/src/booster_t2_sim2real`. Manifest [Booster_T2/ros2_ws/src/booster_t2_sim2real/package.xml](10_source_atlas/part_014.md#f-b33fffa0e89400). Build type `ament_python`.
- Source languages and formats ini, python, xml.
- Workspace dependencies none declared.
- External dependencies ament_python, rclpy, sensor_msgs, std_msgs, std_srvs.
- Executables `capture` (booster_t2_sim2real.capture:main), `stationary_scan` (booster_t2_sim2real.stationary_scan:main).
- Launch —.
- Configuration —.
- Topics/services/actions/TF in source create_publisher 4, create_service 3, create_subscription 3, create_timer 2, declare_parameter 5.
- Runtime mode, executable conditions, callback arguments and QoS appear in the registration and launch indexes below. Install the declared underlay dependencies and source the resulting overlay for the selected mode.

### 7.9 booster_t2_slam

Booster T2 RGB-D Visual SLAM

- Directory `Booster_T2/ros2_ws/src/booster_t2_slam`. Manifest [Booster_T2/ros2_ws/src/booster_t2_slam/package.xml](10_source_atlas/part_016.md#f-1ba25e96bb5474). Build type `ament_python`.
- Source languages and formats ini, python, xml, yaml.
- Workspace dependencies none declared.
- External dependencies action_msgs, ament_index_python, ament_python, cv_bridge, geometry_msgs, launch, launch_ros, nav2_lifecycle_manager, nav2_msgs, nav2_navfn_planner, nav2_planner, nav_msgs, python3-numpy, python3-opencv, python3-scipy, python3-tk, python3-yaml, rclpy, robot_state_publisher, ros_gz_bridge, ros_gz_interfaces, ros_gz_sim, rosgraph_msgs, rtabmap_launch, rtabmap_msgs, rtabmap_odom, rtabmap_slam, rtabmap_sync, rtabmap_util, rtabmap_viz, rviz2, sensor_msgs, sensor_msgs_py, std_msgs, std_srvs, tf2_msgs, tf2_ros.
- Executables `physical_frontier` (booster_t2_slam.physical_frontier:main), `autonomy_permit` (booster_t2_slam.autonomy_permit:main), `sim_cart_pose` (booster_t2_slam.sim_cart_pose:main), `cart_keyboard` (booster_t2_slam.cart_keyboard:main), `validate_slam` (booster_t2_slam.validate_slam:main), `benchmark_slam` (booster_t2_slam.benchmark_slam:main), `gazebo_camera_route` (booster_t2_slam.gazebo_camera_route:main), `gazebo_corridor_mission` (booster_t2_slam.gazebo_corridor_mission:main), `gazebo_corridor_odometry` (booster_t2_slam.gazebo_corridor_odometry:main), `gazebo_path_follower` (booster_t2_slam.gazebo_path_follower:main), `corridor_apriltags` (booster_t2_slam.corridor_apriltags:main), `rgbd_navigation_goal` (booster_t2_slam.rgbd_navigation_goal:main), `rgbd_playback_node` (booster_t2_slam.rgbd_playback_node:main).
- Launch [Booster_T2/ros2_ws/src/booster_t2_slam/launch/camera_tf.launch.py](10_source_atlas/part_015.md#f-59f27621275924), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_corridor.launch.py](10_source_atlas/part_016.md#f-7681604cc3607f), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_rgbd_mapping.launch.py](10_source_atlas/part_016.md#f-e98706b933c47e), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py](10_source_atlas/part_016.md#f-63e03bf2b6dbae), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_navigation_preview.launch.py](10_source_atlas/part_016.md#f-1771fecb1e0bf9), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_robot.launch.py](10_source_atlas/part_016.md#f-10e859555ab1c9), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py](10_source_atlas/part_016.md#f-8942c0cf4469fc), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_navigation.launch.py](10_source_atlas/part_016.md#f-7a98e7cead08cc), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_odometry.launch.py](10_source_atlas/part_016.md#f-97ac66d7bac17e), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/simulation.launch.py](10_source_atlas/part_016.md#f-5953dae5c4a8a2), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py](10_source_atlas/part_016.md#f-30a8576839ff4e), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam_simulation.launch.py](10_source_atlas/part_016.md#f-d3f4ca0512075d), [Booster_T2/ros2_ws/src/booster_t2_slam/reference/gazebo_rgbd_slam.launch.py](10_source_atlas/part_016.md#f-5eeda27ce3aef4), [Booster_T2/ros2_ws/src/booster_t2_slam/reference/rgbd_odometry_test.launch.py](10_source_atlas/part_016.md#f-1c549e9217f03d), [Booster_T2/ros2_ws/src/booster_t2_slam/reference/rtabmap_rgbd_mapping.launch.py](10_source_atlas/part_016.md#f-5343c625c91f11).
- Configuration [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_corridor.config](10_source_atlas/part_015.md#f-506ad7939b0c27), [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_corridor.rviz](10_source_atlas/part_015.md#f-2e49cb6f394e72), [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_corridor_navigation.yaml](10_source_atlas/part_015.md#f-b99c5dd7cb0051), [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_corridor_survey.yaml](10_source_atlas/part_015.md#f-3686d74b8cdfa3), [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_head.urdf](10_source_atlas/part_015.md#f-c05d68718460f8), [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_rgbd.rviz](10_source_atlas/part_015.md#f-51ea4662c2019c), [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_rgbd_bridge.yaml](10_source_atlas/part_015.md#f-671a77059e065b), [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_room.config](10_source_atlas/part_015.md#f-51d516e0775b33), [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_t2_walk.rviz](10_source_atlas/part_015.md#f-a27f092f8ea099), [Booster_T2/ros2_ws/src/booster_t2_slam/config/physical_navigation.rviz](10_source_atlas/part_015.md#f-9ca4f0e266e84f), [Booster_T2/ros2_ws/src/booster_t2_slam/config/rgbd_navigation.yaml](10_source_atlas/part_015.md#f-a16fb98559635a), [Booster_T2/ros2_ws/src/booster_t2_slam/config/slam.rviz](10_source_atlas/part_015.md#f-76e33b594f00ce).
- Topics/services/actions/TF in source ActionClient 1, TransformBroadcaster 2, TransformListener 5, create_client 2, create_publisher 19, create_service 2, create_subscription 22, create_timer 5, declare_parameter 26.
- Runtime mode, executable conditions, callback arguments and QoS appear in the registration and launch indexes below. Install the declared underlay dependencies and source the resulting overlay for the selected mode.

### 7.10 Declared package dependency diagram

```mermaid
flowchart LR
    booster_interface["booster_interface"]
    booster_msgs["booster_msgs"]
    booster_t2_bringup["booster_t2_bringup"]
    booster_t2_native_adapter["booster_t2_native_adapter"]
    booster_t2_perception["booster_t2_perception"]
    booster_t2_retarget["booster_t2_retarget"]
    booster_t2_ros_bridge["booster_t2_ros_bridge"]
    booster_t2_sim2real["booster_t2_sim2real"]
    booster_t2_slam["booster_t2_slam"]
    booster_t2_bringup --> booster_t2_native_adapter
    booster_t2_bringup --> booster_t2_sim2real
    booster_t2_bringup --> booster_t2_slam
    booster_t2_retarget --> booster_t2_perception
    booster_t2_ros_bridge --> booster_interface
```

