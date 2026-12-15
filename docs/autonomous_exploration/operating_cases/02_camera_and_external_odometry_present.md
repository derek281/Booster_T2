# Case 2 · Camera and external odometry present

## Expected behavior

SLAM can receive camera inputs with the selected external pose, subject to calibration and timestamp compatibility.

## Running component and callback evidence

[slam.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py) · See the node, inputs and outputs in the linked endpoint and source chapters.

## Diagnosis

Inspect CameraInfo, /odom type and TF edge ownership. The [command reference](../31_COMPLETE_COMMAND_REFERENCE.md) identifies verified inspection commands.

## Additional work

Select verified tf or topic mode in the separate SLAM launch.

[Related chapter](../07_SLAM_INTEGRATION_GUIDE.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
