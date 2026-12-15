# Case 6 · Map and TF available, Nav2 inactive

## Expected behavior

Custom PhysicalFrontier can preview using BFS; separate planner action is unavailable.

## Running component and callback evidence

[rgbd_navigation_goal.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_navigation_goal.py) · See the node, inputs and outputs in the linked endpoint and source chapters.

## Diagnosis

Discover planner lifecycle and action names. The [command reference](../31_COMPLETE_COMMAND_REFERENCE.md) identifies verified inspection commands.

## Additional work

Use the intended preview path and avoid inferring Nav2 execution from BFS output.

[Related chapter](../13_NAV2_CONFIGURATION_GUIDE.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
