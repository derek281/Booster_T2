# Case 7 · Nav2 active, no frontier

## Expected behavior

The planner server does not detect frontiers; frontier detection belongs to the separate algorithm.

## Running component and callback evidence

[frontier_route.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py) · See the node, inputs and outputs in the linked endpoint and source chapters.

## Diagnosis

Check observed free, unknown and clearance masks. The [command reference](../31_COMPLETE_COMMAND_REFERENCE.md) identifies verified inspection commands.

## Additional work

Publish reason counters differentiating unknown absent, blocked approach and stale inputs.

[Related chapter](../09_FRONTIER_DETECTION_ALGORITHM.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
