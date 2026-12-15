# Velocity Command Bridge

The complete boundary is map and TF → desired Twist → preview publication → optional physical topic → bridge decision → wrapper → official SDK. The local send method checks the publisher count, sends a zero Twist when relinquishing motion, and tracks whether it owns active output. ROS discovery can be delayed, so a count is weaker than an explicit arbiter. On a duplicate publisher, the node's zero attempts to relinquish its own request; it cannot govern what the other producer sends.

Keep controller output, operator commands and standard teleop inputs on separate channels in a future design. Use an explicit single owner, watchdog/lease, zero-on-revocation, finite limits, and feedback from the bridge. Validate stale leases, source switching, message type and clock behavior using mocks. The existing bridge expects unstamped geometry_msgs/Twist; a future consumer of stamped commands requires an explicitly checked adapter and age policy.

[physical_frontier.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · [booster_t2_teleop_node.cpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) · [ros_teleop_core.cpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/ros_teleop_core.cpp)

[Start here](00_START_HERE.md)
