# Case 11 · Velocity present but physical forwarding absent

## Expected behavior

Preview Twist can coexist with no physical publisher. Bridge may remain dry run, unready or disarmed.

## Running component and callback evidence

[booster_t2_teleop_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) · See the node, inputs and outputs in the linked endpoint and source chapters.

## Diagnosis

Inspect teleop topic producers and read the bridge status. The [command reference](../31_COMPLETE_COMMAND_REFERENCE.md) identifies verified inspection commands.

## Additional work

Keep preview output separated; establish firmware and authorization contract first.

[Related chapter](../15_BOOSTER_SDK_LOCOMOTION_INTERFACE.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
