# Occupancy Grid Processing

For axis-aligned origin (ox,oy) and resolution r, col=floor((x−ox)/r), row=floor((y−oy)/r), and flat index=row×width+col. At r=.05, x=.12 and ox=0 gives col=2 and cell center .125 m. A small negative coordinate maps outside, not to cell zero.

Unknown is negative; exactly zero is treated as free by this planner. Observed area counts nonnegative cells, including obstacles. A 100×100 fully observed map at .05 m resolution reports 25 m². Rotated origins need p_grid=R(−θ)(p_map−origin). The current callback rejects rotation and an incorrect array length can raise during reshape.

[physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · [frontier_route.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py)



[Read implementation](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py) · [Main chapter](../08_OCCUPANCY_GRID_PROCESSING.md)
