# Case 17 · Reconnect after failure

## Expected behavior

Discovery may recover independently of pose, map and authorization. Existing code has no explicit latched reconnect policy.

## Running component and callback evidence

[physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · See the node, inputs and outputs in the linked endpoint and source chapters.

## Diagnosis

Inspect new publisher identity and time continuity. The [command reference](../31_COMPLETE_COMMAND_REFERENCE.md) identifies verified inspection commands.

## Additional work

Require a new permit session, map/TF reacquisition and operator acknowledgement.

[Related chapter](../27_ADDITIONAL_CODE_IMPLEMENTATION_GUIDE.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
