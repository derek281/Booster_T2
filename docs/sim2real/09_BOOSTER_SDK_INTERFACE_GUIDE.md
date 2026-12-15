# Booster SDK interface guide

Booster's public C++ docs distinguish high-level RPC motion from native DDS feedback. The existing `booster_sdk_locomotion_backend.cpp` wraps the locomotion client and the ROS teleop node gates forwarding via readiness, enable, deadman, watchdog, limits and valid command conditions. The manufacturer interface and firmware revision must be verified before physical operation. [Booster C++ SDK overview](https://doc-dev.booster.tech/docs/developer-guide/cpp/sdk-overview/)

Native examples subscribe to `rt/low_state`, `rt/battery_state` and `rt/odometer_state`. The SDK guide also documents ROS-compatible DDS wire names `rt/tf`, `rt/odom`, `rt/imu/data` and `rt/joint_states`. Use the resolved ROS names and offered QoS observed on the actual firmware. The vendor odometer type is not interchangeable with ROS Odometry. [Booster ROS-like topics reference](https://doc-dev.booster.tech/docs/developer-guide/cpp/low-level-topics/ros-like-topics/)

The proposed Python mock has no SDK import. This avoids suggesting an unverified Python API or reproducing the existing C++ physical endpoint. Runtime feedback and stop verification are still required.
