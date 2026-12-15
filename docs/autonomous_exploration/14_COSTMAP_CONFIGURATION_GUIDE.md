# Costmap Configuration Guide

The checked-in plan-only configuration uses map, base_footprint, /rtabmap/map, a static layer and inflation. The modeled radius is .25 m, inflation radius .45 m and cost_scaling_factor 3.0. The physical BFS path does its own clearance and never consumes this costmap. A future local costmap needs a footprint, a measured sensor source, marking/clearing behavior, and timely transforms. Check a turn and the swept volume, not only position along a straight path. [Nav2 footprint configuration](https://docs.nav2.org/rolling/configuration_and_development/first_time_robot_setup_guide/footprint/setup_footprint/)

[rgbd_navigation.yaml](../../Booster_T2/ros2_ws/src/booster_t2_slam/config/rgbd_navigation.yaml) · [gazebo_corridor_navigation.yaml](../../Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_corridor_navigation.yaml)

[Start here](00_START_HERE.md)
