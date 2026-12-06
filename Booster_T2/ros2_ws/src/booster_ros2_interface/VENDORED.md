# Vendored: booster_ros2_interface

Official Booster Robotics ROS 2 interface package (`booster_interface`), copied unmodified from

- repository: https://github.com/BoosterRobotics/booster_robotics_sdk_ros2
- commit: 5f9182e1a1b704f65e0065c83a3b6be2d066f3b3 (2025-11-14)
- path: booster_ros2_interface/

Why it is here: the Booster T2 publishes its state over DDS using these exact types
(`booster_interface::msg::dds_::*_` in libbooster_robotics_sdk.a), so ROS 2 nodes on this
workstation can read `/low_state`, `/robot_states`, `/odometer_state` and `/fall_down`
directly. The dashboard only subscribes read-only. It never uses LowCmd, MotorCmd or
`/joint_ctrl`.

Do not edit files here. To update, re-copy from upstream and change the commit above.
Upstream package.xml declares the licence as "TODO".

## Local patch

`msg/Subtitle.msg` upstream uses C++ syntax (`string text;  // comment`), which ROS 2 Humble's
rosidl parser rejects, so the package does not build as published. The only change made here:
trailing `;` removed and `//` comments turned into `#` comments. Field names, types and order are
unchanged, so the wire format is identical.
