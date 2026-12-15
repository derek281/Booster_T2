# Case 8 · Frontiers exist but unreachable

## Expected behavior

BFS only expands the connected safe region. Mask candidates elsewhere do not produce a route.

## Running component and callback evidence

[frontier_route.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py) · See the node, inputs and outputs in the linked endpoint and source chapters.

## Diagnosis

View map and coverage and compare obstacle inflation around the start. The [command reference](../31_COMPLETE_COMMAND_REFERENCE.md) identifies verified inspection commands.

## Additional work

Record failed regions and reasoned backoff instead of selecting unknown cells.

[Related chapter](../10_FRONTIER_SELECTION_ALGORITHM.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
