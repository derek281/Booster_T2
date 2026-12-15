# RGB-D SLAM · Package Summary

Estimate where the camera moved and assemble observations into a reusable map.

Launch selects the input topics, time and odometry mode. An included RTAB-Map launch starts synchronization, mapping and optional visual odometry.

An aligned depth pixel projects into meters using its focal lengths and principal point. Transform the point at the image stamp before accumulating it; graph optimization can revise previous poses.

The physical launch expects firmware camera streams and a matching frame chain. The cart preset can inject a Gazebo-derived pose prior, which changes how mapping error should be interpreted.

Read these in order: [slam.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py) · [rgbd_mapping.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py) · [sim_cart_pose.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/sim_cart_pose.py) · [validate_slam.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/validate_slam.py). Begin with the startup profile and follow the corresponding callback in the chosen runtime.

[Course index](../00_START_HERE.md)
