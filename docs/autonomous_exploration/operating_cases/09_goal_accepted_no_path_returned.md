# Case 9 · Goal accepted, no path returned

## Expected behavior

Action acceptance does not mean computation succeeds. Adapter warns on unsuccessful result.

## Running component and callback evidence

[rgbd_navigation_goal.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_navigation_goal.py) · See the node, inputs and outputs in the linked endpoint and source chapters.

## Diagnosis

Inspect result logs, goal frame, costmap and planner lifecycle. The [command reference](../31_COMPLETE_COMMAND_REFERENCE.md) identifies verified inspection commands.

## Additional work

Expose path computation reason and cancellation separately.

[Related chapter](../13_NAV2_CONFIGURATION_GUIDE.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
