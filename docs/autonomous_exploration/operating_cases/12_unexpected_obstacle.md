# Case 12 · Unexpected obstacle

## Expected behavior

Grid changes may invalidate a segment; sampled close depth disables physical forwarding, while a preview remains illustrative.

## Running component and callback evidence

[physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · See the node, inputs and outputs in the linked endpoint and source chapters.

## Diagnosis

Observe depth freshness, route and gate state; diagnose clearance and FOV. The [command reference](../31_COMPLETE_COMMAND_REFERENCE.md) identifies verified inspection commands.

## Additional work

Add verified sensing for low, lateral, transparent and negative obstacles.

[Related chapter](../12_LOCAL_NAVIGATION_AND_OBSTACLE_AVOIDANCE.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
