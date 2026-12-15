# SDK, hardware and command gates

[Complete project analysis](../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md)

## 5. SDK, hardware and command gates

`tools/booster_real_readonly_probe.cpp:252–261` registers native DDS readers for
`rt/low_state`, `rt/battery_state`, and the SDK constant
`kTopicOdometerState`. The header
`sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp:36`
resolves the latter to `rt/odometer_state`. They use SDK message types and
do not establish ROS `/odom`, `/joint_states` or `/imu/data` on every robot.
The SDK network interface and domain initialize vendor communication
separately from the ROS discovery domain. ROS messages, DDS callbacks and
vendor RPC replies have different source and error-handling paths.

The physical frontier timer checks fresh map and TF, picks a reachable
known-free route, and computes bounded forward and yaw requests. Physical
delivery also requires a fresh permit, clear live depth, command ownership,
and a separately armed SDK bridge. `booster_t2_teleop_node.cpp` checks
execution request, deadman, SDK readiness, finite data and watchdog before
dispatching via the high-level backend. Release, watchdog and zero requests
are application behavior, while the manufacturer's stop procedure remains a
separate physical safety mechanism.

