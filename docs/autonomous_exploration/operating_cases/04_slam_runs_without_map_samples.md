# Case 4 · SLAM runs without map samples

## Expected behavior

map_received is idle and timer reports waiting for fresh occupancy map.

## Running component and callback evidence

[physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · See the node, inputs and outputs in the linked endpoint and source chapters.

## Diagnosis

Use topic info -v to check publisher/QoS, then inspect images, TF and RTAB-Map logs. The [command reference](../31_COMPLETE_COMMAND_REFERENCE.md) identifies verified inspection commands.

## Additional work

Correct the first upstream loss rather than changing frontier detection.

[Related chapter](../07_SLAM_INTEGRATION_GUIDE.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
