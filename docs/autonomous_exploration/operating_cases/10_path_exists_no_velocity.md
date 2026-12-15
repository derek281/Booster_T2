# Case 10 · Path exists, no velocity

## Expected behavior

Planner-only Nav2 publishes a path with no controller. Physical preview publishes a preview Twist separately.

## Running component and callback evidence

[rgbd_navigation_goal.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_navigation_goal.py) · See the node, inputs and outputs in the linked endpoint and source chapters.

## Diagnosis

Inspect path topic and actual velocity publisher count. The [command reference](../31_COMPLETE_COMMAND_REFERENCE.md) identifies verified inspection commands.

## Additional work

Add a controller and verified output contract only if selecting Nav2 execution.

[Related chapter](../16_VELOCITY_COMMAND_BRIDGE.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
