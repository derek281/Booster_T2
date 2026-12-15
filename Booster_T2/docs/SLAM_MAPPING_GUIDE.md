# Integrated RGB-D mapping

Use integrated SIM to launch Gazebo, camera bridges, TF and RTAB-Map on one
ROS domain. The default cart uses stamped Gazebo pose with articulated head
TF. RViz receives the occupancy grid and accumulated cloud. Set
`database_path:=/absolute/path.db`, stop with Ctrl+C and wait for RTAB-Map
to flush. Existing mapping and localization procedures are in the
[SLAM package guide](../ros2_ws/src/booster_t2_slam/README.md).

For a physical sensor graph, use SHADOW with the measured RGB-D topics and
frames. Start with the [input troubleshooting procedure](TROUBLESHOOTING.md).
