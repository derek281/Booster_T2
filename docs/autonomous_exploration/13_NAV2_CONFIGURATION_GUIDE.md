# Nav2 Configuration Guide

rgbd_navigation.launch.py starts planner_server, its lifecycle manager and rgbd_navigation_goal. The adapter takes /goal_pose, sends ComputePathToPose and publishes the returned path. A full execution profile would require independent controller and local costmap validation, navigator ownership, cancellation, recovery behavior and a verified velocity interface. No physical controller is started by this planner-only launch. Inspect action discovery and planner lifecycle state before interpreting a result.

[rgbd_navigation.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_navigation.launch.py) · [rgbd_navigation_goal.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_navigation_goal.py)

[Start here](00_START_HERE.md)
