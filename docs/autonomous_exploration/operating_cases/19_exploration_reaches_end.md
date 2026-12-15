# Case 19 · Exploration reaches end

## Expected behavior

No reachable frontier is reported but the timer keeps reevaluating. No proof of complete coverage or auto save follows.

## Running component and callback evidence

[physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · See the node, inputs and outputs in the linked endpoint and source chapters.

## Diagnosis

Inspect coverage trend, map freshness and inaccessible regions. The [command reference](../31_COMPLETE_COMMAND_REFERENCE.md) identifies verified inspection commands.

## Additional work

Add explicit complete/incomplete terminal reason and map persistence.

[Related chapter](../25_EXPLORATION_COMPLETION_AND_MAP_SAVING.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
