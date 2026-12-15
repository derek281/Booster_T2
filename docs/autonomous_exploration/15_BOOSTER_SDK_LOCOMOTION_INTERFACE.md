# Booster Sdk Locomotion Interface

The fitted teleop node registers a wrapper locomotion backend. Locomotion uses the checked-in B1LocoClient MoveCommand method with vx, vy and vyaw; the separate stop implementation calls Move with all zeros and checks the return code. ChannelFactory initialization uses a configurable SDK DDS domain/interface. A ROS domain can differ from the SDK domain. Project relay topics and firmware topics have distinct provenance.

SDK request acceptance is separate from the firmware executing it. Confirm the exact firmware compatibility, installed SDK build/ABI and agreed operating mode before interpreting return codes as hardware results. The constructor defaults sdk_backend_enabled and physical_execution_enabled to false. [Official Booster Robotics SDK](https://github.com/BoosterRobotics/booster_robotics_sdk)

[booster_sdk_locomotion_backend.cpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_sdk_locomotion_backend.cpp) · [booster_t2_teleop_node.cpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) · [b1_loco_client.hpp](../../Booster_T2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp)

[Start here](00_START_HERE.md)
