# Case 3 · Camera present without usable odometry

## Expected behavior

Default TF-driven SLAM can wait for pose; map output is conditional.

## Running component and callback evidence

[slam.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py) · See the node, inputs and outputs in the linked endpoint and source chapters.

## Diagnosis

Check map-to-base and odom-to-base TF; compare image and pose stamps. The [command reference](../31_COMPLETE_COMMAND_REFERENCE.md) identifies verified inspection commands.

## Additional work

Evaluate explicit RGB-D odometry in passive mode. No fabricated TF.

[Related chapter](../17_TF_AND_ODOMETRY_REQUIREMENTS.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
