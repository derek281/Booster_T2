# Case 15 · SDK communication loss

## Expected behavior

Downstream robot result is unknown even if ROS Twist continues. Bridge status/SDK trace and robot-side stop telemetry are needed.

## Running component and callback evidence

[booster_sdk_locomotion_backend.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_sdk_locomotion_backend.cpp) · See the node, inputs and outputs in the linked endpoint and source chapters.

## Diagnosis

Inspect bridge readiness and vendor communication evidence passively. The [command reference](../31_COMPLETE_COMMAND_REFERENCE.md) identifies verified inspection commands.

## Additional work

Validate firmware stop behavior on link loss before physical acceptance.

[Related chapter](../15_BOOSTER_SDK_LOCOMOTION_INTERFACE.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
