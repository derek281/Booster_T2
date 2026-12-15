# Slam Integration Guide

The physical SLAM wrapper selects RGB, aligned depth, CameraInfo, odometry and database. Start with actual topic names, calibration, timestamps and TF. The default expects an odometry TF, with separate topic and RGB-D choices. An image timestamp and a latest TF can both exist while a capture-time lookup fails.

For pinhole back-projection, X=(u−cx)Z/fx and Y=(v−cy)Z/fy. Pixel coordinates u,v and intrinsics cx,cy,fx,fy are in pixels; depth Z and resulting XYZ are in meters. For u=420, cx=320, fx=500 and Z=2, X=.4 m. Calibration and depth-to-color alignment are prerequisites.

The physical exploration launch forwards the base and depth names, but does not forward database_path, RGB, CameraInfo or odometry mode. Run a separately configured SLAM instance and set start_slam:=false for the exploration preview. Avoid duplicate map-to-odom publishers. [RTAB-Map reference paper](https://arxiv.org/abs/2403.06341)

[slam.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py) · [rgbd_mapping.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py) · [physical_exploration.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py)

[Start here](00_START_HERE.md)
