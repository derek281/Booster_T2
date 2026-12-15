# ROS 2 interface reference

Inspect the active graph before relying on deployment defaults. The table below lists project-backed names. It distinguishes native robot state from software outputs.

| Name | Type | Use |
|---|---|---|
| /low_state and /robot_states | Vendor ROS interface types | Physical robot adapter state |
| /boostercamera/head/rgb and /boostercamera/head/depth | sensor_msgs/msg/Image | Simulation camera inputs and common project defaults |
| /booster_t2/gazebo/joint_states | sensor_msgs/msg/JointState | Virtual robot joint position display, simulation-ROS only |
| /auto_scan/status | std_msgs/msg/String | Simulated stationary scan report from existing sim2real node |
| /ocr/results | std_msgs/msg/String with OCR JSON | Read-only OCR detections |
| /booster_t2/autonomy/status, /observed_area_m2, /path | String, Float64 and Path under same prefix | Physical frontier monitor inputs |
| /booster_t2/teleop/cmd_vel, /deadman, /execute_enable | Twist and Bool | Existing gated bridge only; monitoring doesn't publish |
| /booster_t2/actions/rpc | Existing Robot SDK ROS bridge service | Used only in deliberately configured guarded runtime |

Check the same DDS domain with ros2 topic list -t. Then use ros2 topic info TOPIC -v for producers and QoS and ros2 topic echo TOPIC --once for a sample. Compare the firmware's SDK DDS and ROS domains independently. A discovered topic does not prove the source transmitted a sample.

[Complete guide](BOOSTER_T2_COMPLETE_DASHBOARD_GUIDE.md)
