# Case 1 · Robot connected without project nodes

## Expected behavior

Firmware-only graph. No project callbacks or project map/status are expected.

## Running component and callback evidence

[physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · See the node, inputs and outputs in the linked endpoint and source chapters.

## Diagnosis

Inspect addresses and typed topic list; compare original sensor producers with deployment assumptions. The [command reference](../31_COMPLETE_COMMAND_REFERENCE.md) identifies verified inspection commands.

## Additional work

Start passive sensor verification before adding SLAM.

[Related chapter](../21_PHYSICAL_ROBOT_INTEGRATION_GUIDE.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
