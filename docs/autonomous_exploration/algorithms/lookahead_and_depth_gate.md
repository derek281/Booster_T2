# Local Navigation And Obstacle Avoidance

The timer rechecks the latest route segments and can clear an obstructed route. The lookahead samples existing route points up to .40 m when visible. Yaw error is wrapped, angular velocity bounded to ±.25 rad/s, and forward velocity is requested only at |error| below .35 rad, capped at .15 m/s. At .20 rad error and .30 m target range, preview output can be .15 m/s and .20 rad/s.

The depth check takes strided samples in the middle half of the image in each dimension. It requires 75% positive finite samples and rejects nearby values below .65 m equivalent. It is a central optical depth check without side sweep, drop-off sensing or 3-D collision geometry. Its preview branch returns before applying the physical depth/permit motion gates.

[physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py)



[Read implementation](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · [Main chapter](../12_LOCAL_NAVIGATION_AND_OBSTACLE_AVOIDANCE.md)
