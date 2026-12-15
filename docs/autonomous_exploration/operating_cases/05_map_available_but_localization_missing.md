# Case 5 · Map available but localization missing

## Expected behavior

map_received may publish area, tick blocks when map-to-base is missing or stale.

## Running component and callback evidence

[physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · See the node, inputs and outputs in the linked endpoint and source chapters.

## Diagnosis

Inspect frame IDs and tf2_echo. The [command reference](../31_COMPLETE_COMMAND_REFERENCE.md) identifies verified inspection commands.

## Additional work

Ensure one TF authority per edge and use synchronized clocks.

[Related chapter](../17_TF_AND_ODOMETRY_REQUIREMENTS.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
