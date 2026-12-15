# Case 21 · Dashboard, SLAM, perception and exploration concurrently

## Expected behavior

Processes share compute, network and possibly topic names. A dashboard can compete on teleop even when showing only monitoring.

## Running component and callback evidence

[physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · See the node, inputs and outputs in the linked endpoint and source chapters.

## Diagnosis

Measure topic rate, TF delay, processing load, ownership and source identity. The [command reference](../31_COMPLETE_COMMAND_REFERENCE.md) identifies verified inspection commands.

## Additional work

Set resource acceptance budgets and separate monitoring from motion ownership.

[Related chapter](../24_DASHBOARD_INTEGRATION_GUIDE.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
