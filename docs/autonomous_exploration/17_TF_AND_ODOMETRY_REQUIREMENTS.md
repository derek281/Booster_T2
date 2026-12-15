# Tf And Odometry Requirements

The planner asks TF for map → base_footprint by default and accepts a transform at most .6 seconds old. Map and depth have their own stamp and receipt windows. The desired standing graph is map → odom → base → camera optical, with one publisher authority per edge. The base name and camera transform must match the robot’s measured configuration. Static camera TF is only appropriate for a fixed camera-relative joint chain.

If camera heading changes at 1 rad/s, 100 ms of pose timing error is roughly .1 rad. A point 3 m away can appear displaced by about .3 m. Verify head-joint compensation and frame timing independently of RViz's latest transform. On host/robot clocks with different epochs, apparently valid frames can all fail freshness checks.

[physical_frontier.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · [slam.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py) · [camera_tf.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/camera_tf.launch.py)

[Start here](00_START_HERE.md)
