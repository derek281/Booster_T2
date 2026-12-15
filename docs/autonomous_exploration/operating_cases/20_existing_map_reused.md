# Case 20 · Existing map reused

## Expected behavior

RTAB-Map selects database and mapping or localization mode. A reused map does not carry prior exploration mission state.

## Running component and callback evidence

[slam.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py) · See the node, inputs and outputs in the linked endpoint and source chapters.

## Diagnosis

Inspect database ownership, selected profile and pose convergence. The [command reference](../31_COMPLETE_COMMAND_REFERENCE.md) identifies verified inspection commands.

## Additional work

Persist mission identity separately from map data.

[Related chapter](../25_EXPLORATION_COMPLETION_AND_MAP_SAVING.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
