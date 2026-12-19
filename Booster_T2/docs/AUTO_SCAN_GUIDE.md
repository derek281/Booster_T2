# Stationary automatic scan

For the current Docker setup, build and start the workspace using [the Docker guide](../../docker/BUILD_AND_RUN_GUIDE.md). Run ROS commands in the `dev` container after sourcing `/opt/ros/kilted/setup.bash` and `/workspace/Booster_T2/ros2_ws/install/local_setup.bash`. Use [Sim2Real bringup](SIM2REAL_DEVELOPMENT_GUIDE.md) to start the integrated launch.


Pass `enable_auto_scan:=true` in SIM bringup and leave the cart stationary.
Call `ros2 service call /auto_scan/start std_srvs/srv/Trigger '{}'`.
The scanner verifies RGB-D and simulated yaw feedback, then sweeps the
simulated head through `viewpoints_rad`. At each step it waits for measured
settling and fresh images. RTAB-Map consumes the same camera stream.
Watch `/auto_scan/status` and call `/auto_scan/cancel` to cancel.

The current scanner uses no base motion. Separate scan image/point-cloud
archives and physical head actuation are pending.
