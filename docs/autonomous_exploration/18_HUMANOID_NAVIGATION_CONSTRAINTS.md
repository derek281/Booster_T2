# Humanoid Navigation Constraints

A humanoid walking envelope includes torso, elbows, head, feet and lateral gait movement. Yawing near a wall can sweep a hand or elbow into an obstacle even when base cells are safe. A central camera crop can miss low obstacles, transparent surfaces, lateral obstructions, overhead hazards, and negative obstacles. The tested static clearance and speed constants are source values without physical stopping evidence.

Define measured stopping, turning and footing constraints with the robot supplier before any motion acceptance. Treat stairs, drop-offs and unknown floor types as exclusions in this indoor commissioning scope. Use the official locomotion boundary; any independent planner needs to request only motion already supported by that verified boundary. See the read-only commissioning sequence and fault cases.

[physical_frontier.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · [booster_sdk_locomotion_backend.cpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_sdk_locomotion_backend.cpp)

[Start here](00_START_HERE.md)
