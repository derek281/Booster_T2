# Case 18 · Operator cancels

## Expected behavior

Cancel clears route and permit, publishes empty path, reports cancelled and requests zero through send.

## Running component and callback evidence

[physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · See the node, inputs and outputs in the linked endpoint and source chapters.

## Diagnosis

Use isolated preview Trigger and observe ordered status/path/zero output. The [command reference](../31_COMPLETE_COMMAND_REFERENCE.md) identifies verified inspection commands.

## Additional work

Add stronger ownership acknowledgement and integration tests for the separate bridge.

[Related chapter](../31_COMPLETE_COMMAND_REFERENCE.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
