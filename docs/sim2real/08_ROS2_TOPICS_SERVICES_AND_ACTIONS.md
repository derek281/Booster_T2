# ROS topics, services and actions

| Node | Interface and direction | Type and handling |
| --- | --- | --- |
| sim2real_motion_capture | configured joint_topic, default /joint_states, in | JointState with sensor-data QoS; observe validates shape and positive header stamp |
| sim2real_motion_capture | /sim2real/motion_status, /sim2real/preview/joint_states, out | String and JointState, depth 10; preview is timed by tick |
| sim2real_motion_capture | /sim2real/start_recording, /save_recording, /preview, /cancel under /sim2real | std_srvs/Trigger; responses use success and message |
| simulated_stationary_scan | /joint_states and /boostercamera/head/rgb, /depth, /rgb/camera_info under the head prefix, in | Sensor-data QoS; yaw and receive/source times drive readiness |
| simulated_stationary_scan | /slam_validation/head/aa_head_yaw_joint, /auto_scan/status, out | Float64 and String; simulation-only command and progress |
| simulated_stationary_scan | /auto_scan/start and /auto_scan/cancel | std_srvs/Trigger |
| WalkIO | /booster_t2/mujoco/cmd_vel in and /booster_t2/mujoco/odom out | Twist and Odometry; simulator graph |
| physical_frontier | /rtabmap/map, configured depth, map-to-base TF, permit in | Preview route/status and optional C++ bridge input only on separately armed launch |

No ROS action is registered by capture.py or stationary_scan.py. Nav2's separate route-preview client uses ComputePathToPose in the SLAM package. Native Booster RPC and ROS actions/services are distinct protocols. Simulated yaw rotation and recording are independent. A topic list is evidence of discovery only.
