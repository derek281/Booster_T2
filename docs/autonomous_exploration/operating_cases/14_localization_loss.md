# Case 14 · Localization loss

## Expected behavior

tick reports absent or stale TF and suppresses output. Last route display may linger.

## Running component and callback evidence

[physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · See the node, inputs and outputs in the linked endpoint and source chapters.

## Diagnosis

Run TF inspection and compare ROS stamp windows. The [command reference](../31_COMPLETE_COMMAND_REFERENCE.md) identifies verified inspection commands.

## Additional work

Invalidate retained path and latch loss in planned status redesign.

[Related chapter](../17_TF_AND_ODOMETRY_REQUIREMENTS.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
